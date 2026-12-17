# CosmoOnto — Glossary

A two-way glossary. **Part A** defines semantic-web and FAIR vocabulary for
cosmologists. **Part B** defines cosmology vocabulary for data stewards and
ontology engineers. Each entry gives a one-line definition and then a pointer to
where the thing actually appears in this repository, so the definition can be
checked against something concrete.

Three entries in Part A are marked **⚠ read this one** — they are the concepts
behind live defects in the repository, and misunderstanding them is what caused
those defects.

Related: [`ARCHITECTURE.md`](ARCHITECTURE.md) (structure),
[`RUNBOOK.md`](RUNBOOK.md) (commands), [`CONCEPTS.md`](CONCEPTS.md) (rationale).

---

# Part A — Semantic web and FAIR, for cosmologists

## A.1 Identifiers and syntax

**IRI** (Internationalised Resource Identifier)
A globally unique name for a thing, written like a URL. It need not resolve to
anything, though good practice is that it should. IRIs are what let two
independently-built datasets refer to the *same* concept without coordination.
*In this repo:* `https://w3id.org/cosmo-onto#ParameterConstraint` names the
class of parameter constraints; `https://example.org/cosmo-onto/kg/planck-s8`
names one specific constraint.

**URI / URL**
Older, narrower terms. A URL is an IRI that locates something retrievable. In
practice the semantic-web literature says IRI and means "identifier that looks
like a web address".

**Namespace**
A shared IRI prefix that groups related identifiers. Acts like a Python module.
*In this repo:* three namespaces, kept strictly separate — see
[`ARCHITECTURE.md`](ARCHITECTURE.md) §2. The vocabulary lives at
`https://w3id.org/cosmo-onto#`, instances at
`https://example.org/cosmo-onto/kg/`.

**Prefix**
A short local alias for a namespace, so you write `cosmo:Survey` instead of the
full IRI. Purely a writing convenience — it is expanded before any processing.
*In this repo:* declared at the top of every `.ttl` and `.sparql` file. The
declaration `@prefix cosmo: <https://w3id.org/cosmo-onto#> .` appears in
`ontology/cosmo-onto.ttl` and `kg/prototype-kg.ttl`.

> A prefix is **not** a reference to a file. Two files can use the prefix
> `cosmo:` for different namespaces and their data will not join. This is
> precisely known issue #1 in [`RUNBOOK.md`](RUNBOOK.md): `kg/run_queries.py:21`
> rewrites `cosmo:` to a `file://` IRI, so the queries look for terms that the
> data does not contain.

**Triple**
The atomic unit of RDF: *subject — predicate — object*. Read it as a sentence.
`ex:planck-s8 cosmo:centralValue 0.832` is "the Planck S₈ constraint has central
value 0.832".
*In this repo:* `ontology/cosmo-onto.ttl` plus `kg/prototype-kg.ttl` together
contain 454 triples before reasoning.

**RDF** (Resource Description Framework)
The data model: a set of triples, equivalently a directed labelled graph. No
tables, no fixed schema, no required order. Any two RDF datasets can be merged
by taking the union of their triples — which is the whole point.

**Turtle** (`.ttl`)
The human-readable serialisation of RDF. `;` repeats the subject, `,` repeats
subject and predicate, `a` abbreviates `rdf:type`.
*In this repo:* `ontology/cosmo-onto.ttl`, `kg/prototype-kg.ttl`,
`provenance.ttl`, `assets/aiprov-schema.ttl`.

**JSON-LD**
RDF serialised as JSON, so ordinary JSON tools can read it. A special `@context`
key maps the JSON keys onto IRIs.
*In this repo:* `ro-crate-metadata.json` is JSON-LD. `q5-crate-provenance.sparql`
queries it directly as a graph — the same SPARQL that works on Turtle.

**`@context`**
The JSON-LD mapping from short keys to full IRIs. Without it, JSON-LD is just
JSON; with it, `"centralValue": 0.832` becomes a triple using
`https://w3id.org/cosmo-onto#centralValue`.
*In this repo:* embedded **inline** at the top of `ro-crate-metadata.json`, and
documented separately in `ontology/cosmo-context.jsonld`. The inline copy is the
active one; see [`ARCHITECTURE.md`](ARCHITECTURE.md) §6 for why, and note
`AGENTS.md` requires the two be kept in sync.

## A.2 Ontology constructs

**Ontology**
A formal, explicit specification of a shared conceptualisation (Gruber 1993).
Concretely: a set of classes, properties and axioms that fixes what the terms in
a domain mean, precisely enough for software to act on.
*In this repo:* `ontology/cosmo-onto.ttl` — 24 classes, 20 object properties,
7 datatype properties.

**OWL 2** (Web Ontology Language)
The W3C standard for writing ontologies. Its semantics come from description
logic, which is what makes automated inference possible — and also what bounds
it: OWL can express "these two things are the same kind of thing", but it cannot
do arithmetic.
*In this repo:* the ontology declares `owl:Class`, `owl:ObjectProperty`,
`owl:SymmetricProperty`, `owl:TransitiveProperty`, `owl:propertyChainAxiom`.

**Class**
A set of things of the same kind. The analogue of a type.
*In this repo:* `cosmo:ParameterConstraint`, `cosmo:Survey`,
`cosmo:InferenceProcess`, `cosmo:TensionMetric`.

**Individual / instance**
A specific member of a class.
*In this repo:* `ex:kids-1000` is an individual of class `cosmo:Survey`;
`ex:planck-s8` is an individual of `cosmo:ParameterConstraint`. All live in
`kg/prototype-kg.ttl`.

**Object property**
A relation between two individuals.
*In this repo:* `cosmo:producedBy` relates a constraint to a survey;
`cosmo:assumesModel` relates an inference process to a cosmological model.

**Datatype property**
A relation from an individual to a literal value — number, string, date.
*In this repo:* `cosmo:centralValue`, `cosmo:uncertaintyPlus`,
`cosmo:uncertaintyMinus`, `cosmo:confidenceLevel`, `cosmo:tensionSigma`, all
with range `xsd:decimal`.

**Axiom**
A statement constraining what the terms mean, from which a reasoner can draw
conclusions. This is what separates an ontology from a mere list of field names.
*In this repo:* the block at `ontology/cosmo-onto.ttl:309-330`.

**`rdfs:subClassOf`**
"Every member of this class is also a member of that one." Inherited
automatically.
*In this repo:* `cosmo:DerivedCosmologicalParameter rdfs:subClassOf
cosmo:CosmologicalParameter`, so a query for all cosmological parameters returns
S₈ without S₈ being listed twice. Also `cosmo:BoltzmannCode rdfs:subClassOf
cosmo:TheoryCode` and `cosmo:FisherMatrix rdfs:subClassOf
cosmo:PosteriorSummary`.

**`rdfs:subPropertyOf`**
Same idea for properties: every use of the sub-property is also a use of the
super-property.
*In this repo:* `cosmo:producedBy rdfs:subPropertyOf prov:wasAttributedTo`. This
single line is how CosmoOnto gets PROV-O interoperability for free — a generic
provenance tool that knows nothing about cosmology can still traverse the graph.

**⚠ read this one — `rdfs:domain` / `rdfs:range`**
The declared subject type and object type of a property. **These are inference
rules, not validation rules.** `P rdfs:domain C` does not mean "it is an error
to use P on a non-C". It means "anything used as the subject of P *is hereby a*
C". A reasoner will silently add the type rather than complain.
*In this repo:* `cosmo:comparesConstraint` has `rdfs:domain cosmo:TensionMetric`
at `ontology/cosmo-onto.ttl:247`.
Combined with `ontology/cosmo-onto.ttl:320`, which makes `inTensionWith` a
sub-property of it, asserting that two constraints are in tension causes the
reasoner to retype **the constraints themselves** as tension metrics. Verified
on the real graph:
```
planck-s8  rdf:type  cosmo:TensionMetric      ← inferred, and wrong
```
If you want the validation behaviour that `rdfs:domain` looks like it provides,
you need **SHACL** (below).
Also note the bug at `ontology/cosmo-onto.ttl:235`, where
`cosmo:tensionQuantifiedBy` is given `rdfs:domain cosmo:inTensionWith` — a
*property* where a *class* belongs.

**Symmetric property**
`owl:SymmetricProperty`: if `A P B` then `B P A`, inferred automatically.
*In this repo:* `cosmo:degenerateWith` (`ontology/cosmo-onto.ttl:172`) and
`cosmo:inTensionWith` (`:230`). Sound for both — if Ωₘ is degenerate with σ₈
then σ₈ is degenerate with Ωₘ.

**Transitive property**
`owl:TransitiveProperty`: if `A P B` and `B P C` then `A P C`.
*In this repo:* sound for `cosmo:derivedFrom` (`:313`) — S₈ derives from σ₈
derives from the primordial amplitude, so S₈ derives from the amplitude.
**Unsound for `cosmo:inTensionWith` (`:319`)**, which is nonetheless declared
transitive. Tension is a statement about two specific probability
distributions; there is no chaining rule. The graph consequently contains
`des-y3-s8 inTensionWith kids-s8`, which is false — those two surveys agree.
See [`ARCHITECTURE.md`](ARCHITECTURE.md) §5.1.

**⚠ read this one — property chain axiom**
`owl:propertyChainAxiom` composes properties: "follow P then Q, and conclude R".
The OWL analogue of a join.
*In this repo:* `ontology/cosmo-onto.ttl:322` declares
```turtle
cosmo:inTensionWith owl:propertyChainAxiom ( cosmo:comparesConstraint cosmo:comparesConstraint ) .
```
The intent was "if one tension metric compares constraint A and also compares
constraint B, then A and B are in tension". But that requires going *backwards*
along `comparesConstraint` (metric → A becomes A → metric) and then *forwards*
(metric → B) — an **inverse** property, which the axiom does not use. Two
forward steps instead conclude `TensionMetric inTensionWith Constraint`.
Two lessons worth carrying into the paper:
1. Chain direction matters; you almost always need `owl:inverseOf` for a
   "two things linked through a common hub" pattern.
2. Even a correct chain **cannot express the σ > 2 threshold**, because OWL has
   no arithmetic. Any chain fires on every compared pair, so a 0.1σ agreement
   would be labelled a tension. This is a hard limit, not an oversight — see
   [`CONCEPTS.md`](CONCEPTS.md) §4.

**Reasoner**
Software that applies a logic's rules to derive implicit triples from explicit
ones.
*In this repo:* `owlrl`, invoked in `kg/demo_reasoning.py` as
`DeductiveClosure(OWLRL_Semantics).expand(graph)`.

**Entailment**
A triple is entailed if it must be true given the asserted triples and the
axioms. Entailment is about logical necessity, not about physical truth: a
reasoner will faithfully entail nonsense from unsound axioms, which is exactly
what happens here.

**Deductive closure / materialisation**
Computing every entailed triple and adding it to the graph, so that plain SPARQL
finds inferred facts without needing a reasoner at query time. The alternative
is query-time reasoning.
*In this repo:* `kg/demo_reasoning.py` materialises; measured growth
**454 → 1217 triples**, i.e. 763 inferred.

**OWL-RL**
An OWL 2 profile restricted so that reasoning can be done by rule application in
polynomial time. Covers subclass, subproperty, domain, range, symmetry,
transitivity and property chains — everything CosmoOnto uses.
*In this repo:* `OWLRL_Semantics` in `kg/demo_reasoning.py`.

**Open-world assumption**
RDF and OWL assume the data is incomplete: what is not stated is *unknown*, not
*false*. A database says "no row, therefore no"; RDF says "no triple, therefore
no idea".
*In this repo:* the absence of a tension triple between DESI and KiDS does
**not** assert that they agree. It only means this graph does not say. Any paper
claim of the form "the graph shows no tension between X and Y" must be worded to
respect this.

**Reification**
Turning a relationship into a first-class node so it can carry its own
properties. Needed whenever a relation has attributes.
*In this repo:* `cosmo:ParameterCorrelation` — a correlation between two
parameters cannot be a plain triple because it needs a coefficient, so it
becomes a node with two `cosmo:correlates` links and one
`cosmo:correlationCoefficient`. `cosmo:TensionMetric` is reified for the same
reason: it needs `tensionSigma`, a method, and provenance.

**SHACL** (Shapes Constraint Language)
The W3C standard for *validating* RDF — "every `ParameterConstraint` must have
exactly one `centralValue`" — with real error reports. This is the closed-world
checking that `rdfs:domain` is often mistaken for.
*In this repo:* **not used.** `PLAN.md` lists it as future work. Its absence is
why the silent failure in known issue #8 (constraints emitted with no value at
all) goes undetected.

## A.3 Querying

**SPARQL**
The W3C query language for RDF. Structurally similar to SQL, but the `WHERE`
clause is a graph pattern — a set of triples with variables — matched against
the graph.
*In this repo:* `kg/queries/q1`–`q7`. Start with
`kg/queries/q1-s8-constraints.sparql`, the simplest.

**Triple store**
A database built for RDF, with a SPARQL endpoint. Examples: Virtuoso, GraphDB,
Blazegraph.
*In this repo:* **none.** Graphs are loaded into memory by rdflib per run. Fine
at 454 triples; a real deployment would need one.

**Graph pattern**
The body of a SPARQL query: triples containing variables (`?x`). The engine finds
every assignment of variables that makes all the triples present in the graph.

## A.4 Provenance, packaging, publication

**PROV-O**
The W3C provenance ontology (Lebo et al. 2013). Three core classes —
`prov:Entity` (a thing), `prov:Activity` (something that happened),
`prov:Agent` (someone or something responsible) — and relations among them,
chiefly `prov:wasGeneratedBy`, `prov:used`, `prov:wasAttributedTo`,
`prov:wasAssociatedWith`, `prov:wasDerivedFrom`.
*In this repo:* CosmoOnto aligns to it throughout — `cosmo:InferenceProcess
rdfs:subClassOf prov:Activity`, `cosmo:Survey rdfs:subClassOf
prov:Organization`, `cosmo:ParameterConstraint rdfs:subClassOf prov:Entity`.
This is the main interoperability claim of the paper.

**RO-Crate**
A convention for packaging a research dataset with its metadata as
Schema.org-flavoured JSON-LD in a mandatory file named `ro-crate-metadata.json`
(Soiland-Reyes et al. 2022).
*In this repo:* `ro-crate-metadata.json`, 43 entities, 22 `hasPart` members.

**Schema.org**
A large, widely deployed vocabulary for general web metadata (`name`,
`description`, `license`, `author`). RO-Crate's base vocabulary.
*In this repo:* the `File`, `Dataset`, `CreativeWork` and `SoftwareSourceCode`
types in the crate.

**SKOS** (Simple Knowledge Organization System)
A vocabulary for thesauri and concept schemes — broader/narrower/related, plus
preferred and alternative labels. Weaker than OWL by design: it organises terms
rather than defining logical classes.
*In this repo:* `skos:altLabel "Experiment"` on `cosmo:Survey`. Worth knowing
because the IAU's Unified Astronomy Thesaurus is SKOS, not OWL, which is a
substantive point for the paper's related-work section.

**Dublin Core / `dcterms`**
A small, venerable metadata vocabulary: `creator`, `title`, `license`, `created`,
`modified`, `source`.
*In this repo:* the ontology header uses `dcterms:creator` (an ORCID),
`dcterms:title`, `dcterms:license`, `dcterms:created`, `dcterms:modified`.
`extract_constraints.py` uses `dcterms:source` to attach a DOI.

**`vann`**
A tiny vocabulary for vocabulary documentation. Its one important term here is
`vann:preferredNamespacePrefix`, which tells tools what short prefix to use.
*In this repo:* declares `"cosmo"` in the ontology header, which is why pyLODE
and other tools render `cosmo:Survey` rather than inventing `ns1:Survey`.

**pyLODE**
A documentation generator: reads an OWL file, emits a browsable HTML reference.
It relies on `rdfs:label` and `rdfs:comment` being present on every term — which
is why `PLAN.md` WP1 insisted on annotating all of them.
*In this repo:* `make pylode` → `docs/pylode/cosmo-onto.html` (3126 lines).

**w3id.org**
A community-run permanent-identifier service. You submit a pull request adding
an `.htaccess`, and `https://w3id.org/your-thing` redirects to wherever your
files currently live — so the IRI survives moving hosts.
*In this repo:* the ontology already *claims* `https://w3id.org/cosmo-onto#` as
its namespace, but the redirect **has not been registered yet**, so the IRI does
not resolve. `PLAN.md` WP1 covers this; it remains outstanding.

**Content negotiation**
Serving different representations of one IRI according to the client's `Accept`
header: a browser gets HTML documentation, an RDF tool gets Turtle. Implemented
in the w3id `.htaccess`. This is what makes an ontology IRI "dereferenceable".

**`owl:versionIRI`**
An IRI naming one specific version of an ontology, alongside the version-neutral
one. Lets a dataset record exactly which version it was built against.
*In this repo:* `https://w3id.org/cosmo-onto/0.3` in the ontology header.

**FAIR**
Findable, Accessible, Interoperable, Reusable (Wilkinson et al. 2016). Note the
distinction the paper turns on: public MCMC chains are already Findable and
Accessible, but not *Interoperable*, because their meaning lives in PDF prose
rather than in a machine-readable vocabulary. Interoperability is the gap
CosmoOnto targets.

**DOI / ORCID**
Persistent identifiers for documents and for people respectively.
*In this repo:* `dcterms:creator <https://orcid.org/0000-0002-4751-5138>` in the
ontology header; DOIs attached via `dcterms:source` in the generated constraint
files.

---

# Part B — Cosmology, for data stewards and ontology engineers

One line each, plus where the concept appears in the graph. This is the reverse
direction of the same bridge: enough to read `kg/prototype-kg.ttl` and
understand what the numbers are.

## B.1 The model and its parameters

**ΛCDM**
The standard cosmological model: a universe of cold dark matter plus a
cosmological constant Λ. "Flat ΛCDM" additionally fixes the spatial geometry to
be flat, leaving six free parameters.
*In this repo:* `ex:flat-lcdm`, a `cosmo:CosmologicalModel`, with six
`cosmo:hasParameter` links.

**Cosmological parameter**
A number in the model that observations constrain.
*In this repo:* class `cosmo:CosmologicalParameter`; six individuals in
`kg/prototype-kg.ttl`.

**H₀** — the Hubble constant, the present expansion rate, in km s⁻¹ Mpc⁻¹.
*In this repo:* `ex:h0`. Planck gives 67.36 ± 0.54; DESI DR1 gives 68.52 ± 0.62.

**Ωₘ** — the present matter density as a fraction of the critical density.
*In this repo:* `ex:omega-m`. Planck 0.3153 ± 0.0073; KiDS-1000 0.27 ± 0.04.

**Ω_b** — the baryon (ordinary matter) density fraction.
*In this repo:* `ex:omega-b`. Planck 0.0493 ± 0.0003.

**σ₈** — the amplitude of matter density fluctuations, as the RMS variation in
spheres of radius 8 h⁻¹ Mpc. The standard measure of clustering strength.
*In this repo:* `ex:sigma8`. Planck 0.8111 ± 0.0060; DES Y3 0.733 +0.039/−0.049.

**S₈** — a *derived* parameter, S₈ = σ₈ √(Ωₘ/0.3), constructed to be nearly
orthogonal to the Ωₘ–σ₈ degeneracy and therefore much better constrained by
lensing than either input alone. The headline number of every weak-lensing
survey.
*In this repo:* `ex:s8`, typed `cosmo:DerivedCosmologicalParameter` with
`cosmo:derivedFrom` pointing at both `ex:sigma8` and `ex:omega-m`. Planck
0.832 ± 0.013; KiDS-1000 0.759 +0.024/−0.021; DES Y3 0.776 ± 0.017.

**n_s** — the primordial scalar spectral index, the tilt of the initial
fluctuation spectrum.
*In this repo:* `ex:ns`. Planck 0.9649 ± 0.0042.

**Degeneracy**
Two parameters are degenerate when the data constrain a combination of them far
better than either separately, so the likelihood contour is a long ellipse. You
can trade one against the other without worsening the fit.
*In this repo:* `cosmo:degenerateWith`, declared symmetric, linking `ex:omega-m`
and `ex:sigma8`. The existence of S₈ is a direct response to this degeneracy.
Note the axiom at `ontology/cosmo-onto.ttl:315` wrongly makes degeneracy
reflexive, and degeneracy is not transitive in general.

## B.2 Statistical inference

**Likelihood**
The probability of the observed data given a set of parameter values. The
survey-specific object that encodes how the data constrain theory.
*In this repo:* class `cosmo:Likelihood`; `cosmo:employsLikelihood` links an
inference process to it.

**Prior**
The probability distribution assumed for the parameters before the data are
considered. A consequential and frequently-contested choice — two analyses of
the same data with different priors can give different answers, which is why it
belongs in the provenance record.
*In this repo:* `cosmo:PriorSpecification`, `cosmo:usesPrior`,
`config/priors.yaml` (dummy content).

**Posterior**
Prior × likelihood, normalised: the probability distribution of the parameters
after accounting for the data. The actual output of an analysis.
*In this repo:* `cosmo:PosteriorSample` (the raw samples) and
`cosmo:PosteriorSummary` (the reduced numbers).

**MCMC chain**
Markov Chain Monte Carlo: the list of parameter samples drawn from the
posterior. Typically megabytes to gigabytes. Public chain releases are the
primary reusable product of a cosmology analysis.
*In this repo:* `data/chains/` (gitignored, currently absent);
`scripts/fetch_chains.sh` is meant to populate it but does not.

**Nested sampling**
An alternative sampling algorithm that also computes the Bayesian evidence.
MultiNest and PolyChord are the common implementations.
*In this repo:* `cosmo:Sampler`, `cosmo:usesSampler`;
`extract_constraints.py` defaults `--sampler` to `MultiNest`.

**Marginalisation**
Integrating the posterior over the parameters you are not reporting, to get the
distribution of the one you are. Every quoted "0.832 ± 0.013" is a marginalised
1D summary of a 6+-dimensional posterior — and marginalising a curved
degeneracy can shift the peak, which is a real caveat for any tension metric
built from 1D numbers.
*In this repo:* the `cosmo:centralValue` / `cosmo:uncertaintyPlus` /
`cosmo:uncertaintyMinus` triples are marginalised 1D summaries.

**Confidence level / credible interval**
The probability mass an error bar covers. "68%" is the conventional 1σ interval.
*In this repo:* `cosmo:confidenceLevel 0.68` on all 14 constraints in
`kg/prototype-kg.ttl`.

**Asymmetric errors**
When the marginalised posterior is skewed, the upper and lower error bars
differ, written +0.024/−0.021.
*In this repo:* `cosmo:uncertaintyPlus` and `cosmo:uncertaintyMinus` are
separate properties for exactly this reason. `ex:kids-s8` is 0.759
+0.024/−0.021. Note `compute_tensions.py` averages the two, whereas `PLAN.md`
specifies using the error *facing* the other measurement.

**Covariance / correlation coefficient**
How two parameter estimates co-vary. Needed for any multi-dimensional tension
measure — a 2D tension cannot be computed from two 1D error bars alone.
*In this repo:* reified as `cosmo:ParameterCorrelation` with
`cosmo:correlationCoefficient`. `extract_constraints.py` computes a Pearson
coefficient from its (mock) 2×2 covariance.

**Fisher matrix**
The inverse of the forecast parameter covariance, computed from derivatives of
the model rather than from data. The standard tool for predicting how well a
future survey will do.
*In this repo:* `cosmo:FisherMatrix rdfs:subClassOf cosmo:PosteriorSummary`, and
`cosmo:ForecastProcess rdfs:subClassOf cosmo:InferenceProcess` — hooks placed
for a future worked example, currently unused.

## B.3 Tension

**Nσ tension**
A scalar summary of how much two measurements of the same quantity disagree,
expressed in standard deviations. The 1D Gaussian form is
Nσ = |μ₁ − μ₂| / √(σ₁² + σ₂²).
*In this repo:* `cosmo:tensionSigma` on `cosmo:TensionMetric`;
`gaussian_1d_tension()` in `kg/tensions/compute_tensions.py`.

**Parameter-difference / Mahalanobis tension**
The multi-dimensional generalisation: the distance of the difference vector from
zero, measured in units of the combined covariance. Required when the
disagreement lies along a degeneracy direction rather than in any single
parameter.
*In this repo:* the individual `cosmo:gaussian-nd-parameter-difference`
(a `cosmo:TensionMethod`) is declared at `ontology/cosmo-onto.ttl:328`, but
**no code implements it.** `PLAN.md` WP2 requires it for the headline Ωₘ–S₈
figure.

**The S₈ tension**
Weak-lensing surveys measure S₈ systematically lower than the value the CMB
predicts under ΛCDM, at roughly 2–3σ. Whether it is physics or systematics is
open.
*In this repo:* the worked example. Planck 0.832 ± 0.013 against KiDS-1000
0.759 +0.024/−0.021 and DES Y3 0.776 ± 0.017.
**Important:** KiDS-1000 and DES Y3 agree *with each other* — they are both low.
This is why the transitive `inTensionWith` axiom
(`ontology/cosmo-onto.ttl:319`) produces a conclusion a referee will
immediately recognise as false. See [`ARCHITECTURE.md`](ARCHITECTURE.md) §5.1.

**The H₀ tension**
The better-known analogue: local distance-ladder measurements of H₀ exceed the
CMB-inferred value by 4–6σ.
*In this repo:* `ex:h0` constraints are present, but no tension metric between
them is modelled.

## B.4 Observations and instruments

**CMB** — the cosmic microwave background, relic radiation from recombination at
redshift ≈ 1100. The tightest single-probe constraint on ΛCDM.

**Weak lensing / cosmic shear** — the small coherent distortion of galaxy shapes
by intervening mass. Directly sensitive to the σ₈–Ωₘ combination, hence to S₈.

**3×2pt** — the joint analysis of three two-point correlation functions: shear ×
shear, galaxy position × shear, galaxy position × position. The standard
large-scale-structure analysis.

**COSEBIs** — Complete Orthogonal Sets of E/B Integrals, a shear statistic that
cleanly separates the physical E-mode from the systematics-indicating B-mode.
The KiDS-1000 cosmic-shear analysis uses them.

**BAO** — baryon acoustic oscillations, a fixed comoving length scale imprinted
on the galaxy distribution, used as a standard ruler.

**Boltzmann code** — software that integrates the coupled Boltzmann equations to
predict CMB and matter power spectra from parameters. CAMB and CLASS are the
two in common use.
*In this repo:* `cosmo:BoltzmannCode rdfs:subClassOf cosmo:TheoryCode`, itself
`rdfs:subClassOf prov:SoftwareAgent`; `config/class_config.ini` (dummy).

**getdist** — the standard Python package for analysing MCMC chains: marginalised
limits, covariances, contour plots.
*In this repo:* `extract_constraints.py` is written around it, but the import is
commented out and **getdist is not in `pyproject.toml`**. This is why the script
falls back to mock data.

## B.5 Surveys in the graph

| Individual | What it is |
|---|---|
| `ex:planck-2018` | ESA *Planck* satellite, CMB. The reference ΛCDM constraint |
| `ex:kids-1000` | Kilo-Degree Survey, 1000 deg² cosmic shear (VST) |
| `ex:des-y3` | Dark Energy Survey, Year 3 3×2pt |
| `ex:desi-dr1` | DESI Data Release 1, BAO combined with CMB |

Two further surveys appear in the crate payload but not the KG: **Euclid** (ESA
weak-lensing satellite, `data/euclid_wl_summary.fits`) and **SKAO** (Square
Kilometre Array Observatory, 21 cm intensity mapping,
`data/skao_21cm_summary.fits`). Both files are 3-line dummy stubs, not FITS.

---

## Two terms that mean different things in each field

Worth flagging explicitly, because they cause real confusion in conversation.

| Term | To a cosmologist | To an ontologist |
|---|---|---|
| **Model** | ΛCDM — a physical theory with free parameters | A schema or formal structure; "data model" |
| **Parameter** | Ωₘ, σ₈ — a physical quantity | A function argument, or a configuration value |
| **Domain** | The region of parameter space under consideration | The declared subject type of a property |
| **Constraint** | A measurement with error bars | A validation rule that data must satisfy |

The last two are the ones that bite. In this repository, `cosmo:ParameterConstraint`
means the *cosmologist's* sense — a measurement — and `rdfs:domain` means the
*ontologist's* sense, which is not even a constraint at all but an inference
rule. Both usages are standard in their own community, and both appear in the
same file.
