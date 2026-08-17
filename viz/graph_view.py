#!/usr/bin/env python3
"""Query-driven KG subgraph visualizer for CosmoOnto.

Produces a focused interactive HTML graph (vis-network) or a Graphviz DOT file
showing only the nodes and edges relevant to a given scientific question.

Usage:
    python viz/graph_view.py --param s8 --out viz/s8-constraints.html
    python viz/graph_view.py --param w0 --param wa --out viz/w0wa.html
    python viz/graph_view.py --param s8 --tension-threshold 2.0 --out viz/s8-tensions.html
    python viz/graph_view.py --experiment planck-2018 --out viz/planck.html
    python viz/graph_view.py --param s8 --format dot --out viz/s8.dot

Options:
    --param PARAM           Filter by parameter slug(s) (repeatable).
    --experiment EXPERIMENT Filter by experiment slug(s) (repeatable).
    --tension-threshold N   Include only tensions with tensionSigma >= N.
    --out PATH              Output file path (.html for vis-network, .dot for Graphviz).
    --format {html,dot}     Output format (default: inferred from --out extension).
    --kg-dir PATH           KG directory (default: kg/ relative to repo root).

See docs/ROADMAP.md (Capability B) for full design specification.
"""

# TODO: implement this script.
#
# Implementation notes (from ROADMAP.md):
#
#   1. Load the merged KG:
#        graph = rdflib.ConjunctiveGraph()
#        for ttl in Path(kg_dir).glob("core.ttl"):
#            graph.parse(...)
#        for ttl in Path(kg_dir / "experiments").glob("*.ttl"):
#            graph.parse(...)
#        graph.parse(kg_dir / "tensions.ttl")
#      (same loader logic as kg/run_queries.py, extended for modular structure)
#
#   2. Build a focused subgraph SPARQL query from the CLI arguments:
#        - --param s8  → SELECT nodes where ?constraint cosmo:quantifies ex:s8
#          and their experiments (prov:wasGeneratedBy → prov:wasAssociatedWith)
#          and any tension metrics (cosmo:tensionQuantifiedBy)
#        - --tension-threshold N → filter cosmo:tensionSigma >= N
#        - --experiment planck-2018 → filter by survey rdfs:label or IRI fragment
#      Collect the result as (subject, predicate, object) triples for the subgraph.
#
#   3. Convert triples to a node/edge list:
#        - Nodes: all unique subjects + objects; label from rdfs:label or IRI fragment.
#        - Edges: predicate label from rdfs:label in the ontology or the local name.
#        - Color-code by rdf:type: Survey, InferenceProcess, ParameterConstraint,
#          TensionMetric, CosmologicalParameter, CosmologicalModel.
#
#   4. Emit output:
#      HTML (vis-network):
#        - Load template from viz/templates/vis_template.html
#        - Inject nodes/edges as inline JSON
#        - Write self-contained HTML (CDN link for vis-network JS)
#      DOT (Graphviz):
#        - Write a digraph{} with node shapes and edge labels
#        - Caller runs: dot -Tsvg out.dot > out.svg
#
#   5. Print the output path on stdout.
#
# DEPENDENCY NOTE:
#   - rdflib is required (already installed).
#   - vis-network is loaded from CDN; no Python dep needed for HTML output.
#   - dot is available at /usr/bin/dot for DOT/SVG output.
#   - No additional Python packages needed for the scaffold implementation.

import argparse
import sys


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--param", action="append", dest="params", default=[], metavar="PARAM",
                        help="Parameter slug to filter by (repeatable).")
    parser.add_argument("--experiment", action="append", dest="experiments", default=[], metavar="EXP",
                        help="Experiment slug to filter by (repeatable).")
    parser.add_argument("--tension-threshold", type=float, default=None, metavar="N",
                        help="Include tensions with tensionSigma >= N.")
    parser.add_argument("--out", required=True, metavar="PATH",
                        help="Output file path (.html or .dot).")
    parser.add_argument("--format", choices=["html", "dot"], default=None,
                        help="Output format (default: inferred from --out extension).")
    parser.add_argument("--kg-dir", default=None, metavar="PATH",
                        help="KG directory (default: kg/ at repo root).")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    # TODO: implement subgraph query, node/edge extraction, and output rendering.
    raise NotImplementedError(
        "viz/graph_view.py is a scaffold stub. See docs/ROADMAP.md Capability B "
        "for implementation instructions."
    )


if __name__ == "__main__":
    sys.exit(main())
