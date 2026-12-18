<p align="center">
  <img src="assets/cosmoonto-logo.png" alt="CosmoOnto" width="520">
</p>

<p align="center"><b>An ontology for cosmological inference: which data, model, likelihood, prior and sampler stand behind a number.</b></p>

<p align="center">
<a href="https://santiagocasas.github.io/cosmoonto/">Demos</a> ·
<a href="https://santiagocasas.github.io/cosmoonto/planck/">Planck 2018 tables</a> ·
<a href="https://santiagocasas.github.io/cosmoonto/h0/">H₀ tension explorer</a> ·
<a href="https://santiagocasas.github.io/cosmoonto/graph/">Ontology graph</a> ·
<a href="https://santiagocasas.github.io/cosmoonto/ontology/">Ontology reference</a>
</p>

---

## Why

A published value such as H₀ = 67.4 ± 0.5 km/s/Mpc is not only a number. It depends on the
data that went in, the cosmological model, the likelihoods, the priors, the theory code and
the sampler. Papers describe these choices in prose, so asking *"which other results used the
same BAO data?"* means reading dozens of papers by hand.

This matters when we ask how independent our measurements are. In our compilation of 36
analyses of H₀ and dark energy, 14 use the same DESI DR2 BAO data product. They are not
14 independent BAO measurements.

CosmoOnto gives those choices names and rules, so that the questions can be asked of a
graph instead of a PDF.

## The idea in one example

A knowledge graph is a set of triples: subject → predicate → object.
The ontology defines which predicates exist and what they may connect.

```turtle
<…/chain/base_plikHM_TTTEEE_lowl_lowE_lensing_post_BAO>
    cosmo:employsLikelihood  <…/likelihood/BAO_DR12> .
```

In words: this Planck fit uses the BOSS DR12 BAO likelihood. Once such facts are recorded
for many fits, a SPARQL query returns every fit that used the same likelihood.

## How it fits together

```mermaid
flowchart LR
    G["Glossary<br/>what does the term mean?"] --> T["Taxonomy<br/>what is a kind of what?"]
    T --> O["Ontology<br/>how can things be related?"]
    O --> K["Knowledge graph<br/>facts about real analyses"]
    K --> Q["SPARQL queries,<br/>rules and shape checks"]
```

| Layer | What it is | Where |
|---|---|---|
| Ontology | OWL 2 vocabulary: 31 classes, 33 object properties, 10 datatype properties (v0.4), aligned with W3C PROV-O | [`ontology/cosmo-onto.ttl`](ontology/cosmo-onto.ttl) |
| Knowledge graph | Constraints and analyses written in that vocabulary | [`kg/`](kg/) |
| Rules | SPARQL rules, for example `inTensionWith`, plus SHACL shapes for consistency checks | [`kg/rules/`](kg/rules/), [`kg/shapes/`](kg/shapes/) |
| Package | RO-Crate that bundles a result with its provenance | [`ro-crate-metadata.json`](ro-crate-metadata.json) |

The ontology reuses PROV-O rather than replacing it: an inference run is a `prov:Activity`,
its inputs are `prov:used`, and CosmoOnto adds the cosmology-specific relations on top, such
as `assumesModel`, `employsLikelihood`, `usesPrior`, `usesSampler`, `constrains`,
`degenerateWith` and `inTensionWith`.

## Examples to explore

| Example | What it shows | Link |
|---|---|---|
| **Planck 2018 parameter tables** | 332 published tables from the Planck Legacy Archive grid, with dataset tags such as `plikHM`, `lowE` and `BAO` mapped to likelihoods and data products. Tag meanings are the archive's own; their mapping to components is ours and still being checked. | [explore](https://santiagocasas.github.io/cosmoonto/planck/) · [`kg/pla/`](kg/pla/) |
| **H₀ tension** | 36 analyses of H₀ and dark energy, 41 data products. Filter by model, data or tension and follow a value back to its inputs. | [explore](https://santiagocasas.github.io/cosmoonto/h0/) · [`kg/constraints/`](kg/constraints/) |
| **Ontology graph** | Interactive view of all classes and properties. | [open](https://santiagocasas.github.io/cosmoonto/graph/) |
| **Demo RO-Crate** | One weak-lensing and 21cm inference run, from the S₈ constraint back to its prior. | [below](#ro-crate) |

## Quick start

Needs [`uv`](https://docs.astral.sh/uv/) and Python ≥ 3.10. No API keys, no local PDFs.

```bash
make site        # build the website into docs/_site/
make docs        # build and open it in your browser
make graphview   # only the interactive ontology graph
make pylode      # standalone ontology reference
python -m pytest tests
```

`make site` runs the same build script as the GitHub Pages workflow. Each push to `main`
rebuilds the site.

Query the graph yourself:

```bash
python kg/run_queries.py          # the SPARQL queries in kg/queries/
python kg/demo_reasoning.py       # a small reasoning demo
```

## Repository layout

```
ontology/    cosmo-onto.ttl, JSON-LD context
kg/
  constraints/   H0 and dark-energy compilation (YAML → Turtle) and figures
  pla/           Planck Legacy Archive 2018 worked example
  queries/       SPARQL queries and their results
  rules/         rule-based inference (tensions)
  shapes/        SHACL shapes
docs/            website sources, concept notes, generated figures
scripts/         site build, graph view, RO-Crate check and drawing
talks/           slides for talks about the project
tests/           pytest checks for the Planck data, shapes and rules
provenance.ttl   record of AI assistance used in this repository
```

Longer notes: [architecture](docs/ARCHITECTURE.md) · [concepts](docs/CONCEPTS.md) ·
[glossary](docs/GLOSSARY.md) · [runbook](docs/RUNBOOK.md) · [reading list](docs/READING.md).

## RO-Crate

The repository root is itself an [RO-Crate](https://www.researchobject.org/ro-crate/):
`ro-crate-metadata.json` describes the files next to it. The crate shows a joint
weak-lensing and 21cm inference run with its data products, configuration, model,
likelihood, prior, sampler and the resulting constraints.

<p align="center">
  <img src="docs/figures/rocrate-slim.png" alt="Entity graph of the slim demo crate: an inference run linked to its inputs, outputs and constraints" width="900">
</p>

- `demo-crate/` is a slim version with a single run. Open it in
  [NovaCrate](https://novacrate.datamanager.kit.edu/editor) and follow the S₈ constraint back to the
  prior. Steps are in [`docs/RO-CRATE.md`](docs/RO-CRATE.md).
- Check the crate offline: `python scripts/check_crate.py`.
- Redraw the figure: `python scripts/draw_crate.py --crate demo-crate`.
- The payload files in `data/`, `config/` and `results/` are placeholders, not real survey data.
  The JSON-LD context is kept inline in `ro-crate-metadata.json` because NovaCrate handles it
  more robustly than a local external context.

## Status and honesty

- This is a methods demonstrator, not a production data service.
- Planck table labels were drafted with a language model and are being checked against the
  source PDFs. Report a wrong value as an issue.
- AI assistance used in this repository is recorded in [`provenance.ttl`](provenance.ttl).
- The authors remain responsible for scientific claims.

## Related standards and projects

Other fields already share machine-readable vocabularies:

- Provenance: [W3C PROV-O](https://www.w3.org/TR/prov-o/)
- Packaging: [RO-Crate](https://www.researchobject.org/ro-crate/)
- Languages: [RDF](https://www.w3.org/TR/rdf11-primer/), [OWL 2](https://www.w3.org/TR/owl2-overview/),
  [SPARQL](https://www.w3.org/TR/sparql11-query/), [SHACL](https://www.w3.org/TR/shacl/),
  [SKOS](https://www.w3.org/TR/skos-reference/)
- Biology: [Gene Ontology](https://geneontology.org/)
- Climate: [CF conventions](https://cfconventions.org/)
- Astronomy: [IVOA vocabularies](https://www.ivoa.net/documents/Vocabularies/),
  [Unified Astronomy Thesaurus](https://astrothesaurus.org/)
- Particle physics: [PDG](https://pdg.lbl.gov/) and [HEPData](https://www.hepdata.net/)

## Authors, citation, licence

Santiago Casas, RWTH Aachen University. Draft: *Towards an Ontology of Cosmological Inference*.
Code and ontology are released under the [MIT licence](LICENSE). Contributions and corrections
are welcome through issues and pull requests.

<p align="center">
  <img src="assets/cosmoonto-emblem.png" alt="CosmoOnto emblem" width="90">
</p>
