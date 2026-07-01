# Prototype CosmoOnto Knowledge Graph

`prototype-kg.ttl` is a small demonstration graph for the paper draft. It models published-style cosmological constraints from Planck 2018, DESI DR1, KiDS-1000, and DES Y3 using CosmoOnto v0.2 terms.

The graph is intentionally compact. Values are included to support query demonstrations, not to replace the original publications.

## Queries

- `queries/q1-s8-constraints.sparql`: list experiments that constrain `S_8`.
- `queries/q2-degenerate-parameters.sparql`: list distinct parameter degeneracy pairs.
- `queries/q3-tensions-over-2sigma.sparql`: list tensions with `tensionSigma > 2`.
- `queries/q4-posterior-provenance.sparql`: show the provenance chain from a constraint to the generating inference process and producing survey.
- `queries/q5-crate-provenance.sparql`: query `ro-crate-metadata.json` itself for demo constraints, parameters, generating inference run, and posterior-summary source file.

## Run the Demo

From the RO-Crate root:

```bash
python3 kg/run_queries.py
```

The runner uses `rdflib` to execute `q1`-`q4` against `kg/prototype-kg.ttl` and `q5` against `ro-crate-metadata.json`. It writes Markdown result tables to `kg/results/`.

Expected row counts:

- `q1-s8-constraints.sparql`: 3 rows.
- `q2-degenerate-parameters.sparql`: 1 row.
- `q3-tensions-over-2sigma.sparql`: 2 rows.
- `q4-posterior-provenance.sparql`: 14 rows.
- `q5-crate-provenance.sparql`: 3 rows.

The committed files in `kg/results/` are the current query outputs. They make the demo inspectable in an RO-Crate viewer even though the viewer itself does not execute SPARQL.

## Demo Use

Load `prototype-kg.ttl` into any RDF store or SPARQL workbench, then run the query files in `queries/`. The graph uses a crate-relative base so `ontology/cosmo-onto.ttl#` resolves to the ontology at the RO-Crate root; the query files use the matching relative path from `kg/queries/`.

For the RO-Crate metadata query, load `ro-crate-metadata.json` as JSON-LD and run `queries/q5-crate-provenance.sparql`.
