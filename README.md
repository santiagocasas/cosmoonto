# Cosmology Ontology + RO-Crate Project  
## Drafting Brief for LLM Collaboration

## 1. Motivation

Modern cosmology relies on increasingly complex inference pipelines combining:

- multiple surveys (e.g. weak lensing, galaxy clustering, 21cm, CMB)
- theoretical models (ΛCDM, extensions, EFT, emulators)
- statistical frameworks (likelihoods, priors, MCMC)
- heterogeneous data products

However, these pipelines are:

- difficult to reproduce
- hard to compare across experiments
- poorly structured for machine reasoning
- lacking formal provenance

### Goal

Develop a framework where:

Cosmological inference is represented as a machine-readable, semantically structured research object, enabling reproducibility, interoperability, and reasoning.

---

## 2. Core Idea

We combine:

### (A) Research Object packaging  
Using RO-Crate to bundle:

- datasets (or links)
- configurations
- inference outputs (chains, summaries)
- metadata and provenance

### (B) Cosmology ontology  
A lightweight ontology describing:

- models
- parameters
- observables
- datasets
- inference processes

### (C) Knowledge graph layer (optional extension)

Multiple crates can be ingested into a graph to enable:

- cross-analysis queries
- meta-analysis
- structured comparison across surveys

---

## 3. Minimal Ontology Design

### Core classes

- CosmologicalModel  
- CosmologicalParameter  
- Observable  
- Survey  
- Dataset / DataProduct  
- InferenceProcess  
- PosteriorSummary  

### Key relations

- measures (DataProduct → Observable)  
- constrains (DataProduct / Result → Parameter)  
- assumesModel (InferenceProcess → CosmologicalModel)  
- usesTheoryCode (InferenceProcess → Software)  
- hasParameter (Model → Parameter)  
- degenerateWith (Parameter ↔ Parameter)  

---

## 4. Key Insight

The ontology does not only represent objects, but:

Epistemic structure of cosmology (how we infer knowledge from data)

---

## 5. Reasoning Capabilities

### 5.1 Logical reasoning (OWL)

- class consistency  
- inference of implicit relationships  
- domain/range validation  

### 5.2 Constraint validation (SHACL)

Examples:

- every posterior must have:
  - generating inference process  
  - input dataset  
  - assumed model  

- every parameter must:
  - belong to a model  
  - appear in results  

---

### 5.3 Semantic / graph reasoning

Using the knowledge graph, one can query:

- Which runs constrain S8?  
- Which analyses use weak lensing vs 21cm?  
- Which parameters are indirectly constrained?  
- Which results depend on specific theory codes?  

---

## 6. Detectable Inconsistencies

### 6.1 Provenance inconsistencies

Example:
- parameter is claimed as constrained  
- but no dataset is sensitive to it  

---

### 6.2 Modeling inconsistencies

Example:
- same datasets + same model  
- different results  

---

### 6.3 Cross-experiment tensions

Example:
- S8 from weak lensing vs CMB  
- H0 from distance ladder vs CMB  

---

## 7. Degeneracy as a First-Class Concept

- σ8 ↔ Ωm degeneracy  
- neutrino mass ↔ dark energy  

Extensions:

- context-dependent degeneracy  
- scale-dependent degeneracy  
- model-dependent degeneracy  

---

## 8. Role of RO-Crate

RO-Crate acts as a container for cosmological inference.

It includes:

- input data (or links)
- theory configuration
- priors
- posterior samples
- derived results
- provenance

---

## 9. Architecture Overview

Cosmology pipeline → RO-Crate → Ontology → Knowledge Graph → Reasoning / Queries / AI

---

## 10. Limitations

The ontology will NOT:

- replace statistical inference  
- automatically discover new physics  

It WILL:

- make assumptions explicit  
- enable structured comparison  
- improve reproducibility  

---

## 11. Potential Contributions

- FAIR Packaging of Cosmological Inference  
- Knowledge Graphs for Cosmology  
- Formal Ontologies for Cosmological Models  

---

## 12. Next Steps

- Define minimal ontology  
- Implement 2–3 RO-Crates  
- Add SHACL validation  
- Build small knowledge graph  
- Demonstrate queries  

---

## 13. Instructions for LLM (Claude)

Please help to:

1. Refine into a structured paper outline  
2. Suggest narrative and positioning  
3. Identify related work  
4. Propose figures  
5. Draft introduction and abstract  

Keep tone:

- scientifically precise  
- focused on real cosmology use cases  
