# CosmoOnto v0.2 Demo RO-Crate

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
