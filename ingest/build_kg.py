#!/usr/bin/env python3
"""Generate per-experiment KG fragments from the constraint ingestion table.

Usage:
    python ingest/build_kg.py [--regenerate-prototype]

Reads:
    ingest/constraints.csv   - one row per parameter constraint
    ingest/parameters.csv    - parameter metadata (label, unit, is_derived)

Writes:
    kg/experiments/<experiment_id>.ttl  for each unique experiment_id in constraints.csv

With --regenerate-prototype also writes:
    kg/prototype-kg.ttl   (concatenation of core.ttl + tensions.ttl + experiments/*.ttl)

See docs/ROADMAP.md (Capability A) for the full input schema specification.
"""

# TODO: implement this script.
#
# Implementation notes (from ROADMAP.md):
#
#   1. Parse ingest/parameters.csv into a dict:
#         parameter_id -> {label, unit, is_derived, derived_from_ids}
#
#   2. Parse ingest/constraints.csv (skip lines starting with '#'):
#         Group rows by experiment_id.
#
#   3. For each experiment:
#        a. Determine the output path: kg/experiments/<experiment_id>.ttl
#        b. Build an rdflib Graph with:
#             @base <../../>          (two levels up from kg/experiments/)
#             @prefix cosmo: <ontology/cosmo-onto.ttl#>
#             @prefix ex: <https://example.org/cosmo-onto/kg/>
#             @prefix prov: <http://www.w3.org/ns/prov#>
#             @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#>
#             @prefix xsd: <http://www.w3.org/2001/XMLSchema#>
#        c. Create the Survey instance (ex:<experiment_id>) with rdfs:label.
#        d. Create the InferenceProcess instance (ex:<experiment_id>-analysis):
#             cosmo:assumesModel ex:<model_id>
#             prov:wasAssociatedWith ex:<experiment_id>
#        e. For each constraint row:
#             - Create ex:<experiment_id>-<parameter_id> as cosmo:ParameterConstraint
#             - Add: cosmo:quantifies, cosmo:centralValue, cosmo:uncertaintyPlus,
#               cosmo:uncertaintyMinus, cosmo:confidenceLevel, cosmo:producedBy,
#               prov:wasGeneratedBy
#             - If parameters.csv says is_derived=true: use cosmo:DerivedCosmologicalParameter
#        f. Ensure parameter individuals (ex:<parameter_id>) exist in kg/core.ttl;
#           if not found and not already in any loaded fragment, add a stub to core.ttl.
#        g. Serialize the graph as Turtle to the output path.
#
#   4. If --regenerate-prototype:
#        Concatenate kg/core.ttl + kg/tensions.ttl + kg/experiments/*.ttl →
#        kg/prototype-kg.ttl  (with a header comment noting it is auto-generated).
#
# NOTE: The model instance (ex:<model_id>, e.g. ex:flat-lcdm) is defined in kg/core.ttl.
#       Ingestion script must not duplicate it; it emits only experiment-local triples.

raise NotImplementedError(
    "ingest/build_kg.py is a scaffold stub. See docs/ROADMAP.md Capability A for "
    "implementation instructions."
)
