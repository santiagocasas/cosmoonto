"""Draw the entity graph of an RO-Crate as SVG/PNG/PDF with Graphviz.

    python scripts/draw_crate.py                      # full crate -> docs/figures/rocrate-full.*
    python scripts/draw_crate.py --crate demo-crate   # slim crate -> docs/figures/rocrate-slim.*

Nodes are entities, edges are the properties that link them. Type references
(additionalType), the licence, the root hasPart/mentions lists and the "about"
links are left out; they would connect many nodes to a hub and hide the
structure. prov:wasGeneratedBy and prov:wasDerivedFrom repeat result and
derivedFrom in the other direction, so only one of each pair is drawn.
Entities with no drawn link (documents, queries) are not drawn.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import textwrap

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {"additionalType", "license", "conformsTo", "hasPart", "mentions", "about", "prov:wasGeneratedBy", "prov:wasDerivedFrom", "@type", "@id"}
INK, BLUE, TEAL, BERRY, GREY = "#102941", "#00549F", "#006960", "#962355", "#465e74"
FONT = "IBM Plex Sans"


def kind(e: dict) -> str:
    i, t = e["@id"], e.get("@type", [])
    t = [t] if isinstance(t, str) else t
    if "CreateAction" in t:
        return "action"
    if i.startswith("data/"):
        return "data"
    if i.startswith("config/"):
        return "config"
    if i.startswith("results/"):
        return "result"
    if i.startswith("#constraint"):
        return "constraint"
    if "SoftwareApplication" in t:
        return "software"
    if "Project" in t:
        return "survey"
    return "term"


STYLE = {
    "action": dict(shape="box", style="filled,rounded", fillcolor=INK, fontcolor="white", color=INK),
    "constraint": dict(shape="box", style="filled,rounded", fillcolor=BERRY, fontcolor="white", color=BERRY),
    "data": dict(shape="box", style="filled", fillcolor="#dbe8f5", fontcolor=INK, color=BLUE),
    "config": dict(shape="box", style="filled", fillcolor="#f3f5f7", fontcolor=INK, color=GREY),
    "result": dict(shape="box", style="filled", fillcolor="#d9efec", fontcolor=INK, color=TEAL),
    "software": dict(shape="box", style="filled,rounded", fillcolor="#ffffff", fontcolor=INK, color=GREY),
    "survey": dict(shape="box", style="filled,rounded", fillcolor="#ffffff", fontcolor=INK, color=BLUE),
    "term": dict(shape="ellipse", style="filled", fillcolor="#ffffff", fontcolor=INK, color=GREY),
}
LEGEND = [("action", "Inference run"), ("constraint", "Constraint"), ("data", "Data file"),
          ("config", "Config file"), ("result", "Result file"), ("software", "Software"),
          ("survey", "Survey"), ("term", "Model, parameter, likelihood")]


def label(e: dict) -> str:
    n = str(e.get("name", e["@id"]))
    n = n.replace("Demo posterior constraint on ", "").replace("Demo ", "")
    return textwrap.fill(n, 24).replace("\n", "\\n")


def build(crate: pathlib.Path) -> str:
    g = json.loads((crate / "ro-crate-metadata.json").read_text())["@graph"]
    ents = {e["@id"]: e for e in g if e["@id"] not in ("./", "ro-crate-metadata.json")}
    linked = set()
    for i, e in ents.items():
        for p, v in e.items():
            if p not in SKIP:
                for x in v if isinstance(v, list) else [v]:
                    if isinstance(x, dict) and x.get("@id") in ents:
                        linked |= {i, x["@id"]}
    print(f"{len(linked)} of {len(ents)} entities linked; {len(ents) - len(linked)} not drawn")
    ents = {i: e for i, e in ents.items() if i in linked}
    out = ["digraph G {", f'graph [rankdir=LR, bgcolor="white", pad=0.25, nodesep=0.22, ranksep=1.0, fontname="{FONT}"];',
           f'node [fontname="{FONT}", fontsize=13, margin="0.12,0.06"]; edge [fontname="{FONT}", fontsize=10, color="#9fb0c0", fontcolor="{GREY}", arrowsize=0.7];']
    for i, e in ents.items():
        a = ", ".join(f'{k}="{v}"' for k, v in STYLE[kind(e)].items())
        out.append(f'"{i}" [label="{label(e)}", {a}];')
    seen = set()
    for i, e in ents.items():
        for p, v in e.items():
            if p in SKIP:
                continue
            for x in v if isinstance(v, list) else [v]:
                if isinstance(x, dict) and x.get("@id") in ents and (i, p, x["@id"]) not in seen:
                    seen.add((i, p, x["@id"]))
                    out.append(f'"{i}" -> "{x["@id"]}" [label="{p.replace("prov:", "")}"];')
    used = {kind(e) for e in ents.values()}
    out.append('subgraph cluster_legend { label=""; color="#d5dde5"; style=rounded; rank=sink;')
    for k, t in LEGEND:
        if k in used:
            a = ", ".join(f'{a}="{b}"' for a, b in STYLE[k].items())
            out.append(f'"leg_{k}" [label="{t}", fontsize=11, {a}];')
    out.append("}")
    out.append("}")
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--crate", default=".")
    ap.add_argument("--name", default=None)
    ap.add_argument("--outdir", default="docs/figures")
    a = ap.parse_args()
    crate = (ROOT / a.crate).resolve()
    name = a.name or ("rocrate-slim" if crate.name == "demo-crate" else "rocrate-full")
    dot = build(crate)
    outdir = ROOT / a.outdir
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / f"{name}.dot").write_text(dot)
    for fmt, extra in (("svg", []), ("pdf", []), ("png", ["-Gdpi=200"])):
        subprocess.run(["dot", f"-T{fmt}", *extra, "-o", str(outdir / f"{name}.{fmt}")], input=dot, text=True, check=True)
    print("wrote", outdir / name)


if __name__ == "__main__":
    main()
