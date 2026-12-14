#!/usr/bin/env python3
"""Run a workstream through the model APIs (no agent CLI needed). Good for a VPS.

    python swarm/tools/run_api.py W1 [--limit 5] [--par 4] [--force]

Each job gets its task text plus verbatim excerpts of the paper(s) it needs, picked by keyword
windows and bounded by `max_chars` in models.yaml, so small-context local models can work. The
model answers with YAML; we write it to swarm/out/<W>/, stamp agent metadata, and run the validator.
Progress goes to swarm/out/_status.json, which publish_status.py turns into the public page.
"""
from __future__ import annotations

import argparse, concurrent.futures as cf, json, pathlib, re, sys, time, traceback
import yaml

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from llm import CFG, complete, route  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
SWARM = ROOT / "swarm"
STATUS = SWARM / "out/_status.json"
SYSTEM = ("You are a careful research assistant checking cosmology papers. You only report what the "
          "excerpts say, quoting verbatim. You answer with YAML only, inside one ```yaml block.")
TOPIC_KEYS = {
    "sn-calibrators": ["Cepheid", "TRGB", "JAGB", "Mira", "calibrator", "host galax"],
    "geometric-anchors": ["NGC 4258", "NGC~4258", "LMC", "eclipsing", "parallax", "anchor"],
    "sn-samples": ["Pantheon", "Union3", "DES-SN", "DES Y5", "DESY5", "overlap", "Hubble flow", "Hubble-flow"],
    "bbn-prior": ["BBN", "omega_b", "\\omega_b", "deuterium", "PRIMAT", "PArthENoPE", "D/H"],
    "bao-assumptions": ["r_d", "r_\\mathrm{d}", "sound horizon", "fiducial", "theta_*", "\\theta_\\ast", "theta*"],
    "cmb-likelihoods": ["Plik", "CamSpec", "HiLLiPoP", "Hillipop", "likelihood", "lensing", "multipole"],
    "neutrinos": ["m_\\nu", "neutrino", "\\Sigma m", "sum m"],
}
_lock = __import__("threading").Lock()


def windows(text: str, keys: list[str], budget: int, width: int = 1200) -> str:
    """Merge +-width windows around keyword hits (tables weighted first), up to budget chars."""
    if budget <= 0:
        return ""
    if len(text) <= budget:
        return text
    spans = []
    for k in keys:
        for m in re.finditer(re.escape(k), text, flags=re.I):
            spans.append((max(0, m.start() - width), min(len(text), m.end() + width)))
    for m in re.finditer(r"\\begin\{table", text):  # results tables are where numbers live
        end = text.find("\\end{table", m.start())
        spans.append((m.start(), (end if end > 0 else m.start() + 4000) + 12))
    spans.sort()
    merged = []
    for s, e in spans:
        if merged and s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    head = text[:3000]
    out, used = [head], len(head)
    for s, e in merged:
        chunk = text[s:e]
        if used + len(chunk) > budget:
            break
        out.append(chunk)
        used += len(chunk)
    return "\n\n[...]\n\n".join(out)


def paper(ax: str) -> str:
    p = SWARM / "corpus" / str(ax) / "text.txt"
    return p.read_text(errors="replace") if p.exists() else ""


def context_for(w: str, item: str, job: str, budget: int) -> str:
    if w == "W1":
        an = yaml.safe_load(job.split("```yaml", 1)[1].split("```", 1)[0])
        ax = str(an["source"]["arxiv"])
        keys = [c["parameter"] for c in an["constraints"]] + ["H_0", "w_0", "w_a", "w_{0}", "w_{\\rm a}"]
        keys += [str(c.get("value")) for c in an["constraints"] if c.get("value") is not None]
        keys += [str(t) for t in an.get("to_verify") or []][:6] + list((an.get("codes") or {}).values())
        return f"=== excerpts of arXiv:{ax} ===\n" + windows(paper(ax), [k for k in keys if k], budget)
    if w == "W2":
        keys = ["H_0", "w_0", "w_a", "robust", "variant", "alternative", "instead", "baseline", "consistency"]
        return f"=== excerpts of arXiv:{item} ===\n" + windows(paper(item), keys, budget)
    if w == "W3":
        papers = sorted({m for m in re.findall(r"swarm/corpus/([\d.]+)/text.txt", job)})
        per = max(4000, budget // max(1, len(papers)))
        keys = TOPIC_KEYS.get(item, [item])
        parts = [f"=== excerpts of arXiv:{ax} ===\n" + windows(paper(ax), keys, per, width=800)
                 for ax in papers if paper(ax)]
        return "\n\n".join(parts)
    if w == "W5":
        onto = (ROOT / "ontology/cosmo-onto.ttl").read_text()
        classes = sorted(set(re.findall(r"^cosmo:(\w+) a owl:Class", onto, flags=re.M)))
        return "Existing ontology classes (use exact names in maps_to): " + ", ".join(classes)
    return ""


def parse_yaml_blocks(text: str) -> list[dict]:
    m = re.findall(r"```(?:yaml|yml)?\s*\n(.*?)```", text, flags=re.S)
    body = "\n---\n".join(m) if m else text
    return [d for d in yaml.safe_load_all(body) if isinstance(d, dict)]


def set_status(w: str, **kw):
    with _lock:
        st = json.loads(STATUS.read_text()) if STATUS.exists() else {}
        s = st.setdefault(w, {})
        s.update(kw)
        s["updated"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
        STATUS.write_text(json.dumps(st, indent=1))


def run_job(w: str, job: pathlib.Path, budget: int) -> str:
    item = job.stem
    text = job.read_text()
    ctx = context_for(w, item, text, budget)
    user = (f"{text}\n\n## Paper excerpts (verbatim from text.txt; quote only from these)\n\n{ctx}\n\n"
            "Answer with the YAML for your output file(s) only, in one ```yaml block. "
            + ("For several variant files, separate documents with a line '---'." if w == "W2" else ""))
    started = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    reply, usage = complete(w, SYSTEM, user)
    docs = parse_yaml_blocks(reply)
    ws, _ = route(w)
    outdir = SWARM / "out" / w
    logs = outdir / "_logs"
    logs.mkdir(parents=True, exist_ok=True)
    (logs / f"{item}.reply.md").write_text(reply)
    if not docs:
        raise ValueError("no YAML in reply")
    for i, d in enumerate(docs):
        d["agent"] = {"name": f"{w.lower()}-{item}", "backend": ws["backend"], "model": ws["model"], "started": started}
        d.setdefault("task", w)
        if w == "W2":
            slug = re.sub(r"[^a-z0-9-]+", "-", str(d.get("item", f"variant-{i}")).lower().replace("new:", ""))[:60]
            name = f"{item}__{slug}.yaml"
        elif w == "W5":
            name = "taxonomy.yaml" if len(docs) == 1 else f"taxonomy-{d.get('facet', i)}.yaml"
        else:
            d.setdefault("item", item)
            name = f"{item}.yaml"
        (outdir / name).write_text(yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=1000))
    (logs / f"{item}.done").touch()
    return f"{item}: {len(docs)} file(s), {usage.get('input')} in / {usage.get('output')} out tokens"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("workstream")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--par", type=int, default=CFG.get("parallel", 4))
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    w = a.workstream
    jobs = sorted((SWARM / "jobs" / w).glob("*.md"))
    if not jobs:
        sys.exit(f"no jobs: run python swarm/tools/make_jobs.py {w}")
    logs = SWARM / "out" / w / "_logs"
    todo = [j for j in jobs if a.force or not (logs / f"{j.stem}.done").exists()][: a.limit]
    ws, _ = route(w)
    budget = int(CFG["workstreams"][w].get("max_chars", 40000))
    done = len(jobs) - len([j for j in jobs if not (logs / f"{j.stem}.done").exists()])
    failed = 0
    set_status(w, state="running", jobs=len(jobs), done=done, failed=0, backend=ws["backend"], model=ws["model"])
    with cf.ThreadPoolExecutor(max_workers=a.par) as ex:
        futs = {ex.submit(run_job, w, j, budget): j for j in todo}
        for f in cf.as_completed(futs):
            j = futs[f]
            try:
                print("done ", f.result(), flush=True)
                done += 1
            except Exception as e:
                failed += 1
                logs.mkdir(parents=True, exist_ok=True)
                (logs / f"{j.stem}.error.txt").write_text(traceback.format_exc())
                print(f"FAIL  {j.stem}: {e}", flush=True)
            set_status(w, done=done, failed=failed)
    import subprocess
    subprocess.run([sys.executable, str(SWARM / "tools/validate.py"), w], check=False)
    rep = json.loads((SWARM / "out" / w / "_validation.json").read_text())
    set_status(w, state="finished", validated=len(rep), passing=sum(r["pass"] for r in rep.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
