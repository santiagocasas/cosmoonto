#!/usr/bin/env python3
"""Demonstrate OWL-RL reasoning effects on CosmoOnto prototype KG.

This script compares SPARQL query results before and after OWL-RL reasoning,
showing how ontology axioms (SymmetricProperty, rdfs:subClassOf) materialise
inferred triples that make the KG more useful.

Tension is NOT inferred by OWL: it is computed numerically (tensionSigma) and the
inTensionWith edge is materialised by the SPARQL rule kg/rules/in-tension.sparql,
which is applied before the "pre" phase. OWL-RL then adds only what the axioms
entail (here, the symmetric reverse edge).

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

ROOT = Path(__file__).resolve().parents[1]
QUERY_DIR = ROOT / "kg" / "queries"
RESULT_DIR = ROOT / "kg" / "results"
ONTOLOGY_PATH = ROOT / "ontology" / "cosmo-onto.ttl"
KG_PATH = ROOT / "kg" / "prototype-kg.ttl"
RULE_PATH = ROOT / "kg" / "rules" / "in-tension.sparql"

ONTOLOGY_URI = "https://w3id.org/cosmo-onto#"

# Focus on queries that demonstrate reasoning effects
DEMO_QUERIES = [
    ("q2-degenerate-parameters.sparql", "prototype-kg.ttl"),
    ("q8-all-parameters.sparql", "prototype-kg.ttl"),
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

def apply_tension_rule(graph: Graph) -> int:
    """Materialise inTensionWith from computed TensionMetric values (not OWL)."""
    rule = RULE_PATH.read_text(encoding="utf-8")
    added = 0
    for triple in graph.query(rule):
        if triple not in graph:
            graph.add(triple)
            added += 1
    return added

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
    n_rule = apply_tension_rule(graph)
    print(f"  Tension rule materialised {n_rule} inTensionWith edge(s) from tensionSigma > 2")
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
1. cosmo:degenerateWith (owl:SymmetricProperty)
   The KG asserts omega-m degenerateWith sigma8 in ONE direction only.
   Symmetry entails the reverse edge. Not transitive, no self-chain.
   q2: the directed pair list doubles.

2. rdfs:subClassOf (DerivedCosmologicalParameter -> CosmologicalParameter)
   S_8 is typed only as a DerivedCosmologicalParameter, so a query for all
   CosmologicalParameters misses it until closure adds the type.
   q8: S_8 appears.

3. cosmo:inTensionWith (owl:SymmetricProperty, NOT transitive)
   Edges are materialised once per pair by kg/rules/in-tension.sparql from
   tensionSigma > 2 (OWL cannot do arithmetic). Closure adds the reverse
   direction. Planck-vs-KiDS and Planck-vs-DES entail nothing about
   KiDS-vs-DES, so no such edge is derived.
   q7: 2 directed edges -> 4.

4. q3 (tensions over 2 sigma) is unchanged by reasoning, on purpose: the
   numbers are computed, not inferred.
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
    print("Reasoning here is modest and sound: symmetry and subclass entailments make")
    print("queries complete. Quantitative claims (tension) are computed, then recorded.")
    
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
