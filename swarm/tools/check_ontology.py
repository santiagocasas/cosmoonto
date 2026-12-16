#!/usr/bin/env python3
"""W4: ontology and graph consistency report -> swarm/out/W4/report.md

    python swarm/tools/check_ontology.py

1. Parse the ontology and both graphs.
2. SHACL-validate the compilation graph against kg/shapes/compilation-shapes.ttl (no reasoning).
3. Apply OWL-RL closure, then the declared tension rule (kg/rules/in-tension.rq, 2 sigma), and
   count cosmo:inTensionWith edges, self-tensions and pairs below 2 sigma or without a metric.
4. Re-run SHACL after closure and rule (catches self-tensions).
"""
from __future__ import annotations

import pathlib, sys
import owlrl
from pyshacl import validate
from rdflib import RDF, Graph, Namespace

ROOT_ = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_ / "kg/rules"))
from apply_rules import derive_tensions  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
C = Namespace("https://w3id.org/cosmo-onto#")
ONTO = ROOT / "ontology/cosmo-onto.ttl"
SHAPES = ROOT / "kg/shapes/compilation-shapes.ttl"
GRAPHS = {"compilation (h0_w0wa.ttl)": ROOT / "kg/constraints/h0_w0wa.ttl",
          "prototype (prototype-kg.ttl)": ROOT / "kg/prototype-kg.ttl"}


def tension_stats(g: Graph) -> dict:
    cons = set(g.subjects(RDF.type, C.ParameterConstraint))
    edges = set(g.subject_objects(C.inTensionWith))
    sig = {}
    for tm in g.subjects(RDF.type, C.TensionMetric):
        pair = frozenset(g.objects(tm, C.comparesConstraint))
        for s in g.objects(tm, C.tensionSigma):
            sig[pair] = float(s)
    pairs = {frozenset(e) for e in edges if e[0] != e[1]}
    return {"edges": len(edges), "self": sum(a == b for a, b in edges),
            "pairs": len(pairs), "below_2sigma": sum(1 for p in pairs if p in sig and sig[p] < 2),
            "no_metric": sum(1 for p in pairs if p not in sig),
            "non_constraint_nodes": len({x for e in edges for x in e} - cons)}


def main() -> int:
    out = ROOT / "swarm/out/W4"
    out.mkdir(parents=True, exist_ok=True)
    onto = Graph().parse(ONTO)
    L = ["# W4: ontology and graph checks", "", f"Ontology: {len(onto)} triples.", ""]
    axioms = [f"- `{p.n3(onto.namespace_manager)}` {o.n3(onto.namespace_manager)}"
              for p, o in onto.predicate_objects(C.inTensionWith)]
    L += ["## Axioms on `cosmo:inTensionWith`", "", *axioms, ""]
    for name, path in GRAPHS.items():
        g = Graph().parse(path)
        conforms, _, txt = validate(g, shacl_graph=Graph().parse(SHAPES), ont_graph=onto, inference="none")
        n_viol = txt.count("Constraint Violation")
        pre = tension_stats(g + onto)
        closed = g + onto
        owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(closed)
        owl_only = tension_stats(closed)
        derive_tensions(closed, 2.0)
        post = tension_stats(closed)
        conf2, _, txt2 = validate(closed, shacl_graph=Graph().parse(SHAPES), inference="none")
        L += [f"## {name}", "",
              f"- Triples: {len(g)}; after OWL-RL with ontology: {len(closed)}",
              f"- SHACL before reasoning: {'conforms' if conforms else f'{n_viol} violations'}",
              f"- SHACL after reasoning: {'conforms' if conf2 else str(txt2.count('Constraint Violation')) + ' violations'}",
              "", "| `inTensionWith` | before | after OWL-RL | after OWL-RL + 2 sigma rule |", "|---|---|---|---|"]
        for k in pre:
            L.append(f"| {k.replace('_', ' ')} | {pre[k]} | {owl_only[k]} | {post[k]} |")
        L.append("")
        if not conforms:
            (out / f"shacl-{path.stem}.txt").write_text(txt)
            L.append(f"Full SHACL report: `shacl-{path.stem}.txt`\n")
    L += ["## Reading", "",
          "OWL-RL alone must add no `inTensionWith` edge: the property is symmetric only, with no",
          "transitivity and no property chain (decision of 11 Dec 2026). Every edge comes from the",
          "declared 2 sigma rule over a computed `TensionMetric`, so 'self', 'below 2sigma' and",
          "'no metric' must all be 0 in the last column.", ""]
    (out / "report.md").write_text("\n".join(L))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
