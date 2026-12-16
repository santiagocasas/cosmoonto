#!/usr/bin/env python3
"""Deterministic checks on agent output. Writes swarm/out/<W>/_validation.{md,json}.

    python swarm/tools/validate.py W1|W2|W3|W5
    python swarm/tools/validate.py reviews   # read-only, line-numbered *-review.yaml
    python swarm/tools/validate.py source-lines  # read-only, source_lines in h0_w0wa.yaml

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
from decimal import Decimal, ROUND_HALF_UP
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
SWARM = ROOT / "swarm"
FIELDS = {"constraints", "neutrinos", "codes", "datasets", "external_priors", "statistic", "model",
          "route", "probe_class", "label", "source", "cl", "depends_on", "reported_shifts", "choice", "ladder"}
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
    root = c["field"].split(".")[0]
    if root not in FIELDS and not re.fullmatch(r"external_priors\[\d+\]", root):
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
        return "OK" if v and all(x and x in q for x in num_variants(v)) else "VALUE_NOT_IN_QUOTE"
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        nums = re.findall(r"-?\d*\.?\d+", re.sub(r"-\s+(?=\d)", "-", q))
        # Error bars are stored as magnitudes, even for the lower bound.
        if c["field"].endswith(".err_minus"):
            nums = [x.lstrip("-") for x in nums]
        return "OK" if any(float(x) == v for x in nums) else "VALUE_NOT_IN_QUOTE"
    return "OK" if any(x and x in q for x in num_variants(v)) else "VALUE_NOT_IN_QUOTE"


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


class ReviewLoader(yaml.SafeLoader):
    """Keep trailing decimal places when interpreting the review's precision."""


ReviewLoader.add_constructor("tag:yaml.org,2002:float", lambda loader, node: Decimal(node.value))
NUMBER = r"(?:\d+(?:\.\d+)?|\.\d+)"
MEASUREMENT = re.compile(
    rf"(?<![\d.+-])(?P<value>-?{NUMBER})(?!\d|\.\d)"
    rf"(?:\s*±\s*(?P<sym>{NUMBER})(?:\s*(?:\(stat\))?\s*±\s*(?P<sys>{NUMBER}))?"
    rf"|\s*\+\s*(?P<plus>{NUMBER})\s*-\s*(?P<minus>{NUMBER})"
    rf"|\s*-\s*(?P<lower>{NUMBER})\s*\+\s*(?P<upper>{NUMBER}))?"
)


def matches_review(row, excerpt):
    """Require the central value and its own errors, not numbers from adjacent fits."""
    text = norm(excerpt).replace(r"\pm", "±").translate(str.maketrans("^_&", "   "))
    text = re.sub(r"-\s+(?=\d)", "-", text)
    for m in MEASUREMENT.finditer(text):
        # A quoted dimensionless h measurement is in units of H0 / 100.
        scale = 100 if row.get("parameter") == "H0" and re.search(
            r"\bh\s*=\s*$", text[:m.start()]) else 1
        fields = {"value": m["value"], "err_stat": m["sym"], "err_sys": m["sys"],
                  "err_plus": m["sym"] or m["plus"] or m["upper"],
                  "err_minus": m["sym"] or m["minus"] or m["lower"]}
        if all(raw and (Decimal(raw) * scale).quantize(Decimal(row[key]), rounding=ROUND_HALF_UP)
               == row[key] for key, raw in fields.items() if key in row):
            return True
    return False


def review_rows(doc):
    for name, item in doc.get("items", {}).items():
        if item.get("status", doc.get("status")) == "accepted":
            yield name, item["proposed"], f'{item["source"]["arxiv"]}/text.txt', item["evidence"]
    for name, source in doc.get("sources", {}).items():
        for row in source["rows"]:
            if row.get("status", source.get("status", doc.get("status"))) != "accepted":
                continue
            loc = row.get("loc", source.get("loc", ""))
            # Some LaTeX tables import data directly from the arXiv source archive.
            match = re.search(
                r"swarm/corpus/(\d+\.\d+/(?:text\.txt|src/(?:[\w-]+/)*[\w-]+\.csv))"
                r" lines? (\d+)(?:[-–](\d+))?", loc)
            label = f"{name}/{row['datasets']}"
            if not match:
                yield label, row, None, loc
                continue
            citation, first, last = match.groups()
            values = {k: source[k] for k in ("credible_percent",) if k in source}
            yield label, {**values, **row}, citation, range(int(first), int(last or first) + 1)


def check_reviews():
    failed = checked = skipped = 0
    for path in sorted((SWARM / "out").glob("*-review.yaml")):
        doc = yaml.load(path.read_text(), Loader=ReviewLoader)
        for name, row, citation, evidence in review_rows(doc):
            label = f"{path.name}: {name}"
            if citation is None:
                print(f"NO_LINE_REFERENCE {label}: {evidence}")
                skipped += 1
                continue
            source = SWARM / "corpus" / citation
            if not source.is_file():
                print(f"NO_CORPUS {label}: {source}")
                failed += 1
                continue
            lines = source.read_text(errors="replace").splitlines()
            if isinstance(evidence, range):
                refs = [(i, "") for i in evidence] if evidence.stop <= len(lines) + 1 else []
            else:
                refs = evidence
            bad = [i for i, quote in refs if not 1 <= i <= len(lines) or quote not in lines[i-1]]
            if not refs or bad:
                print(f"LINE_MISMATCH {label}: {citation} lines {bad or evidence}")
                failed += 1
                continue
            excerpt = "\n".join(quote or lines[i-1] for i, quote in refs)
            percent = row.get("credible_percent")
            if not matches_review(row, excerpt) or (percent is not None and not re.search(
                    rf"(?<![\d.]){re.escape(str(percent))}\s*\\?%", excerpt)):
                print(f"VALUE_MISMATCH {label}: {citation} lines {[i for i, _ in refs]} expected {row}")
                failed += 1
            else:
                checked += 1
    print(f"reviews: {checked} matched, {failed} failed, {skipped} without line references")
    return int(bool(failed))


def check_source_lines(path=ROOT / "kg/constraints/h0_w0wa.yaml"):
    """Each constraint's source_lines quote must sit on its cited line of the cited corpus version."""
    failed = checked = 0
    for a in yaml.safe_load(path.read_text())["analyses"]:
        arxiv, version = a["source"]["arxiv"], str(a["source"].get("version", "")).lstrip("v")
        for c in a["constraints"]:
            name = f"{a['id']}/{c['parameter']}"
            quotes = c.get("source_lines") or []
            meta = SWARM / "corpus" / arxiv / "meta.json"
            if quotes and meta.is_file() and version and \
                    str(json.loads(meta.read_text()).get("version", "")).lstrip("v") != version:
                print(f"VERSION_MISMATCH {name}: corpus is not {arxiv}v{version}")
                failed += 1
                continue
            for file, line, quote in quotes:
                source = SWARM / "corpus" / arxiv / file
                if not source.is_file():
                    print(f"NO_CORPUS {name}: {source}")
                    failed += 1
                    continue
                lines = source.read_text(errors="replace").splitlines()
                if not 1 <= line <= len(lines) or quote not in lines[line - 1]:
                    print(f"LINE_MISMATCH {name}: {arxiv}/{file} line {line}")
                    failed += 1
                else:
                    checked += 1
    print(f"source-lines: {checked} quotes found, {failed} failed")
    return int(bool(failed))


def main(w: str) -> int:
    if w == "reviews":
        return check_reviews()
    if w == "source-lines":
        return check_source_lines()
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
            issues = doc.get("issues", []) if w == "W1" and doc else []
            ok = bool(res) and not issues and all(r["status"] in ("OK", "NULL_STATED") for r in res)
            rep[p.name] = {"pass": ok, "claims": res, "item": (doc or {}).get("item"),
                            "agent": (doc or {}).get("agent"), "errors": issues}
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
