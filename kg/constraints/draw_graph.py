"""Draw the analysis-dataset structure of the knowledge graph.

    python kg/constraints/draw_graph.py     # writes docs/kg-h0-w0wa.png
    python kg/constraints/draw_graph.py --output docs/figures/analysis-map.svg docs/figures/analysis-map.pdf

Reads the Turtle produced by build_graph.py (not the YAML), so the picture is
a picture of the graph. Analyses are boxes, coloured by assumed model; data
products are plain grey text nodes sized by how many analyses use them.
Layout by Graphviz neato.
"""
from __future__ import annotations

import argparse
import pathlib
import subprocess

from rdflib import RDF, RDFS, Graph, Namespace

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
COSMO = Namespace("https://w3id.org/cosmo-onto#")
PROV = Namespace("http://www.w3.org/ns/prov#")

# Categorical slots 1-4 of the validated default palette, fixed order by model.
MODEL_COLOR = {
    "flat-LCDM": "#2a78d6",
    "flat-w0waCDM": "#eb6834",
    "cosmography": "#1baf7a",
    "EDE": "#eda100",
}
MODEL_NAME = {
    "flat-LCDM": "flat ΛCDM",
    "flat-w0waCDM": "flat w0waCDM",
    "cosmography": "no model (distance ladder, masers)",
    "EDE": "early dark energy",
}
INK, MUTED, EDGE, SURFACE = "#0b0b0b", "#52514e", "#c9c8c2", "#fcfcfb"


def q(s: str) -> str:
    return '"' + str(s).replace('"', r"\"") + '"'


def wrap(label: str, width: int = 22) -> str:
    words, lines, cur = label.split(), [], ""
    for w in words:
        if cur and len(cur) + len(w) + 1 > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    return r"\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", nargs="+", type=pathlib.Path,
                        default=[ROOT / "docs" / "kg-h0-w0wa.png"],
                        help="Output paths ending in .png, .svg or .pdf")
    args = parser.parse_args()
    if any(path.suffix.lower() not in {".png", ".svg", ".pdf"} for path in args.output):
        parser.error("Choose .png, .svg or .pdf for each output")
    g = Graph().parse(HERE / "h0_w0wa.ttl")
    use_count: dict = {}
    for _, _, ds in g.triples((None, PROV.used, None)):
        use_count[ds] = use_count.get(ds, 0) + 1

    out = [
        "graph kg {",
        f'  graph [layout=neato, overlap=prism, overlap_scaling=-4, sep="+5", splines=true, bgcolor="{SURFACE}", pad=0.4, dpi=130,',
        '         fontname="Helvetica", labelloc=t, labeljust=l];',
        f'  node [fontname="Helvetica", fontsize=11, fontcolor="{INK}"];',
        f'  edge [color="{EDGE}", penwidth=1.1];',
    ]
    for run in g.subjects(RDF.type, COSMO.InferenceProcess):
        model = str(g.value(g.value(run, COSMO.assumesModel), RDFS.label))
        color = MODEL_COLOR[model]
        label = wrap(str(g.value(run, RDFS.label)))
        out.append(
            f'  {q(run)} [shape=box, style="rounded,filled", fillcolor="{color}33", color="{color}", penwidth=2, '
            f"margin=\"0.10,0.06\", label={q(label)}];".replace(r"\\n", r"\n")
        )
    for ds, n in use_count.items():
        size = 10 + 2.2 * min(n, 8)
        out.append(
            f'  {q(ds)} [shape=plaintext, fontcolor="{MUTED}", fontsize={size:.0f}, '
            f"label={q(str(g.value(ds, RDFS.label)))}];"
        )
    for run, _, ds in g.triples((None, PROV.used, None)):
        out.append(f"  {q(run)} -- {q(ds)};")
    for run, _, dep in g.triples((None, PROV.wasInformedBy, None)):
        out.append(f'  {q(run)} -- {q(dep)} [style=dashed, color="{MUTED}", penwidth=1.4];')

    # Legend: every model, in fixed slot order.
    rows = "".join(
        f'<TR><TD BGCOLOR="{c}33" BORDER="2" COLOR="{c}" WIDTH="26" HEIGHT="16"></TD>'
        f'<TD ALIGN="LEFT"><FONT POINT-SIZE="14" COLOR="{INK}">  {MODEL_NAME[m]}</FONT></TD></TR>'
        for m, c in MODEL_COLOR.items()
    )
    rows += (
        f'<TR><TD></TD><TD ALIGN="LEFT"><FONT POINT-SIZE="14" COLOR="{MUTED}">  grey text: data product, larger = used by more analyses</FONT></TD></TR>'
        f'<TR><TD></TD><TD ALIGN="LEFT"><FONT POINT-SIZE="14" COLOR="{MUTED}">  dashed: analysis builds on another analysis</FONT></TD></TR>'
    )
    out.append(
        f'  label=<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="5">'
        f'<TR><TD COLSPAN="2" ALIGN="LEFT"><FONT POINT-SIZE="24" COLOR="{INK}">Which analyses share which data</FONT></TD></TR>'
        f'<TR><TD COLSPAN="2" ALIGN="LEFT"><FONT POINT-SIZE="15" COLOR="{MUTED}">H0 and w0-wa compilation, unreviewed. Box = one analysis, coloured by assumed model.</FONT></TD></TR>'
        f'{rows}</TABLE>>;'
    )
    out.append("}")

    command = ["neato"]
    for path in args.output:
        command.extend(["-T" + path.suffix[1:].lower(), "-o", str(path)])
    subprocess.run(command, input="\n".join(out), text=True, check=True)
    print(*args.output, sep="\n")


if __name__ == "__main__":
    main()
