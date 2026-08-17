#!/usr/bin/env python3
"""CosmoOnto KG validation harness.

Runs all consistency checks and exits 0 if all pass, 1 if any fail.

Usage:
    python kg/check.py             # run all checks
    python kg/check.py --fix       # also regenerate prototype-kg.ttl from modular fragments
    python kg/check.py --skip-shacl  # skip SHACL check even if pyshacl is installed

Checks (in order):
  1. Parse check: all *.ttl and ro-crate-metadata.json parse without error.
  2. hasPart ↔ @graph ↔ disk: every crate hasPart entry has a @graph entity and
     exists on disk; warn on on-disk files that should be in hasPart.
  3. Term consistency: every cosmo: term used in any TTL or crate JSON-LD is
     declared in ontology/cosmo-onto.ttl.
  4. SHACL validation (optional, requires pyshacl): validate KG triples against
     ontology/cosmo-shapes.ttl.
  5. Query row assertions: run q1–q5 and assert expected row counts.
  6. ParameterConstraint completeness: every cosmo:ParameterConstraint has
     centralValue, uncertaintyPlus, uncertaintyMinus, confidenceLevel,
     quantifies, and prov:wasGeneratedBy.

See docs/ROADMAP.md (Capability D2) for the full specification.
"""

# TODO: implement this script.
#
# Implementation notes:
#
#   ROOT = Path(__file__).resolve().parents[1]
#
#   CHECK 1 — Parse:
#     for ttl in [ROOT/"kg/prototype-kg.ttl", ROOT/"kg/core.ttl",
#                 ROOT/"kg/tensions.ttl", *list((ROOT/"kg/experiments").glob("*.ttl")),
#                 ROOT/"ontology/cosmo-onto.ttl", ROOT/"ontology/cosmo-shapes.ttl"]:
#         rdflib.Graph().parse(ttl, format="turtle")
#     rdflib.Graph().parse(ROOT/"ro-crate-metadata.json", format="json-ld")
#
#   CHECK 2 — hasPart coverage:
#     Load ro-crate-metadata.json as JSON.
#     Extract root dataset hasPart list → set of relative paths.
#     Extract @graph @id values → set of entity IRIs.
#     For each hasPart path: assert file exists on disk AND has a @graph entity.
#
#   CHECK 3 — Term consistency:
#     Extract all cosmo: terms from each TTL using regex or rdflib predicate walk.
#     Load ontology/cosmo-onto.ttl into a Graph.
#     For each used term: assert it appears as subject in the ontology graph.
#
#   CHECK 4 — SHACL (optional):
#     try:
#         import pyshacl
#         conforms, results_graph, results_text = pyshacl.validate(
#             kg_graph, shacl_graph=shapes_graph, abort_on_first=False)
#         if not conforms: print results and mark failure
#     except ImportError:
#         print("pyshacl not installed; skipping SHACL check.")
#
#   CHECK 5 — Query row assertions:
#     Import run_queries.main or replicate QUERY_TARGETS.
#     Expected counts: {"q1": 3, "q2": 1, "q3": 2, "q4": 14, "q5": 3}
#     NOTE: counts will change when modular split is complete and more
#     experiments are added via ingestion; update expected counts after D1.
#
#   CHECK 6 — Constraint completeness:
#     REQUIRED_PROPS = [cosmo:centralValue, cosmo:uncertaintyPlus,
#                       cosmo:uncertaintyMinus, cosmo:confidenceLevel,
#                       cosmo:quantifies, prov:wasGeneratedBy]
#     Find all ?c rdf:type cosmo:ParameterConstraint in merged KG.
#     For each: assert all REQUIRED_PROPS have at least one value.
#
#   --fix:
#     Regenerate kg/prototype-kg.ttl by concatenating:
#       kg/core.ttl + kg/tensions.ttl + kg/experiments/*.ttl (sorted)
#     with a header comment marking it as auto-generated.

import argparse
import sys


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--fix", action="store_true",
                        help="Regenerate kg/prototype-kg.ttl from modular fragments after checks.")
    parser.add_argument("--skip-shacl", action="store_true",
                        help="Skip SHACL validation even if pyshacl is installed.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    raise NotImplementedError(
        "kg/check.py is a scaffold stub. See docs/ROADMAP.md Capability D2 for "
        "implementation instructions."
    )


if __name__ == "__main__":
    sys.exit(main())
