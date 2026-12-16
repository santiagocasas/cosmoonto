# W5 (stretch): a taxonomy of cosmological inference

Write `swarm/out/W5/taxonomy.yaml`: a concept scheme with these facets, each a tree of at most
three levels. Every concept that corresponds to an existing class in `ontology/cosmo-onto.ttl`
must name it in `maps_to` (exact local name, e.g. `Sampler`). Use `example_analyses` with ids
from `kg/constraints/h0_w0wa.yaml` to show each leaf is used; leave it empty if none is.

Facets:
1. `estimand`: what is inferred (model parameter, derived parameter, model-independent distance
   or rate, model comparison quantity).
2. `route`: direct distance ladder, inverse distance ladder, geometric, standard sirens, time delays.
3. `likelihood`: Gaussian, non-Gaussian / exact, simulation-based (implicit), emulated.
4. `inference_method`: posterior sampling (MCMC, nested), profile likelihood, Fisher forecast,
   simulation-based inference.
5. `summary_statistic`: posterior mean, median, MAP / best fit, profile maximum, credible vs
   confidence interval.
6. `tension_metric`: 1D Gaussian difference, parameter difference with covariance, Q_DMAP,
   suspiciousness, evidence ratio, posterior predictive.
7. `prior_treatment`: uniform, informative external, derived prior on a derived parameter.

```yaml
facet: tension_metric
concepts:
  - id: gaussian-1d-difference
    label: "1D Gaussian difference"
    broader: null
    definition: "<one sentence, no jargon>"
    maps_to: TensionMethod
    example_analyses: []
    reference: {arxiv: "...", loc: "...", quote: "..."}   # optional, validated if present
```

No numbers are needed here, so the main risk is invented references: only cite papers in
`swarm/corpus/`.

{{RULES}}
