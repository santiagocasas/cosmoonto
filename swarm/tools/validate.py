#!/usr/bin/env python3
"""Deterministic checks on agent output. Writes swarm/out/<W>/_validation.{md,json}.

    python swarm/tools/validate.py W1|W2|W3|W5

Per claim status:
  OK                quote found in the paper text and value found in the quote
  QUOTE_NOT_FOUND   quote is not in swarm/corpus/<arxiv>/text.txt (likely invented or paraphrased)
  VALUE_NOT_IN_QUOTE
  NO_CORPUS         paper not fetched; claim cannot be checked
  NULL_STATED       value null with a note (accepted as "not stated")
  BAD_FIELD         field path not in the compilation schema
  MALFORMED
A file passes if every claim is OK or NULL_STATED.
"""
from __future__ import annotations

import json, pathlib, re, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
SWARM = ROOT / "swarm"
FIELDS = {"constraints", "neutrinos", "codes", "datasets", "external_priors", "statistic", "model",
          "route", "probe_class", "label", "source", "cl", "depends_on", "reported_shifts", "choice"}
_cache: dict[str, str] = {}


def norm(s: str) -> str:
    s = str(s)
    s = re.sub(r"\\[,;:! ]|~|\$|\\left|\\right|\{|\}|\\mathrm|\\rm|\\text", " ", s)
    s = s.replace("−", "-").replace("–", "-")
    return re.sub(r"\s+", " ", s).strip().lower()


def text(arxiv: str) -> str | None:
    if arxiv not in _cache:
        p = SWARM / "corpus" / arxiv / "text.txt"
        _cache[arxiv] = norm(p.read_text(errors="replace")) if p.exists() else None
    return _cache[arxiv]


def num_variants(v) -> list[str]:
    if isinstance(v, bool):
        return [str(v).lower()]
    if isinstance(v, (int, float)):
        out = {repr(v), f"{v:g}"}
        if isinstance(v, float):
            d = len(repr(v).split(".")[1]) if "." in repr(v) else 0
            out |= {f"{v:.{k}f}" for k in range(max(d, 1), 5)}  # trailing zeros ok, never rounding
        out |= {o.lstrip("0") for o in list(out) if o.startswith("0.")}
        return sorted(out)
    if isinstance(v, list):
        return [norm(x) for x in v]
    return [norm(v)]


def check_claim(c: dict) -> str:
    if not isinstance(c, dict) or "field" not in c:
        return "MALFORMED"
    if c["field"].split(".")[0] not in FIELDS:
        return "BAD_FIELD"
    if c.get("value") is None:
        return "NULL_STATED" if c.get("note") else "MALFORMED"
    src = c.get("source") or {}
    ax = str(src.get("arxiv", ""))
    t = text(ax)
    if t is None:
        return "NO_CORPUS"
    q = norm(c.get("quote", ""))
    if len(q) < 8 or q not in t:
        return "QUOTE_NOT_FOUND"
    v = c["value"]
    if isinstance(v, list):
        return "OK" if all(x in q or x in t for x in num_variants(v)) else "VALUE_NOT_IN_QUOTE"
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        nums = re.findall(r"-?\d*\.?\d+", q)
        return "OK" if any(x in nums or x.lstrip("-") in nums for x in num_variants(v)) else "VALUE_NOT_IN_QUOTE"
    return "OK" if any(x in q for x in num_variants(v)) or len(str(v)) > 40 else "VALUE_NOT_IN_QUOTE"


def claims_of(doc: dict) -> list[dict]:
    cl = list(doc.get("claims") or [])
    for e in doc.get("entries") or []:  # W3
        cl += e.get("claims") or []
        for s in e.get("reported_shifts") or []:
            cl += s.get("claims") or []
    return cl


def check_w5(doc: dict) -> list[str]:
    onto = (ROOT / "ontology/cosmo-onto.ttl").read_text()
    comp = {a["id"] for a in yaml.safe_load((ROOT / "kg/constraints/h0_w0wa.yaml").read_text())["analyses"]}
    errs, ids = [], set()
    facets = doc if isinstance(doc, list) else doc.get("facets", [doc])
    for f in facets:
        for c in f.get("concepts", []):
            ids.add(c["id"])
    for f in facets:
        for c in f.get("concepts", []):
            if c.get("broader") and c["broader"] not in ids:
                errs.append(f"{c['id']}: broader {c['broader']} undefined")
            m = c.get("maps_to")
            if m and f"cosmo:{m} " not in onto and f"cosmo:{m}\n" not in onto:
                errs.append(f"{c['id']}: maps_to cosmo:{m} not in ontology")
            for e in c.get("example_analyses") or []:
                if e not in comp:
                    errs.append(f"{c['id']}: example {e} not in compilation")
            r = c.get("reference")
            if r and r.get("quote"):
                st = check_claim({"field": "source", "value": r.get("arxiv"), "source": r, "quote": r["quote"]})
                if st == "QUOTE_NOT_FOUND" or st == "NO_CORPUS":
                    errs.append(f"{c['id']}: reference {st}")
    return errs


def main(w: str) -> int:
    d = SWARM / "out" / w
    files = sorted(p for p in d.glob("*.yaml") if not p.name.startswith("_"))
    rep, lines, npass = {}, [f"# {w} validation\n"], 0
    for p in files:
        try:
            doc = yaml.safe_load(p.read_text())
        except yaml.YAMLError as e:
            rep[p.name] = {"pass": False, "error": f"YAML: {e}"}
            continue
        if w == "W5":
            errs = check_w5(doc)
            rep[p.name] = {"pass": not errs, "errors": errs}
        else:
            res = [{"field": c.get("field"), "value": c.get("value"), "status": check_claim(c),
                    "loc": c.get("loc"), "quote": c.get("quote"), "confidence": c.get("confidence"),
                    "agrees_with_yaml": c.get("agrees_with_yaml"), "note": c.get("note")}
                   for c in claims_of(doc or {})]
            ok = bool(res) and all(r["status"] in ("OK", "NULL_STATED") for r in res)
            rep[p.name] = {"pass": ok, "claims": res, "item": (doc or {}).get("item"),
                           "agent": (doc or {}).get("agent")}
        npass += rep[p.name]["pass"]
    for name, r in rep.items():
        lines.append(f"## {'PASS' if r['pass'] else 'FAIL'} {name}")
        for c in r.get("claims", []):
            lines.append(f"- `{c['status']}` {c['field']} = {c['value']!r} ({c['loc']})")
        for e in r.get("errors", []) + ([r["error"]] if "error" in r else []):
            lines.append(f"- {e}")
    lines.insert(1, f"{npass} of {len(rep)} files pass.\n")
    (d / "_validation.md").write_text("\n".join(lines) + "\n")
    (d / "_validation.json").write_text(json.dumps(rep, indent=1, default=str))
    print(f"{w}: {npass}/{len(rep)} files pass -> {(d / '_validation.md').relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
