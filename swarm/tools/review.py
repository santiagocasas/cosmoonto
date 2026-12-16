#!/usr/bin/env python3
"""Build swarm/out/REVIEW.md: one place for the human pass at each checkpoint.

    python swarm/tools/review.py

Tick `[x]` on the rows you accept. Accepted W1/W2 rows are then merged into
kg/constraints/h0_w0wa.yaml in a separate commit (to_verify items cleared only for ticked fields).
"""
from __future__ import annotations

import json, pathlib, re
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "swarm/out"


def load(w):
    p = OUT / w / "_validation.json"
    return json.loads(p.read_text()) if p.exists() else {}


def get_path(a: dict, field: str):
    prior = re.fullmatch(r"external_priors\[(\d+)\]\.(\w+)", field)
    if prior:
        priors = a.get("external_priors") or []
        index = int(prior[1])
        return priors[index].get(prior[2]) if index < len(priors) else None
    parts = field.split(".")
    if parts[0] == "constraints" and len(parts) == 3:
        for c in a.get("constraints", []):
            if c["parameter"] == parts[1]:
                return c.get(parts[2])
        return None
    cur = a
    for k in parts:
        cur = cur.get(k) if isinstance(cur, dict) else None
    return cur


def short(s, n=90):
    s = " ".join(str(s if s is not None else "").split()).replace("|", "&#124;")
    return s if len(s) <= n else s[: n - 1] + "…"


def main():
    comp = {a["id"]: a for a in yaml.safe_load((ROOT / "kg/constraints/h0_w0wa.yaml").read_text())["analyses"]}
    L = ["# Swarm review", "", "Status legend: OK = quote found in paper and value in quote. "
         "Anything else needs a look before ticking.", ""]
    w1 = load("W1")
    if w1:
        L += ["## W1: compilation rows checked against papers", ""]
        for name, r in sorted(w1.items()):
            item = r.get("item") or name[:-5]
            a = comp.get(item, {})
            L += [f"### {item}", "", *[f"- {s}" for s in r.get("errors", [])], r.get("error", ""),
                  "| ok? | field | in yaml | agent | status | where | quote |", "|---|---|---|---|---|---|---|"]
            for c in r.get("claims", []):
                cur = get_path(a, c["field"] or "")
                flag = "" if c.get("agrees_with_yaml") is not False else " **differs**"
                L.append(f"| [ ] | {c['field']} | {short(cur, 40)} | {short(c['value'], 40)}{flag} | {c['status']} "
                         f"| {short(c['loc'], 100)} | `{short(c['quote'], 300)}` {short(c.get('note'), 240)} |")
            L.append("")
    w2 = load("W2")
    if w2:
        L += ["## W2: candidate same-data pairs", "", "| ok? | new analysis | pairs with | differs in | shift | checks |",
              "|---|---|---|---|---|---|"]
        for name, r in sorted(w2.items()):
            doc = yaml.safe_load((OUT / "W2" / name).read_text()) or {}
            an, other = doc.get("analysis") or {}, comp.get(doc.get("pair_with"), {})
            shifts = []
            for c in an.get("constraints", []):
                for o in other.get("constraints", []):
                    if o["parameter"] == c["parameter"] and c.get("value") is not None and o.get("value") is not None:
                        shifts.append(f"{c['parameter']} {c['value'] - o['value']:+.2f}")
            L.append(f"| [ ] | {an.get('id', name)} | {doc.get('pair_with')} | {doc.get('differs_in')}: "
                     f"{short(doc.get('differs_how'), 50)} | {', '.join(shifts) or 'n/a'} | {'pass' if r['pass'] else 'FAIL'} |")
        L.append("")
    if (OUT / "W3").exists():
        L += ["## W3: systematics catalogue", ""]
        w3 = load("W3")
        for p in sorted((OUT / "W3").glob("[!_]*.yaml")):
            doc = yaml.safe_load(p.read_text()) or {}
            L.append(f"### {doc.get('topic', p.stem)} ({'checks pass' if w3.get(p.name, {}).get('pass') else 'has failing claims'})")
            for e in doc.get("entries", []):
                L.append(f"- [ ] **{e.get('choice')}**: {short(e.get('data_product_view'), 200)}")
            L.append("")
    # keep the human's ticks across rebuilds: a row stays ticked while its text is unchanged
    prev = (OUT / "REVIEW.md").read_text().splitlines() if (OUT / "REVIEW.md").exists() else []
    def scoped(lines):
        heading = ""
        for line in lines:
            if line.startswith("##"):
                heading = line
            yield heading, line

    keep = {(h, re.sub(r"\[[xX]\]", "[ ]", l, count=1)) for h, l in scoped(prev)
            if re.search(r"(^\| \[[xX]\]|^- \[[xX]\])", l)}
    L = [l.replace("[ ]", "[x]", 1) if (h, l) in keep else l for h, l in scoped(L)]
    (OUT / "REVIEW.md").write_text("\n".join(L) + "\n")
    print(f"wrote {(OUT / 'REVIEW.md').relative_to(ROOT)}")


if __name__ == "__main__":
    main()
