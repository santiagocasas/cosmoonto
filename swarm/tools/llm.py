#!/usr/bin/env python3
"""One call interface over Blablador / SAIA / OpenAI (OpenAI-compatible) and Anthropic.

    from llm import complete
    text, usage = complete("W1", system="...", user="...")

    python swarm/tools/llm.py models blablador     # list served models
    python swarm/tools/llm.py ping W1              # one tiny request with the W1 model

Keys are read from the env var named in swarm/models.yaml (key_env) and never logged or written.
Every call appends {time, workstream, backend, model, tokens} to swarm/out/_usage.jsonl.
"""
from __future__ import annotations

import json, os, pathlib, sys, time
import yaml

SWARM = pathlib.Path(__file__).resolve().parents[1]
CFG = yaml.safe_load((SWARM / "models.yaml").read_text())
USAGE = SWARM / "out/_usage.jsonl"


def route(workstream: str) -> tuple[dict, dict]:
    ws = dict(CFG["workstreams"][workstream])
    env_model = os.environ.get(f"SWARM_MODEL_{workstream}")          # e.g. SWARM_MODEL_W1=saia:llama-3.3-70b
    if env_model:
        b, _, m = env_model.partition(":")
        ws.update(backend=b, model=m)
    return ws, CFG["backends"][ws["backend"]]


def _openai_client(be: dict, *, retries=3, timeout=600):
    from openai import OpenAI
    key = os.environ.get(be["key_env"])
    if not key:
        sys.exit(f"set {be['key_env']} (backend {be['base_url']})")
    return OpenAI(base_url=be["base_url"], api_key=key, timeout=timeout, max_retries=retries)


def stream_w1(system, user, progress):
    """One Blablador attempt. W1 coordinates retries across all its workers."""
    ws, be = route("W1")
    parts, finish, usage = [], None, None
    model = ws["model"]
    options = {}
    if model == "alias-large":
        # Qwen counts thinking against the same budget as the YAML response.
        options["extra_body"] = {"chat_template_kwargs": {"enable_thinking": False}}
    with _openai_client(be, retries=0, timeout=120) as client:
        with client.chat.completions.create(
            model=model, max_tokens=16000, temperature=0, stream=True,
            stream_options={"include_usage": True},
            **options,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
        ) as stream:
            for chunk in stream:
                model = chunk.model or model
                usage = chunk.usage or usage
                if chunk.choices:
                    choice = chunk.choices[0]
                    finish = choice.finish_reason or finish
                    content = choice.delta.content or ""
                    parts.append(content)
                    progress(content)
    text = "".join(parts)
    info = {"input": getattr(usage, "prompt_tokens", None),
            "output": getattr(usage, "completion_tokens", None), "stop": finish, "model": model}
    _log("W1", dict(ws, model=model), info["input"], info["output"])
    return text, info


def _log(workstream, ws, inp, out):
    USAGE.parent.mkdir(parents=True, exist_ok=True)
    with USAGE.open("a") as f:
        f.write(json.dumps({"time": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "workstream": workstream,
                            "backend": ws["backend"], "model": ws["model"],
                            "input_tokens": inp, "output_tokens": out}) + "\n")


def complete(workstream: str, system: str, user: str, max_tokens: int = 16000) -> tuple[str, dict]:
    ws, be = route(workstream)
    if be["kind"] == "anthropic":
        import anthropic
        client = anthropic.Anthropic(api_key=os.environ.get(be["key_env"]) or None, max_retries=3)
        # Streaming: long paper excerpts and long YAML answers. Server-side fallback re-runs a
        # refused request on another model inside the same call.
        with client.beta.messages.stream(
            model=ws["model"], max_tokens=max(max_tokens, 32000), system=system,
            messages=[{"role": "user", "content": user}],
            output_config={"effort": ws.get("effort", "high")},
            betas=["server-side-fallback-2026-07-01"], fallbacks="default",
        ) as stream:
            msg = stream.get_final_message()
        if msg.stop_reason == "refusal":
            raise RuntimeError(f"refused: {getattr(msg.stop_details, 'category', None)}")
        text = "".join(b.text for b in msg.content if b.type == "text")
        u = {"input": msg.usage.input_tokens, "output": msg.usage.output_tokens, "stop": msg.stop_reason}
    else:
        client = _openai_client(be)
        r = client.chat.completions.create(
            model=ws["model"], max_tokens=max_tokens, temperature=0,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}])
        text = r.choices[0].message.content or ""
        u = {"input": getattr(r.usage, "prompt_tokens", None), "output": getattr(r.usage, "completion_tokens", None),
             "stop": r.choices[0].finish_reason}
    u["model"] = getattr(msg if be["kind"] == "anthropic" else r, "model", None) or ws["model"]
    _log(workstream, dict(ws, model=u["model"]), u["input"], u["output"])
    return text, u


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "models":
        be = CFG["backends"][sys.argv[2]]
        if be["kind"] == "anthropic":
            import anthropic
            for m in anthropic.Anthropic().models.list():
                print(m.id)
        else:
            for m in _openai_client(be).models.list():
                print(m.id)
    elif len(sys.argv) >= 3 and sys.argv[1] == "ping":
        print(complete(sys.argv[2], "Answer in one word.", "Say OK.", max_tokens=20))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
