# Towards an Ontology of Cosmological Inference

**Draft v0.2 — For internal circulation**

*[Author names] | [Affiliations] | [Date]*

---

## Abstract

The next decade of large-scale structure surveys — Euclid, DESI, the Vera Rubin Observatory, and the Square Kilometre Array — will produce cosmological parameter constraints at an unprecedented rate and from heterogeneous probes. Yet the research objects underlying these results — survey data products, likelihood functions, prior specifications, theory codes, sampler configurations, and posterior summaries — are currently described in natural language alone, with no shared machine-readable semantic layer.

This makes systematic comparison across experiments, reproducibility auditing, and automated tension analysis laborious and error-prone. We argue that a formal ontology for cosmological inference, aligned with established provenance and research-object standards, can close this gap.

We present a first-draft ontology, CosmoOnto, expressed in OWL 2 / Turtle, covering the inference chain from survey to posterior. We align it with the W3C PROV Ontology (PROV-O) to enable standard provenance queries, and demonstrate its use through an RO-Crate research object packaging a joint weak-lensing and 21-cm intensity-mapping inference scenario. We encode a small prototype knowledge graph of published results from Planck, DESI, KiDS-1000, and DES Year 3, and show that non-trivial queries — including automated tension detection — can be answered with a handful of SPARQL statements. We discuss the roadmap towards a community knowledge graph of cosmological parameter constraints, and argue that the H₀ and S₈ tensions are partly a semantic interoperability problem.

---

## Table of Contents

1. Introduction
2. Background: what is an ontology, and why does cosmology need one?
3. Related work
4. The CosmoOnto ontology
5. RO-Crate instantiation: a worked example
6. Prototype knowledge graph
7. Discussion
8. Conclusion
9. References

---

## 1. Introduction

Modern cosmology is a precision science. The parameters of the standard ΛCDM model are constrained to the percent level by multiple independent probes: the cosmic microwave background (CMB), baryon acoustic oscillations (BAO), weak gravitational lensing, galaxy clustering, Type Ia supernovae, and 21-cm intensity mapping, among others. Each probe produces its own data pipeline, likelihood function, prior assumptions, and posterior distribution. When multiple probes are combined — as is routine in joint analyses — the full provenance of the result becomes opaque.

This opacity has practical consequences. The so-called cosmological tensions — the ~5σ discrepancy in the Hubble constant H₀ between early-universe CMB measurements (Planck Collaboration 2020) and late-universe distance-ladder calibrations (Riess et al. 2022), and the ~3σ S₈ discordance between CMB and weak-lensing analyses — have triggered an enormous literature debating whether the disagreements are statistical flukes, systematic artefacts, or evidence for new physics.

Yet much of this debate is conducted without a formal model of what exactly is being compared: which parameters, under which model assumptions, with which likelihood approximations, and from which data versions. The same parameter name, Ω_m, can mean subtly different things in different analyses depending on whether neutrino masses are fixed or free, whether spatial flatness is assumed, and whether a frequentist or Bayesian credible interval is quoted.

The biomedical and genomics communities faced an analogous challenge two decades ago. Their response — the Gene Ontology (Ashburner et al. 2000), the Sequence Ontology, and the broader Open Biomedical Ontologies ecosystem — is now foundational infrastructure. It enables automated integration of results across thousands of studies, powers clinical decision support systems, and is a prerequisite for FAIR data compliance. Cosmology has no equivalent.

In this paper we take the first step toward filling that gap. Our contributions are:

- **CosmoOnto**, a first-draft OWL 2 ontology covering the cosmological inference chain, aligned with the W3C PROV Ontology for provenance interoperability.
- A demonstration of how CosmoOnto annotates a research object using the RO-Crate specification, packaging data, software, configuration, and results in a single semantically-typed artefact.
- A prototype knowledge graph encoding published parameter constraints from four major experiments, with SPARQL queries demonstrating automated tension detection.
- A discussion of the roadmap toward community-scale KG population from the published literature using large language models and structured extraction.

The paper is intended primarily for the cosmology community. We therefore provide in Section 2 a self-contained introduction to the key concepts from ontology engineering and knowledge representation. Readers from the semantic web community may proceed directly to Section 3.

---

## 2. Background: What Is an Ontology, and Why Does Cosmology Need One?

### 2.1 Ontologies: a brief introduction for cosmologists

The word *ontology* comes from philosophy, where it denotes the study of what exists. In computer science it has a more specific meaning: a formal, explicit specification of a shared conceptualisation of a domain (Gruber 1993). Concretely, an ontology defines:

- **Classes** (also called *concepts* or *types*): the kinds of things that exist in the domain. In our context: `Survey`, `CosmologicalParameter`, `InferenceProcess`, `PosteriorSummary`.
- **Object properties** (also called *relations*): typed links between individuals of different classes. Examples: `assumesModel`, `constrains`, `degenerateWith`.
- **Data properties**: typed attributes that attach literal values (numbers, strings, dates) to individuals. Examples: `centralValue`, `confidenceLevel`.
- **Individuals** (also called *instances*): specific named entities — e.g. the Planck 2018 TT+TE+EE+lowE analysis, the parameter σ₈, the CLASS Boltzmann code.
- **Axioms**: logical statements constraining the interpretation — for instance, that `degenerateWith` is symmetric, or that every `InferenceProcess` must assume exactly one `CosmologicalModel`.

Ontologies are typically written in OWL 2 (the Web Ontology Language, a W3C standard), serialised in RDF (Resource Description Framework) using the Turtle syntax. RDF represents all knowledge as *triples* of the form (subject, predicate, object). For example:

```turtle
planck2018:sigma8_constraint  cosmo:centralValue   0.811 .
planck2018:sigma8_constraint  cosmo:constrains     cosmo:sigma8 .
planck2018:sigma8_constraint  prov:wasGeneratedBy  planck2018:TT_TE_EE_inference .
```

A collection of such triples forms a *knowledge graph* (KG), which can be queried using SPARQL — a query language analogous to SQL for relational databases. The analogy to cosmological parameter tables should be clear: where a paper prints a table of constraints, a KG stores the same information with typed edges that a machine can traverse.

### 2.2 FAIR data and provenance

The FAIR principles (Findable, Accessible, Interoperable, Reusable; Wilkinson et al. 2016) have become a standard requirement for research data management across most major funding agencies. The Interoperable and Reusable pillars in particular call for data to use formal vocabularies and to include rich provenance metadata. Current cosmological data releases — even exemplary ones such as the Planck Legacy Archive or the DESI data release portal — satisfy the Findable and Accessible criteria reasonably well, but fall short on formal interoperability: metadata is human-readable but not machine-interpretable in a shared semantic framework.

### 2.3 PROV-O: the W3C provenance ontology

The W3C PROV Ontology (PROV-O; Lebo et al. 2013) is a lightweight, widely-adopted standard for representing the provenance of digital artefacts. Its core model has three classes:

- `prov:Entity` — a physical, digital, or conceptual thing. In our context: a data file, a posterior chain, a cosmological model specification.
- `prov:Activity` — something that occurred over a period of time and acted upon or generated entities. In our context: an inference run, a data reduction pipeline, a Monte Carlo sampling.
- `prov:Agent` — something that bears responsibility for an activity or entity. In our context: a survey collaboration, a software package, a researcher.

The three key provenance relations are `prov:wasGeneratedBy` (Entity ← Activity), `prov:used` (Activity → Entity), and `prov:wasAssociatedWith` (Activity → Agent). By aligning CosmoOnto classes as subclasses of these PROV-O primitives, every inference result automatically inherits standard provenance semantics without requiring any cosmology-specific vocabulary in a PROV-aware tool.

### 2.4 RO-Crate: packaging research objects

RO-Crate (Soiland-Reyes et al. 2022) is a community specification for packaging research data with its metadata, built on Schema.org and JSON-LD. An RO-Crate is a directory containing a mandatory `ro-crate-metadata.json` file that describes all artefacts, their types, and their relationships. RO-Crates are already used in bioinformatics, digital humanities, and astronomy. We use an RO-Crate as the reference instantiation of CosmoOnto concepts in Section 5.

### 2.5 Knowledge graphs in science

A *knowledge graph* (KG) is a graph-structured knowledge base where nodes represent entities and edges represent typed relations. Large scientific KGs exist in genomics (UniProt), chemistry (PubChem), and clinical medicine (SNOMED-CT). In astrophysics, NASA ADS and SIMBAD are functionally proto-knowledge-graphs, but they do not expose formal ontological types or SPARQL endpoints. The IVOA has produced controlled vocabularies and data models, but not a full inference-chain ontology of the kind we propose here.

---

## 3. Related Work

### 3.1 Astronomical vocabularies and data models

The International Virtual Observatory Alliance (IVOA) has produced a suite of data models and vocabularies relevant to astronomy, including the Unified Content Descriptors (UCDs) for labelling physical quantities, the ObsCore data model for observational data discovery, and the ProvDM provenance data model (Servillat et al. 2021), which applies PROV-O concepts to astronomical observation pipelines. These are important complementary standards; however, they focus on observational data rather than the inference chain that takes observations to cosmological parameter posteriors.

The Unified Astronomy Thesaurus (UAT) provides a hierarchical controlled vocabulary of ~2,000 astronomical concepts including cosmological ones. It is used for article tagging in AAS journals. The UAT is a thesaurus rather than an OWL ontology: it defines terms and SKOS relationships but not the relational structure of an inference pipeline.

### 3.2 Provenance in astrophysical pipelines

Several groups have applied provenance standards to specific astrophysical pipelines, including efforts within the LSST/Rubin Data Management framework and ESA's Datalabs platform. These efforts are typically pipeline-specific and do not attempt to define a reusable domain ontology. **[TODO: expand with specific citations]**

### 3.3 Biomedical ontologies as a model

The Gene Ontology (GO; Ashburner et al. 2000) provides the canonical existence proof that a community-curated ontology can transform a field's data integration capacity. The OBO Foundry (Smith et al. 2007) subsequently established principles for interoperable biomedical ontologies with wide applicability: orthogonality, open licensing, collaborative maintenance, and alignment with upper ontologies. We adopt analogous principles in the design of CosmoOnto.

### 3.4 NanoPublications and structured results

The NanoPublication framework (Groth et al. 2010) proposes packaging a single scientific claim together with its provenance and context as a self-contained RDF artefact — a model directly applicable to individual parameter constraints. A cosmological parameter constraint such as "Ω_m = 0.315 ± 0.007 from Planck 2018 under flat ΛCDM" is a natural nanopublication candidate. Our `ParameterConstraint` class can be seen as the cosmology-specific instantiation of this concept.

### 3.5 LLMs for structured scientific information extraction

Recent work has demonstrated that large language models can extract structured information from scientific papers with high accuracy when guided by a schema. This is directly relevant to our KG population roadmap (Section 7.2), as it suggests a semi-automated pipeline for ingesting the published constraint literature at scale. **[TODO: cite specific extraction papers]**

---

## 4. The CosmoOnto Ontology

### 4.1 Design principles

We designed CosmoOnto according to the following principles, informed by OBO Foundry guidelines and the specific needs of cosmological inference:

- **Minimal commitment.** The ontology asserts only what is needed to enable the target use cases. It does not axiomatise the physics of ΛCDM or encode the mathematical structure of Boltzmann equations.
- **PROV-O alignment.** Every class that participates in a provenance chain is a subclass of the corresponding PROV-O primitive, ensuring generic provenance queries work without cosmology-specific SPARQL.
- **RO-Crate sync.** All classes and properties used in our reference RO-Crate are declared in the TTL. A mismatch between ontology and crate metadata is treated as an error.
- **Extensibility.** Classes are designed to be subclassed — e.g. a future `cosmo:CMBExperiment` as a subclass of `cosmo:Survey`, or `cosmo:SimulationBasedLikelihood` as a subclass of `cosmo:Likelihood`.
- **SKOS labels.** Every class and property carries `rdfs:label` and `rdfs:comment`. Where cosmological notation differs from common terminology, `skos:altLabel` is used.

### 4.2 Class hierarchy

The class hierarchy is organised in four tiers following the natural flow of a cosmological analysis:

**Observational tier:** `cosmo:Survey` (⊑ `prov:Organization`) produces `cosmo:SurveyDataProduct` (⊑ `prov:Entity`), which measures a `cosmo:Observable`. A `cosmo:Likelihood` (⊑ `prov:Entity`) encodes how data constrains models.

**Model tier:** `cosmo:CosmologicalModel` (⊑ `prov:Entity`) collects `cosmo:CosmologicalParameter` instances. `cosmo:DerivedCosmologicalParameter` (⊑ `cosmo:CosmologicalParameter`) covers quantities such as S₈ that are deterministic functions of primary parameters.

**Software tier:** `cosmo:TheoryCode` (⊑ `prov:SoftwareAgent`) with subclass `cosmo:BoltzmannCode`, and `cosmo:Sampler` (⊑ `prov:SoftwareAgent`). Configuration artefacts (`TheoryConfiguration`, `SamplerConfiguration`, `PriorSpecification`) are all ⊑ `prov:Entity`.

**Inference & output tier:** `cosmo:InferenceProcess` (⊑ `prov:Activity`) is the central hub. It generates `cosmo:PosteriorSample`, which is summarised into a `cosmo:PosteriorSummary` containing `cosmo:ParameterConstraint` instances.

**Tension tier:** `cosmo:TensionMetric` quantifies disagreement between two `cosmo:ParameterConstraint` instances via the symmetric property `cosmo:inTensionWith`.

> **Figure 1 [placeholder]:** Full class hierarchy diagram with PROV-O alignment shown in a contrasting colour.

### 4.3 Object properties

| Property | Domain | Range | PROV-O super-property |
|---|---|---|---|
| `measures` | `SurveyDataProduct` | `Observable` | — |
| `producedBy` | `SurveyDataProduct` | `Survey` | `prov:wasAttributedTo` |
| `hasParameter` | `CosmologicalModel` | `CosmologicalParameter` | — |
| `derivedFrom` | `DerivedCosmologicalParameter` | `CosmologicalParameter` | `prov:wasDerivedFrom` |
| `degenerateWith` * | `CosmologicalParameter` | `CosmologicalParameter` | — |
| `assumesModel` | `InferenceProcess` | `CosmologicalModel` | `prov:used` |
| `employsLikelihood` | `InferenceProcess` | `Likelihood` | `prov:used` |
| `usesPrior` | `InferenceProcess` | `PriorSpecification` | `prov:used` |
| `usesTheoryCode` | `InferenceProcess` | `TheoryCode` | `prov:wasAssociatedWith` |
| `usesSampler` | `InferenceProcess` | `Sampler` | `prov:wasAssociatedWith` |
| `constrains` | `SurveyDataProduct` ∪ `PosteriorSummary` | `CosmologicalParameter` | — |
| `quantifies` | `ParameterConstraint` | `CosmologicalParameter` | — |
| `summarisedBy` | `PosteriorSample` | `PosteriorSummary` | `prov:wasDerivedFrom` |
| `inTensionWith` * | `ParameterConstraint` | `ParameterConstraint` | — |
| `tensionQuantifiedBy` | `ParameterConstraint` | `TensionMetric` | — |

\* Declared `owl:SymmetricProperty`. A single triple suffices; the OWL reasoner infers the converse automatically.

A notable design choice is the encoding of parameter degeneracies as a first-class symmetric edge. In weak-lensing analyses, Ω_m and σ₈ are strongly correlated along the S₈ direction; typing this relationship enables a reasoner to warn when an analysis constrains only one of two degenerate parameters.

### 4.4 Data properties

| Property | Domain | Range | Notes |
|---|---|---|---|
| `centralValue` | `ParameterConstraint` | `xsd:double` | Posterior mean or mode |
| `uncertaintyPlus` | `ParameterConstraint` | `xsd:double` | Upper 1σ uncertainty |
| `uncertaintyMinus` | `ParameterConstraint` | `xsd:double` | Lower 1σ uncertainty |
| `confidenceLevel` | `ParameterConstraint` | `xsd:double` | Default 0.68 |
| `tensionSigma` | `TensionMetric` | `xsd:double` | Gaussian σ pull |
| `parameterUnit` | `CosmologicalParameter` | `xsd:string` | e.g. km/s/Mpc for H₀ |
| `fiducialValue` | `CosmologicalParameter` | `xsd:double` | Reference value for forecasts |

### 4.5 PROV-O alignment

The alignment strategy is subclassing rather than equivalence assertion. This is a deliberate conservative choice: cosmology-specific classes carry more specific semantics than their PROV-O parents, and declaring equivalence would incorrectly allow any `prov:Activity` to be treated as an `InferenceProcess`. By contrast, subclassing ensures that any PROV-aware tool can query the graph using generic PROV vocabulary, while a cosmology-aware tool can exploit the finer-grained classes.

Cosmology-specific object properties are declared as `rdfs:subPropertyOf` their PROV-O counterparts wherever a natural alignment exists. For instance, `assumesModel` is a sub-property of `prov:used`, and `usesTheoryCode` is a sub-property of `prov:wasAssociatedWith`. This means a generic PROV query for `prov:used` will return the model, likelihood, prior, and data all at once, while a focused query for `cosmo:assumesModel` returns only the model.

> **Figure 2 [placeholder]:** PROV-O alignment diagram showing the three PROV-O primitives and the CosmoOnto subclasses branching from each.

---

## 5. RO-Crate Instantiation: A Worked Example

To demonstrate the ontology in a concrete setting, we package a synthetic joint cosmological inference scenario as an RO-Crate. The scenario combines a Euclid-like weak-lensing two-point summary statistic and a SKAO-like 21-cm intensity-mapping power spectrum, analysed jointly under flat ΛCDM using the CLASS Boltzmann solver.

The `ro-crate-metadata.json` uses an inline JSON-LD context mapping CosmoOnto terms into the Schema.org base used by RO-Crate 1.2. The inference run is represented as a Schema.org `CreateAction` with `additionalType cosmo:InferenceProcess`, connecting inputs to outputs via `object` and `result` properties, and carrying `assumesModel`, `usesTheoryCode`, and `usesSampler` edges to their respective nodes.

### 5.1 Key features illustrated

- **Typed data products.** The FITS files carry `measures` edges to their observables and `constrains` edges to the parameters they constrain — enabling the query "which files provide information on σ₈?" without reading the file contents.
- **Model provenance.** The flat ΛCDM model node enumerates its parameters via `hasParameter`, so a query can verify that the prior file covers all free parameters.
- **Symmetric degeneracy.** A single triple "Ω_m `cosmo:degenerateWith` σ₈" is sufficient; the OWL reasoner infers the converse automatically.
- **PROV-O compatibility.** Because `cosmo:InferenceProcess` subclasses `prov:Activity`, a standard PROV query for `?chain prov:wasGeneratedBy ?run` returns the result chain without any cosmology-specific vocabulary.

The full `ro-crate-metadata.json` and `cosmo-onto.ttl` are included in the supplementary material and are browsable with the NovaCrate tool.

> **Figure 3 [placeholder]:** NovaCrate screenshot showing the RO-Crate graph, with file nodes, the inference process action, model and parameter nodes, and colour-coded edge types.

---

## 6. Prototype Knowledge Graph

### 6.1 Encoded results

To demonstrate the KG use case, we manually encode published parameter constraints from four major experiments:

| Experiment | Reference | Parameters encoded |
|---|---|---|
| Planck 2018 TT+TE+EE+lowE+lensing | Planck Collaboration 2020 | H₀, Ω_m, σ₈, S₈, n_s, Ω_b |
| DESI DR1 BAO | DESI Collaboration 2024 | H₀, Ω_m |
| KiDS-1000 | Asgari et al. 2021 | S₈, Ω_m, σ₈ |
| DES Year 3 | Abbott et al. 2022 | S₈, Ω_m, σ₈ |

Each constraint is a `cosmo:ParameterConstraint` individual carrying `centralValue`, `uncertaintyPlus`, `uncertaintyMinus`, and `confidenceLevel`, linked to its parameter via `quantifies`, to its inference run via `prov:wasGeneratedBy`, and to other constraints via `inTensionWith` where applicable. The S₈ tension between Planck and the weak-lensing experiments (KiDS and DES) is encoded explicitly with a `TensionMetric` carrying `tensionSigma` values from the published tension analyses.

### 6.2 SPARQL query examples

We demonstrate four queries of increasing sophistication. All are executable against the prototype KG.

**Query 1: Which experiments constrain S₈?**

```sparql
PREFIX cosmo: <cosmo-onto.ttl#>
PREFIX prov:  <http://www.w3.org/ns/prov#>

SELECT ?experiment ?value ?uplus ?uminus
WHERE {
  ?c  cosmo:quantifies       cosmo:S8 ;
      cosmo:centralValue     ?value ;
      cosmo:uncertaintyPlus  ?uplus ;
      cosmo:uncertaintyMinus ?uminus ;
      prov:wasGeneratedBy    ?run .
  ?run prov:wasAssociatedWith ?experiment .
}
ORDER BY ?value
```

**Query 2: Which parameter pairs are degenerate in any model?**

```sparql
SELECT DISTINCT ?p1 ?p2
WHERE {
  ?p1 cosmo:degenerateWith ?p2 .
  FILTER(STR(?p1) < STR(?p2))   # suppress symmetric duplicates
}
```

**Query 3: Which constraints are in tension at >2σ?**

```sparql
SELECT ?c1 ?c2 ?param ?tension
WHERE {
  ?c1 cosmo:inTensionWith       ?c2 ;
      cosmo:tensionQuantifiedBy ?tm ;
      cosmo:quantifies          ?param .
  ?tm cosmo:tensionSigma        ?tension .
  FILTER(?tension > 2.0)
}
ORDER BY DESC(?tension)
```

**Query 4: Full provenance chain for a posterior sample file**

```sparql
SELECT ?chain ?run ?model ?theoryCode ?sampler ?data
WHERE {
  ?chain  a cosmo:PosteriorSample ;
          prov:wasGeneratedBy  ?run .
  ?run    cosmo:assumesModel   ?model ;
          cosmo:usesTheoryCode ?theoryCode ;
          cosmo:usesSampler    ?sampler ;
          prov:used            ?data .
  ?data   a cosmo:SurveyDataProduct .
}
```

Query 3 is the core demonstration: the S₈ tension between the Planck and KiDS-1000 constraints is surfaced automatically from the graph structure, with no natural-language parsing required. Query 4 illustrates the PROV-O compatibility: the same query works using generic `prov:used` and `prov:wasGeneratedBy` without any cosmology-specific predicates.

---

## 7. Discussion

### 7.1 Limitations of the current ontology

CosmoOnto v0.2 is deliberately minimal. Several aspects of real inference analyses are not yet represented:

- **Systematics modelling.** Nuisance parameters for instrumental systematics (shear calibration bias, photometric redshift uncertainty) could be a subclass of `CosmologicalParameter`, but their distinct epistemological status warrants a dedicated class hierarchy.
- **Non-Gaussian likelihoods.** The current `Likelihood` class has no subclass structure. A richer hierarchy — Gaussian, Wishart, simulation-based, emulator-based — would enable targeted queries.
- **Marginalisation decisions.** The choice of which parameters to marginalise over and which to fix is a major source of inter-experiment inconsistency, but is not currently encoded.
- **Uncertainty type.** The data properties `uncertaintyPlus`/`uncertaintyMinus` do not distinguish statistical from total (statistical + systematic) uncertainty. This is a significant omission for tension analysis.
- **Scale and redshift dependence.** Many parameters are defined at a specific scale or redshift; the ontology currently has no mechanism to encode this.

### 7.2 Towards automated KG population from the literature

The long-term vision is a living knowledge graph of cosmological parameter constraints, updated as papers appear on arXiv. The pipeline we envisage has three stages:

1. **Structured extraction.** A large language model, guided by a CosmoOnto schema prompt, extracts parameter constraint triples from PDF papers and tables. Recent results suggest this is feasible at >90% precision for well-structured constraints.
2. **Entity resolution.** Extracted experiment names, parameter names, and code names are mapped to canonical KG entities — the classic entity-linking problem, which benefits from the controlled vocabulary provided by the ontology.
3. **Curation and versioning.** An expert curation layer analogous to UniProt's Swiss-Prot tier validates high-impact constraints. Less-curated entries form a TrEMBL-like tier.

This pipeline is the natural scope of a PhD project or postdoctoral fellowship and is being pursued as a follow-up to this paper.

### 7.3 The tension problem as a semantic interoperability challenge

We argue that the cosmological tension problem has a semantic dimension that has been underappreciated. When the Planck Collaboration reports H₀ = 67.4 ± 0.5 km/s/Mpc and the SH0ES team reports H₀ = 73.04 ± 1.04 km/s/Mpc, the ~5σ tension implicitly assumes that both measurements refer to the same H₀, under the same model, with the same definition. In practice, the Planck value assumes flat ΛCDM and is derived from the angular sound horizon; the SH0ES value assumes a distance ladder calibrated by Cepheid variables and is model-independent of the early Universe.

A formal ontology makes these differences explicit as graph structure: two constraints linked by `inTensionWith` can be queried to reveal that they arise from different `InferenceProcess` instances with different `CosmologicalModel` and `PriorSpecification` nodes. This does not resolve the tension, but it frames it precisely — a prerequisite for any systematic investigation of whether it is driven by model assumptions, prior choices, or genuine new physics.

### 7.4 Tooling roadmap: towards a living community knowledge graph

The prototype KG and demo RO-Crate establish the data model, but realising the vision of a community-maintained, living knowledge graph requires four tooling layers. We describe each briefly; full specifications are in the companion `docs/ROADMAP.md`.

**A — Low-effort constraint ingestion.** A contributor should be able to add a new experiment's published constraints by editing a single CSV table and running one script. The `ingest/build_kg.py` tool reads a flat table (`experiment_id`, `parameter_id`, `central`, `unc_plus`, `unc_minus`, `confidence_level`, `model_id`) and writes a per-experiment Turtle fragment following exactly the same triple patterns as the existing prototype. No Turtle or JSON-LD knowledge is required. This path extends naturally to dark-energy parameters (w₀, w_a) and to additional experiments (Rubin Observatory, Simons Observatory, CMB-S4). A future adapter interface is documented for ingesting actual sampler chain outputs from MontePython or Cobaya, using the same table as the intermediary format.

**B — Query-driven relationship visualisation.** A dedicated visualisation tool (`viz/graph_view.py`) runs a SPARQL subgraph query filtered by parameter, experiment, or tension threshold, and emits a focused interactive HTML graph (vis-network) for browser viewing or talk slides — and optionally a vector DOT/SVG for paper figures. The graph is not a dump of the full KG; it is a scientific question translated into a subgraph. Examples: "all experiments and constraints on w₀–w_a", "all constraints on S₈ with tensions above 2σ", "full provenance chain of the KiDS-1000 posterior".

**C — Natural-language query interface.** Most cosmologists do not know SPARQL. A lightweight template-based tool (`nlq/ask.py`) maps natural-language questions ("which experiments constrain w₀?", "tensions over 2 sigma") to parameterised SPARQL templates, executes them against the merged KG, and returns a Markdown result table. The tool is deterministic and offline. A documented interface allows an LLM-backed translator to be substituted as a backend later, turning `constraints.yaml` into a natural-language schema prompt and the user's question into executable SPARQL.

**D — Modular architecture and validation.** As the KG grows, the monolithic `prototype-kg.ttl` is replaced by a modular structure: a shared `kg/core.ttl` (model and parameter definitions), a hand-maintained `kg/tensions.ttl`, and one `kg/experiments/<id>.ttl` fragment per experiment. A validation harness (`kg/check.py`) enforces consistency automatically: JSON and Turtle parse checks, `hasPart`↔`@graph`↔on-disk consistency, term-declaration checks against the ontology, optional SHACL validation against `ontology/cosmo-shapes.ttl`, and query row-count assertions. This means a contributor adding a file that breaks the schema gets an immediate, actionable error rather than a silent inconsistency.

Together, these four layers operationalise the Gene Ontology analogy drawn in Section 3.3: a curated core maintained by domain experts, a scripted ingestion pathway that keeps the contribution barrier low, a query interface that is accessible to non-semantic-web users, and a validation harness that keeps the graph consistent as it grows.

---

## 8. Conclusion

We have presented CosmoOnto, a first-draft OWL 2 ontology for cosmological inference, and demonstrated its use through an RO-Crate research object and a prototype knowledge graph of published parameter constraints. The ontology covers the full inference chain from survey data products to posterior summaries, is aligned with PROV-O for provenance interoperability, and supports SPARQL-based tension detection.

The work is at an early stage. The ontology requires community feedback and extension; the knowledge graph requires a population pipeline at scale; and the semantic tension analysis framework requires validation against the published tension literature. We regard this paper as an invitation to the cosmology community to engage with these tools and to contribute to what we hope will become shared infrastructure for the next generation of cosmological surveys.

All ontology files, the RO-Crate, and the prototype KG are available at [URL] under a CC-BY 4.0 licence.

---

## 9. References

*(AAS-style; to be completed)*

- Abbott, T.M.C. et al. (DES Collaboration) 2022, PhRvD, 105, 023520
- Asgari, M. et al. (KiDS Collaboration) 2021, A&A, 645, A104
- Ashburner, M. et al. 2000, Nature Genetics, 25, 25–29
- DESI Collaboration 2024, arXiv:2404.03002
- Groth, P., Gibson, A., & Velterop, J. 2010, Information Services & Use, 30, 51–56
- Gruber, T. 1993, Knowledge Acquisition, 5, 199–220
- Handley, W. & Lemos, P. 2019, PhRvD, 100, 043504
- Lebo, T. et al. 2013, PROV-O: The PROV Ontology, W3C Recommendation
- Lemos, P. et al. 2020, MNRAS, 505, 6179
- Planck Collaboration 2020, A&A, 641, A6
- Riess, A.G. et al. 2022, ApJL, 934, L7
- Servillat, M. et al. 2021, IVOA Note, ProvDM v1.0
- Smith, B. et al. 2007, Nature Biotechnology, 25, 1251–1255
- Soiland-Reyes, S. et al. 2022, Data Science, 5, 97–138
- Wilkinson, M.D. et al. 2016, Scientific Data, 3, 160018
