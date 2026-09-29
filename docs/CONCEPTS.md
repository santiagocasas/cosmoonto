# CosmoOnto — What It Is For

This document answers "why does this exist?" twice: once for cosmologists, once
for FAIR-data and ontology practitioners. The two accounts describe the same
four claims in different vocabularies, and they are meant to be read
back-to-back rather than one instead of the other.

It then sets out, in §4, what automated reasoning does and does not buy you
here — including a limit that turned out to be more interesting than the feature
originally planned.

This document is written to be **portable into the paper**: §2 and §3 target
§4.1 of the draft, §4 targets §5 and §7.1, and §5 is the non-goals paragraph.
Terminology is defined in [`GLOSSARY.md`](GLOSSARY.md); repository structure in
[`ARCHITECTURE.md`](ARCHITECTURE.md); current defects in
[`RUNBOOK.md`](RUNBOOK.md) §4.

---

## 1. The problem, in one page

A cosmological parameter constraint is never just a number. "S₈ = 0.759
+0.024/−0.021" is meaningful only in conjunction with: which survey, which data
release, which likelihood, which scale cuts, which intrinsic-alignment model,
which priors, which sampler, which Boltzmann code, and which cosmological model
was assumed. Change any one and the number changes.

Today all of that context lives in prose — in the abstract, in §4.2, in a
footnote, in a configuration file inside a tarball. It is legible to a human who
reads the paper carefully and invisible to software.

The practical consequences are familiar to anyone who has tried to compare
constraints across surveys:

- Assembling "every S₈ constraint under flat ΛCDM from analyses that did not use
  a CMB prior" is a literature-review task measured in days, and the result is
  a hand-maintained table that is stale the moment it is finished.
- Every survey publishes chains in its own format, so every meta-analysis writes
  a new parser per survey.
- Tension values quoted between papers are often not comparable, because the
  metric, the marginalisation and the parameter basis differ — and those choices
  are usually not recorded in machine-readable form anywhere.
- When a new data release supersedes an old one, nothing automatically flags the
  derived comparisons that are now out of date.

Public chains are already Findable and Accessible in the FAIR sense. What is
missing is **Interoperability**: a shared, machine-readable vocabulary for the
inference context. That gap is what CosmoOnto targets.

---

## 2. For cosmologists

Four things the ontology does. No RDF syntax in this section.

### 2.1 Typed slots instead of prose

Every piece of context that currently sits in prose becomes a named field with a
controlled value. Instead of writing "we assume flat ΛCDM and use the KiDS-1000
COSEBIs likelihood with MultiNest", you record that an inference process
`assumesModel` flat-ΛCDM, `employsLikelihood` the COSEBIs likelihood, and
`usesSampler` MultiNest.

The payoff is that the literature-review question becomes a query. "All S₈
constraints under flat ΛCDM, excluding analyses that used a Planck prior" is a
dozen lines of SPARQL that runs in milliseconds and is rerunnable when new data
arrives. `kg/queries/q1-s8-constraints.sparql` is the simplified version of
exactly this.

The deeper benefit is not speed but **completeness**: a query either matches or
it does not. A hand-built table silently omits the paper you did not think of.

### 2.2 One pipeline instead of one parser per survey

Because every constraint is expressed with the same vocabulary regardless of
which survey produced it, a comparison tool written once works on all of them.
`kg/tensions/compute_tensions.py` does not know what KiDS is. It asks the graph
for all constraints on the same parameter under the same model, and computes.
Adding a fifth survey means adding an extractor for its chain format; nothing
downstream changes.

This is the same argument as a common file format, one level up. FITS
standardised the *bytes*. This standardises the *meaning*.

### 2.3 Interoperability without extra work

CosmoOnto does not invent its own provenance model. It declares its terms to be
specialisations of PROV-O, the W3C provenance standard: an inference process
*is a* PROV activity, a survey *is a* PROV organisation, a constraint *is a*
PROV entity, and `producedBy` *is a* PROV attribution.

The consequence is that generic provenance software — audit tools, workflow
engines, repository harvesters, none of which knows anything about cosmology —
can traverse and validate these graphs. The same holds for the RO-Crate layer:
because the crate is standard RO-Crate 1.2 JSON-LD, it is readable by
`ro-crate-py`, `rocrate-validator`, Describo, NovaCrate and any RDF tool,
without this project maintaining an ecosystem of its own.

A worked benefit: a repository harvester can answer "which datasets were derived
from Planck PR3?" across an archive of crates from many projects, having never
been told what Planck is.

### 2.4 What it deliberately does not do

This matters as much as the previous three, and stating it plainly forestalls
the obvious objection.

**CosmoOnto does not compute anything.** It does not evaluate likelihoods,
validate physics, check that your priors are sensible, or decide whether two
measurements disagree. `kg/tensions/compute_tensions.py` — ordinary Python —
computes the tension. The ontology's job is to make the inputs findable and the
output attributable.

The natural follow-up is "then isn't this just a database schema?" Three
differences:

1. **Global identifiers.** Terms are IRIs, so two independently-built datasets
   that both use `https://w3id.org/cosmo-onto#ParameterConstraint` are talking
   about the same thing, with no agreement between the authors needed. Database
   column names are local to one database.
2. **Merging without migration.** Graphs combine by union. No schema
   reconciliation, no `ALTER TABLE`, no fixed columns. Adding a property to one
   dataset does not break another.
3. **Inference.** Some relationships are computed from the axioms rather than
   stored. A query for `CosmologicalParameter` returns S₈ even though S₈ is
   typed as a `DerivedCosmologicalParameter`, because the subclass relation is
   declared once and applied everywhere. §4 shows this measured, and is honest
   about how far it extends.

---

## 3. For FAIR-data and ontology practitioners

The same four claims, restated in the vocabulary of the field. Self-contained,
so it can be read as a boxed aside.

**Interoperability through shared semantics (§2.1).** The ontology provides an
OWL 2 vocabulary — 24 classes, 20 object properties, 7 datatype properties — for
the provenance of Bayesian parameter inference in cosmology. Terms carry
`rdfs:label` and `rdfs:comment` throughout, the ontology declares
`owl:versionIRI`, `dcterms:creator` (ORCID), `dcterms:license` (CC-BY-4.0) and
`vann:preferredNamespacePrefix`, and is documented with pyLODE at
`docs/pylode/cosmo-onto.html`. It is intended to resolve under a w3id.org PURL
with content negotiation, though that registration is still outstanding.

**Reuse over reinvention (§2.2, §2.3).** Upper-level alignment is to PROV-O
rather than to a domain-specific model, following OBO Foundry's orthogonality
principle. `cosmo:InferenceProcess rdfs:subClassOf prov:Activity`;
`cosmo:producedBy rdfs:subPropertyOf prov:wasAttributedTo`. Packaging is
RO-Crate 1.2, so the research object is consumable by existing tooling. No new
serialisation, no new packaging convention, no bespoke API.

**Reification where relations carry attributes.** Two relations needed their own
properties and are therefore modelled as classes rather than as triples:
`cosmo:ParameterCorrelation` (two `correlates` links plus a coefficient) and
`cosmo:TensionMetric` (a sigma value, a method, and full provenance). The
alternative — RDF-star or named graphs — was rejected for portability, since
reified classes work in any RDF 1.1 tool.

**Competency questions drive the design.** The vocabulary was derived from six
questions the graph must answer, each realised as a SPARQL query in
`kg/queries/`, with committed results in `kg/results/`. A term that no
competency question needs is not in the ontology.

**Scope declared honestly.** Not included: SHACL shapes, alignment to BFO or
DOLCE, a likelihood-subclass taxonomy, and — see §4 — any claim that tension
detection is achievable by description logic alone.

---

## 4. What reasoning actually buys you

This section is the one to get right, because it is where an ontology paper is
most likely to overclaim, and because the original plan for this project did
overclaim. What follows is what the code actually does, measured.

### 4.1 Two inferences that are sound

**Subclass entailment.** `cosmo:DerivedCosmologicalParameter rdfs:subClassOf
cosmo:CosmologicalParameter` is declared once. A query for all cosmological
parameters returns S₈ without S₈ being listed twice and without the query
mentioning derived parameters at all. Adding a new derived parameter later
requires no query changes. Modest, but it is real, and it is the kind of
maintainability that hand-built tables lack.

**Symmetry.** `cosmo:degenerateWith` is declared `owl:SymmetricProperty`, so
asserting that Ωₘ is degenerate with σ₈ entails the reverse edge. Sound, because
parameter degeneracy genuinely is a symmetric relation. Note that
`kg/prototype-kg.ttl` currently asserts *both* directions by hand (lines 17 and
27), which leaves the axiom doing no work — see §4.4.

**Transitive derivation.** `cosmo:derivedFrom` is declared
`owl:TransitiveProperty`. S₈ derives from σ₈ and Ωₘ; anything derived from S₈
is therefore derived, transitively, from those. Sound, and genuinely useful for
impact analysis — "which of my results depend, at any depth, on this superseded
data release?" is a single query rather than a manual trace.

Measured on `ontology/cosmo-onto.ttl` ∪ `kg/prototype-kg.ttl`:

```
asserted triples:                454
after OWL-RL deductive closure: 1217
inferred:                        763
```

### 4.2 One inference that is not

The original design, recorded in `PLAN.md` WP1, was to make tension **derived
rather than asserted**: a property chain would conclude that two constraints
compared by the same tension metric are in tension, so `inTensionWith` would
never be hand-written. Demonstrating this was to be the paper's main
ontology-specific result.

It does not work, for two independent reasons — one repairable, one not.

**The repairable reason: chain direction.** The axiom at
`ontology/cosmo-onto.ttl:322` composes `comparesConstraint` with itself, both
steps pointing metric → constraint. Reaching constraint A from constraint B via
their shared metric requires traversing one edge *backwards*, which needs an
inverse property. As written the chain concludes `TensionMetric inTensionWith
Constraint`, a category error. Fixable with `owl:inverseOf`.

**The unrepairable reason: OWL 2 has no arithmetic.** Tension is a *threshold*
predicate. "In tension" means "the disagreement exceeds some number of standard
deviations", and that number comes from a computation over the constraints'
values and covariances. No description logic can express "…and only if
`tensionSigma` > 2". A property chain fires on *every* compared pair, so a 0.1σ
agreement is labelled a tension exactly as readily as a 3σ disagreement.

This is not hypothetical. With the axioms as they stand, the repository contains
measured consequences that are wrong about the universe:

```
des-y3-s8  cosmo:inTensionWith  kids-s8              ← false: these surveys agree
kids-s8    cosmo:inTensionWith  kids-s8              ← meaningless
planck-s8  rdf:type             cosmo:TensionMetric  ← a constraint is not a metric
sigma8     cosmo:degenerateWith sigma8               ← meaningless
```

The first is the instructive one. `inTensionWith` was additionally declared
`owl:TransitiveProperty`, so Planck-vs-KiDS and Planck-vs-DES combine to give
KiDS-vs-DES. But KiDS-1000 (S₈ = 0.759 +0.024/−0.021) and DES Y3
(S₈ = 0.776 ± 0.017) are the *concordant* pair in the S₈ tension — both low, in
good agreement with each other. The logic is impeccable; the axiom is false
about the world. Tension is a statement about the overlap of two specific
probability distributions, and no chaining rule exists over such statements.

Reproduction commands and proposed fixes are in [`RUNBOOK.md`](RUNBOOK.md)
issues #2 through #5.

### 4.3 What to claim instead

Stated positively, and this is the sharper contribution:

> **Tension is computed, not derived. The ontology's role is to make the
> computation attributable rather than to perform it.**

`compute_tensions.py` applies the metric and the threshold, and emits a
`TensionMetric` carrying `tensionSigma`, a `usesTensionMethod` link to a named
method (`gaussian-1d-difference` or `gaussian-nd-parameter-difference`),
`comparesConstraint` links to both inputs, and `prov:wasGeneratedBy` a
`TensionEstimation` activity recording the script, its version and the
timestamp.

That is a stronger claim than the original, because it is checkable. Given a
tension value in this graph you can recover: which two constraints, which
survey and data release each came from, which DOI, which likelihood, which
sampler, which theory code, which metric, which code version, and when. That is
what current practice cannot provide — quoted tension values in the literature
routinely do not state the metric, let alone the software version.

The general form of the finding, which is what makes it worth a paper section:

> **Description logic is well suited to the *structure* of scientific claims and
> unsuited to their *quantitative content*. The productive division is to let
> OWL carry provenance, typing and identity, and to let code carry arithmetic —
> with the ontology recording, in machine-readable form, exactly which code
> produced which number from which inputs.**

We know of no ontology paper in this domain that states this boundary
explicitly, and it generalises well beyond cosmology: the same argument applies
to any threshold-based scientific claim, from a significance cut in particle
physics to a differential-expression cutoff in genomics.

### 4.4 The honest before/after table

`PLAN.md` asks for a row-count table showing one query's results with and
without reasoning. Here is the real one, from `kg/demo_reasoning.py`:

| Query | Pre | Post | Change |
|---|---|---|---|
| `q2-degenerate-parameters` | 1 | 1 | — |
| `q7-in-tension-transitive` | 2 | 3 | +1 |
| `q3-tensions-over-2sigma` | 2 | 2 | — |

Three points of candour about this table.

q2 does **not** change, for two reasons that compound. First, both directions of
the degeneracy are *already asserted* in the source data —
`kg/prototype-kg.ttl:17` and `:27` — so symmetry has nothing left to infer for
that pair. Second, the query filters with `FILTER(STR(?a) < STR(?b))`, which
excludes the reflexive `sigma8 ↔ sigma8` edges that closure does add. Symmetry
is a sound axiom and would be demonstrable on data that asserted only one
direction; this KG does not, so q2 is the wrong query to demonstrate it with.
`PLAN.md` and the demo script's printed commentary both claim q2 gains rows.
Both are wrong.

q3 does not change either, because it matches on `prov:wasDerivedFrom`, which
no axiom touches.

q7's single added row is the false `des-y3-s8 ↔ kids-s8` edge from §4.2.

So the honest summary of the current demonstration is: **the one row that
reasoning adds is wrong, and the rows that are right do not change.** Once the
three unsound axioms are removed, the paper needs a different demonstration.
The candidate is `q6-derived-transitive.sparql`, which already exists but is
wired into no runner — transitive `derivedFrom` over the S₈ → {σ₈, Ωₘ}
derivation chain is sound, physically meaningful, and demonstrates exactly the
"impact analysis" use case that motivates the design. That should become the
figure.

---

## 5. Non-goals

Stated explicitly, because unbounded scope is the standard failure mode of
ontology projects.

CosmoOnto does **not**:

- compute likelihoods, posteriors, or tensions — code does that;
- validate physics, or check that priors or scale cuts are defensible;
- replace FITS, HDF5, or any chain format — it describes them;
- replace the Unified Astronomy Thesaurus or IVOA vocabularies — it is
  complementary, covering inference provenance where those cover object
  classification and observational metadata;
- claim completeness over cosmological inference. Version 0.3 covers what six
  competency questions demanded;
- provide a hosted SPARQL endpoint or triple store;
- validate instance data — that needs SHACL, which is future work;
- align to BFO or DOLCE. PROV-O alignment was judged to deliver most of the
  interoperability benefit at a small fraction of the cost.

---

## 6. Status, honestly

For the paper's limitations section, and for anyone deciding how much to trust
this repository today. Detail and reproduction commands in
[`RUNBOOK.md`](RUNBOOK.md) §4; a full artefact-by-artefact table in
[`ARCHITECTURE.md`](ARCHITECTURE.md) §5.

**Real.** The ontology (24 classes, 20 object properties, 7 datatype
properties, PROV-O aligned, fully annotated, versioned). The hand-built
knowledge graph, with 14 constraints carrying genuine published values from
Planck 2018, KiDS-1000, DES Y3 and DESI DR1. Seven SPARQL queries with committed
results. The RO-Crate packaging. A working OWL-RL reasoning demonstration,
454 → 1217 triples.

**Not yet real.** The chain-to-graph pipeline is a scaffold: no chains are
downloaded, and the constraint extractor returns hardcoded values regardless of
which survey is requested. No 2D parameter-difference metric is implemented. The
payload files in `data/`, `config/` and `results/` are placeholders — the
"FITS" files are three-line text stubs. There are no tests and no CI. Four
ontology axioms are unsound. Two property names duplicate each other, so the
pipeline's output is invisible to the repository's own queries.

**The honest one-sentence version.** The vocabulary is publishable; the
demonstration that tension detection can be automated is not yet supported by
the code, and one currently-derived conclusion is false.

That sentence should be true and shrinking. The value of writing it down is that
it cannot quietly stop being true.
