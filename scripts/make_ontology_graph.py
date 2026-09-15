#!/usr/bin/env python3
"""Generate a class hierarchy PNG for CosmoOnto using Graphviz.

Usage:
    python3 scripts/make_ontology_graph.py
    python3 scripts/make_ontology_graph.py --output docs/cosmo-onto-hierarchy.png
"""

import argparse
from pathlib import Path
import rdflib
from rdflib import RDF, RDFS, OWL

ONTOLOGY_PATH = Path(__file__).parent.parent / "ontology" / "cosmo-onto.ttl"
DOT_PATH = Path(__file__).parent.parent / "ontology.dot"
DEFAULT_OUTPUT = Path(__file__).parent.parent / "docs" / "cosmo-onto-hierarchy.png"


def generate_dot(ontology_path: Path) -> str:
    g = rdflib.Graph()
    g.parse(ontology_path, format="turtle")

    lines = [
        "digraph CosmoOnto {",
        "  rankdir=LR;",
        "  node [shape=box, style=filled, fillcolor=lightblue];",
        "  edge [color=gray];",
    ]

    # Collect classes
    classes = set()
    for s, p, o in g:
        if p == RDF.type and o in (OWL.Class,):
            classes.add(s)

    # Add class nodes
    for cls in sorted(classes, key=lambda x: str(x)):
        label = str(cls).split("#")[-1]
        lines.append(f'  "{label}" [label="{label}"];')

    # Add subclass edges
    for s, p, o in g:
        if p == RDFS.subClassOf:
            s_label = str(s).split("#")[-1]
            o_label = str(o).split("#")[-1]
            # Only keep edges within ontology namespace
            if s_label.startswith("cosmo:") or "cosmo-onto" in str(s):
                lines.append(f'  "{o_label}" -> "{s_label}";')

    lines.append("}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Generate CosmoOnto class hierarchy PNG")
    parser.add_argument("--output", "-o", default=str(DEFAULT_OUTPUT), help="Output PNG path")
    parser.add_argument("--dot", "-d", default=str(DOT_PATH), help="Intermediate DOT file path")
    args = parser.parse_args()

    output = Path(args.output)
    dot_path = Path(args.dot)

    dot_content = generate_dot(ONTOLOGY_PATH)
    dot_path.write_text(dot_content, encoding="utf-8")

    # Run graphviz dot
    import subprocess
    cmd = ["dot", "-Tpng", str(dot_path), "-o", str(output)]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"dot failed: {result.stderr}")

    print(f"Graph generated: {output}")
    print(f"DOT source: {dot_path}")


if __name__ == "__main__":
    main()
