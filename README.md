# CosmoOnto v0.2 Demo RO-Crate

[CosmoOnto demos](https://santiagocasas.github.io/cosmoonto/) ·
[Planck 2018 tables](https://santiagocasas.github.io/cosmoonto/planck/) ·
[H₀ tension explorer](https://santiagocasas.github.io/cosmoonto/h0/) ·
[Interactive ontology graph](https://santiagocasas.github.io/cosmoonto/graph/) ·
[Ontology reference](https://santiagocasas.github.io/cosmoonto/ontology/)

### Publishing the demos

Select **Settings → Pages → Source → GitHub Actions** once. Each push to `main`
rebuilds the site. To publish an existing revision of `main`, use **Actions →
CosmoOnto Pages → Run workflow**. The workflow uploads only the landing page
and two standalone explorers plus the interactive graph and versioned ontology reference.
No copy in a personal website repository is needed.

The graph is rebuilt from `ontology/cosmo-onto.ttl` and `scripts/graph_view/template.html`.
Run `make graphview` for just the standalone `docs/graph/index.html`.

Edit `docs/pages/index.html` for the landing page, `kg/pla/explorer.html` for
Planck, or `docs/explorer/template.html` for H₀. The build reads the Planck
index and three `kg/pla/results/*.jsonl.gz` archives, and regenerates the H₀
graph from `kg/constraints/h0_w0wa.yaml`. It needs no API keys or local PDF.
Run `make docs` from the repository root to rebuild and open `docs/_site/index.html`
in your default browser. `make site` builds without opening a browser. Both use
the same build script as Pages and refresh the generated graphs and explorers.
Every build generates `docs/_site/ontology/index.html` directly from
`ontology/cosmo-onto.ttl` with pyLODE. Run `make pylode` to refresh the separate
standalone snapshot in `docs/pylode/cosmo-onto.html`.

### Demo crate

This is a small, self-contained RO-Crate demo for the paper draft "Towards an Ontology of Cosmological Inference".

It shows the idea that a cosmological inference result is not only a data file, but a linked research object containing:

- survey data products
- measured observables
- cosmological model assumptions
- likelihoods, priors, and sampler configuration
- theory code and sampler software agents
- posterior samples, summaries, and parameter constraints
- provenance links aligned with W3C PROV-O

The crate uses the local OWL/Turtle ontology in `ontology/cosmo-onto.ttl`. The companion context in `ontology/cosmo-context.jsonld` documents the JSON-LD term mappings, while the top-level `ro-crate-metadata.json` keeps the active context inline because this is more robust in NovaCrate than loading a local external context.

## Demo Contents

- `ro-crate-metadata.json`: primary source of truth for the RO-Crate graph.
- `ontology/cosmo-onto.ttl`: CosmoOnto v0.2 classes, properties, PROV-O alignments, labels, and comments.
- `data/`: dummy Euclid-like weak-lensing and SKAO-like 21cm summary products.
- `config/`: dummy CLASS, prior, and sampler configuration files.
- `results/`: dummy posterior samples and posterior summary.
- `kg/`: prototype knowledge graph of published-style constraints and SPARQL queries.

## Demo Path

Open `ro-crate-metadata.json` in NovaCrate and inspect `#joint-lss-inference-run`. It connects input data/configuration through `object`, outputs through `result`, and records `assumesModel`, `employsLikelihood`, `usesPrior`, `usesTheoryCode`, and `usesSampler` links. The posterior summary is represented both as a file and through first-class `cosmo:ParameterConstraint` nodes.
