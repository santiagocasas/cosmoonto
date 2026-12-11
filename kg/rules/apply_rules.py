#!/usr/bin/env python3
"""Apply the declared tension rule to a graph.

    python kg/rules/apply_rules.py kg/constraints/h0_w0wa.ttl [--threshold 3] [-o out.ttl]

Prints the derived tension pairs; with -o, writes the input graph plus the derived edges.
Import `derive_tensions(graph, threshold)` to use it from other scripts.
"""
from __future__ import annotations

import argparse, pathlib, re
from rdflib import Graph, Namespace

RULE = pathlib.Path(__file__).with_name("in-tension.rq")
C = Namespace("https://w3id.org/cosmo-onto#")


def derive_tensions(g: Graph, threshold: float = 2.0) -> int:
    """Add inTensionWith edges for metrics at or above threshold. Returns number of pairs added."""
    q = re.sub(r"VALUES \?threshold \{ [^}]* \}", f"VALUES ?threshold {{ {float(threshold)} }}", RULE.read_text())
    new = g.query(q).graph
    before = len(g)
    for t in new:
        g.add(t)
    return (len(g) - before) // 2


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("graph")
    ap.add_argument("--threshold", type=float, default=2.0)
    ap.add_argument("-o", "--out")
    a = ap.parse_args()
    g = Graph().parse(a.graph)
    n = derive_tensions(g, a.threshold)
    pairs = sorted({tuple(sorted((str(s), str(o)))) for s, o in g.subject_objects(C.inTensionWith)})
    print(f"{n} pairs derived at >= {a.threshold} sigma ({len(pairs)} in graph)")
    for s, o in pairs:
        print(f"  {s.rsplit('/', 1)[-1]}  <->  {o.rsplit('/', 1)[-1]}")
    if a.out:
        g.serialize(a.out, format="turtle")


if __name__ == "__main__":
    main()
