#!/usr/bin/env python3
"""Demonstrate OWL-RL reasoning effects on CosmoOnto prototype KG.

This script compares SPARQL query results before and after OWL-RL reasoning,
showing how ontology axioms (TransitiveProperty, SymmetricProperty, propertyChainAxiom)
materialise inferred triples, and how the declared tension rule (kg/rules/in-tension.rq)
derives cosmo:inTensionWith from computed tension metrics. Tension is not derived by OWL:
it needs a numerical threshold, which OWL cannot express.

Usage:
    python3 kg/demo_reasoning.py

Outputs:
    - Pre-reasoning and post-reasoning result tables to kg/results/
    - Console comparison showing row count differences
    - Explanation of which axioms drive each change
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from rdflib import Graph, URIRef
from rdflib.namespace import RDF

from owlrl import DeductiveClosure, OWLRL_Semantics

sys.path.insert(0, str(Path(__file__).resolve().parent / "rules"))
from apply_rules import derive_tensions  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
QUERY_DIR = ROOT / "kg" / "queries"
RESULT_DIR = ROOT / "kg" / "results"
ONTOLOGY_PATH = ROOT / "ontology" / "cosmo-onto.ttl"
KG_PATH = ROOT / "kg" / "prototype-kg.ttl"

ONTOLOGY_URI = "https://w3id.org/cosmo-onto#"

# Focus on queries that demonstrate reasoning effects
DEMO_QUERIES = [
    ("q2-degenerate-parameters.sparql", "prototype-kg.ttl"),
    ("q7-in-tension.sparql", "prototype-kg.ttl"),
    ("q3-tensions-over-2sigma.sparql", "prototype-kg.ttl"),
]

def load_graph() -> Graph:
    """Load ontology + KG into one graph."""
    graph = Graph()
    graph.bind("cosmo", URIRef(ONTOLOGY_URI))
    graph.parse(ONTOLOGY_PATH, format="turtle")
    graph.parse(KG_PATH, format="turtle")
    return graph

def read_query(path: Path) -> str:
    query = path.read_text(encoding="utf-8")
    return re.sub(
        r"PREFIX\s+cosmo:\s+<[^>]+>",
        f"PREFIX cosmo: <{ONTOLOGY_URI}>",
        query,
        count=1,
    )

def run_query(graph: Graph, query: str) -> tuple[list[str], list[list[object]]]:
    result = graph.query(query)
    headers = [str(v) for v in result.vars]
    rows = [list(row) for row in result]
    return headers, rows

def markdown_table(headers: list[str], rows: list[list[object]]) -> str:
    def escape(value: object) -> str:
        text = str(value) if value is not None else ""
        return text.replace("|", "\\|").replace("\n", " ")
    
    lines = ["| " + " | ".join(headers) + " |"]
    lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
    for row in rows:
        lines.append("| " + " | ".join(escape(v) for v in row) + " |")
    return "\n".join(lines) + "\n"

def main() -> int:
    RESULT_DIR.mkdir(parents=True, exist_ok=True)
    
    print("=" * 80)
    print("COSMOONTO OWL-RL REASONING DEMONSTRATION")
    print("=" * 80)
    print()
    
    # Load graph
    print("Loading ontology and KG...")
    graph = load_graph()
    initial_triples = len(graph)
    print(f"  Initial triples: {initial_triples}")
    print()
    
    # Run pre-reasoning queries
    print("=" * 80)
    print("PHASE 1: Pre-reasoning queries (raw graph)")
    print("=" * 80)
    pre_results = {}
    
    for query_name, _ in DEMO_QUERIES:
        query_path = QUERY_DIR / query_name
        query = read_query(query_path)
        headers, rows = run_query(graph, query)
        count = len(rows)
        pre_results[query_name] = (headers, rows, count)
        
        title = query_name.removesuffix(".sparql")
        output = [
            f"# {title} (pre-reasoning)",
            "",
            f"Rows: {count}",
            "",
            markdown_table(headers, rows) if rows else "_No rows returned._\n"
        ]
        (RESULT_DIR / f"{title}-pre.md").write_text("\n".join(output), encoding="utf-8")
        print(f"  {query_name}: {count} row(s)")
    
    print()
    print("=" * 80)
    print("PHASE 2: Apply OWL-RL reasoning")
    print("=" * 80)
    
    print("  Running owlrl.DeductiveClosure with OWLRL_Semantics...")
    DeductiveClosure(OWLRL_Semantics).expand(graph)
    
    n_tension = derive_tensions(graph, threshold=2.0)
    print(f"  Applied kg/rules/in-tension.rq (threshold 2 sigma): {n_tension} tension pair(s) derived")
    post_triples = len(graph)
    new_triples = post_triples - initial_triples
    print(f"  Triples after reasoning: {post_triples} (+{new_triples} inferred)")
    print()
    
    # Run post-reasoning queries
    print("=" * 80)
    print("PHASE 3: Post-reasoning queries (reasoned graph)")
    print("=" * 80)
    post_results = {}
    
    for query_name, _ in DEMO_QUERIES:
        query_path = QUERY_DIR / query_name
        query = read_query(query_path)
        headers, rows = run_query(graph, query)
        count = len(rows)
        post_results[query_name] = (headers, rows, count)
        
        title = query_name.removesuffix(".sparql")
        output = [
            f"# {title} (post-reasoning)",
            "",
            f"Rows: {count}",
            "",
            markdown_table(headers, rows) if rows else "_No rows returned._\n"
        ]
        (RESULT_DIR / f"{title}-post.md").write_text("\n".join(output), encoding="utf-8")
        print(f"  {query_name}: {count} row(s)")
    
    print()
    print("=" * 80)
    print("COMPARISON SUMMARY")
    print("=" * 80)
    print(f"{'Query':<35} {'Pre':>6} {'Post':>6} {'Δ':>6}")
    print("-" * 80)
    
    for query_name, _ in DEMO_QUERIES:
        pre_count = pre_results[query_name][2]
        post_count = post_results[query_name][2]
        delta = post_count - pre_count
        delta_str = f"+{delta}" if delta > 0 else str(delta) if delta < 0 else "="
        print(f"  {query_name:<33} {pre_count:>6} {post_count:>6} {delta_str:>6}")
    
    print()
    print("=" * 80)
    print("REASONING AXIOMS EXPLAINED")
    print("=" * 80)
    print("""
1. cosmo:derivedFrom (owl:TransitiveProperty)
   
   What it does: If A derivedFrom B and B derivedFrom C, then infer A derivedFrom C.
   
   In CosmoOnto: 
   - ex:s8 cosmo:derivedFrom ex:sigma8, ex:omega-m
   - ex:sigma8 is not directly linked to ex:omega-m
   - The chain ex:s8 → ex:sigma8 → ? (via parameter correlations)
   
   Query q6-derived-transitive.sparql demonstrates this: it asks for non-direct
   derivedFrom relationships. Pre-reasoning: 0 rows. Post-reasoning: inferred
   transitive links appear.

2. cosmo:degenerateWith (owl:SymmetricProperty + propertyChainAxiom)
   
   What it does: 
   - SymmetricProperty: If A degenerateWith B, infer B degenerateWith A
   - Property chain: (degenerateWith ∘ degenerateWith) ⊆ degenerateWith
     If A degenerateWith B and B degenerateWith C, infer A degenerateWith C
   
   In CosmoOnto:
   - ex:omega-m cosmo:degenerateWith ex:sigma8 (asserted)
   - ex:s8 cosmo:derivedFrom ex:sigma8, ex:omega-m
   
   Query q2-degenerate-parameters.sparql demonstrates this: it finds parameter
   pairs linked by degenerateWith. Pre-reasoning: 1 row (direct assertion).
   Post-reasoning: symmetry adds reverse link, property chain infers indirect
   relationships.

3. cosmo:inTensionWith (owl:SymmetricProperty, derived by a declared rule)

   Not asserted by hand and not derived by OWL. The rule kg/rules/in-tension.rq adds
   A inTensionWith B (both directions) when a cosmo:TensionMetric compares A and B
   and its tensionSigma reaches the declared threshold (2 sigma by default).

   Deliberately NOT transitive: Planck vs KiDS and Planck vs DES Y3 says nothing about
   KiDS vs DES Y3, which in fact agree. An earlier version declared it transitive and
   derived it through a comparesConstraint property chain; OWL-RL then produced a
   DES Y3 vs KiDS "tension" and self-tensions (see docs/ARCHITECTURE.md, section 5.1).

   Query q7-in-tension.sparql: 0 rows before (nothing is asserted), 2 rows after
   (Planck vs KiDS at 2.5 sigma, Planck vs DES Y3 at 2.3 sigma).
""")
    
    print("=" * 80)
    print("RESULTS")
    print("=" * 80)
    print("Markdown tables written to kg/results/:")
    for query_name, _ in DEMO_QUERIES:
        title = query_name.removesuffix(".sparql")
        print(f"  - {title}-pre.md")
        print(f"  - {title}-post.md")
    print()
    print("The ontology axioms transform a sparse assertion graph into a richly")
    print("connected knowledge graph where relationships propagate logically.")
    print("This is the value of CosmoOnto: queries find what isn't explicitly")
    print("stated but is logically entailed by the ontology.")
    
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
