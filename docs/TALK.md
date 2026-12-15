# Talk outline: CosmoGold 2026

**Towards the Ontology of Cosmology: Making Parameter Inference and Tensions Machine-Actionable**
Fri 18 Dec 2026, 11:20, Amphithéâtre Henri Mineur (IAP). 20-minute slot: plan
15 minutes of talk, 5 of questions. Session: new numerical methods.

Draft of 14 Nov 2026. Companion to `docs/PITCH.md`, which holds the argument;
this file holds the order of slides. Twelve slides, a little over one minute each.

Status tags: **[ready]** exists now, **[needs rows]** depends on the
compilation being extended and checked, **[to build]** not started.

## Part 1. One question, two meanings (3 min)

### 1. How much did DESI DR2 move H₀? (45 s) [ready]
- [Opening slide](desi-release-comparison.svg). Start with the two baseline
  results: 68.17 − 67.97 = +0.20. Ask: “What else changed between releases?”
- DR1 used Plik; DR2 used CamSpec. The DR1 appendix gives 67.73 for CamSpec,
  so matching the high-ℓ likelihood family gives 68.17 − 67.73 = +0.44.
  Even that comparison spans a Planck+ACT lensing code update.
- “I want to ask the literature for the closest matching analysis, including
  appendix runs, and get back a list of what still differs.” These are
  differences of published means, not significances or isolated BAO effects.
- Sources: [DR1](https://arxiv.org/abs/2404.03002), flat ΛCDM summary table
  and appendix `eq:LCDM_DESI+CamSpec_results`; [DR2](https://arxiv.org/abs/2503.14738v3),
  Table V and the CMB likelihood footnote.

### 2. Two meanings of "ontology"  (60 s)  [ready]
- Left, the philosopher's question: what does the symbol refer to, and does
  it survive if the model changes?
- Right, the computer scientist's question: how do we write the definitions
  down so that software can tell the two H0 apart?
- Say: this talk is about the second, and takes one design decision from the
  first.
- Acknowledge the review by Verde, Schöneberg and Gil-Marín ("A tale of many
  H0", arXiv:2311.13305): the field already knows there are many H0; what is
  missing is a form a machine can use.

### 3. What a computational ontology is  (75 s)  [ready]
- Three statements, one line each:
  1. An agreed list of kinds of things and of relations between them.
  2. Every statement is a triple. Show a real one from the graph:
     *DESI DR2 BAO + BBN* -> *assumes* -> *flat LCDM*.
  3. Not a database schema: a schema belongs to one database, an ontology is
     shared by groups that never coordinated.
- One sentence for the design decision: if LCDM is replaced, H0 as a model
  parameter may not survive, but relations such as "this dataset constrains
  that distance ratio" will, so the design records relations first. Name
  structural realism once, in passing, and move on.

## Part 2. One analysis as a record, many as a graph (3 min)

### 4. One published result, unfolded  (60 s)  [ready]
- One row of the compilation shown as a card: value, data products, model,
  external priors, quoted statistic, codes, source and version.
- Suggested row: DESI DR2 BAO + BBN, because its BBN prior is explicit and
  the H0 value depends on it.
- Say: everything on this card is in the paper. None of it is in a form you
  can query.

**Backup only:** [DESI DR2 H₀ comparison](desi-h0.svg) illustrates how
to encode the provenance of a compressed CMB prior.

Speaker notes: the BBN calibration is Ω_b h² = 0.02218 ± 0.00055.
The Gaussian prior is **100** θ* = 1.04110 ± 0.00053 (width inflated by
about 75% relative to Planck). The third row replaces BBN with the full
CMB combination, including lensing. Use the table and main equation's
68.51; the conclusion gives 68.50. [Paper](https://arxiv.org/abs/2503.14738v3).

### 5. Many results, joined  (60 s)  [needs rows]
- **36 analyses · 46 parameter constraints · 3,566 RDF triples**
  (15 December 2026 snapshot of `kg/constraints/h0_w0wa.ttl`, including computed comparisons).
- Say: “One of those statements links two different Planck products because
  they reuse observations. That lets us ask which results still overlap
  even when the likelihood names differ.”
- Figure: `docs/kg-h0-w0wa.png`, regenerated from the checked compilation.
- Two things to point at: one data product feeding a large share of the
  analyses, and the local distance ladder sitting apart from the rest.
- State the modelling choice openly: whether the calibrator supernovae and
  the Hubble-flow sample are one data product or two changes this picture.

### 6. Ask the graph a question  (60 s)  [to build]
- Live or recorded: the whisker plot regenerated from a query, then the
  filter changed (for example: no CMB data; or flat LCDM only) and the plot
  and the N_sigma change.
- Have a recorded fallback. Do not depend on the network.

## Part 3. What you can measure with it (4 min)

### 7. Same data, different choices  (90 s)  [needs rows]
- Return to the opening slide. At fixed DR1 BAO the change from Plik
  (PR3) to CamSpec (PR4) shifts the mean by −0.24. The Planck data
  processing also changes, so exclude it from strict fixed-input pairs.
- A table of pairs that share data and differ in one recorded choice, with
  the shift in the result. Pairs available now are listed in `docs/PITCH.md`.
- This is the central slide of the talk.

### 8. The analysis-choice floor  (75 s)  [needs rows]
- One number: the typical shift across the pairs, set against the precision
  at which tension significances are quoted.
- Say plainly how many pairs it rests on and that the tensions are 1D
  Gaussian estimates.
- Connect to the week: the talks on profile likelihoods, on prior effects
  for w0wa, and on posterior-predictive tension each showed one such choice.
  Check the final programme and name them.

### 9. How many independent measurements?  (60 s)  [needs rows]
- The count of analyses that share no data product, compared with the number
  of points on a typical whisker plot.
- Precedent: the Local Distance Network did this for the local rungs.

## Part 4. A community effort, as in other fields (3 min)

### 10. Other fields have done this  (75 s)  [ready, dates to check]
- One line each, phrased by what the field gained:
  - Gene Ontology (biology): begun in 1998 by three model-organism
    databases; made systematic comparison of gene function possible.
  - CF conventions (climate): the shared metadata under model
    intercomparison (CMIP).
  - PDG and HEPData (particle physics): curated values, averages, scale
    factors for discrepant results, machine-readable tables.
  - IVOA and the Unified Astronomy Thesaurus: astronomy already does this
    for catalogues and keywords, not yet for inference.
- Say: each began with a few groups and one concrete pain, and grew by being
  useful.

### 11. What it would take in cosmology  (75 s)  [to build]
- Three steps: agree on about thirty terms; export them from the input files
  of Cobaya, MontePython and CosmoSIS at analysis time; keep an open,
  versioned compilation.
- A first home: the H0 tension work in RedH0T. Confirm with the PIs before
  putting the project name on a slide.
- One request, on the slide with the repository link: send the input file of
  your last analysis.

## Part 5. Outlook (2 min)

### 12. Where this goes  (90 s)  [ready]
- Tension as a function of assumptions: which minimal set has to be dropped
  for a tension to disappear.
- AI agents that propose or check analyses need exactly this layer; one
  sentence, with CLAPP as the link to existing work.
- The worked example promised in the abstract: the joint weak-lensing and
  21cm intensity-mapping run packaged as an RO-Crate. Show it as a
  30-second recording of the walk from the S8 constraint to the run to the
  prior file (steps in `docs/RO-CRATE.md`), not as a static figure. Say what
  it is in their terms: the input file, the chains and the README in one
  package a machine can read, and the thing a pipeline would export so that
  the compilation does not have to be typed by hand.
- Paper: arXiv in January, built from the same compilation.

## Backup slides
- Why not a YAML file or a database?
- Who fills it in?
- Is the floor not just known systematics?
- The ontology class diagram (`docs/cosmo-onto-hierarchy.png`).
- Why OWL cannot hold the tension threshold, and where the rule lives.

## Things that must exist by 11 December
1. Compilation checked by hand, with ten to fifteen same-data pairs.
2. The query-driven whisker plot, with a recorded fallback.
3. The weak-lensing and 21cm crate with real payloads.
4. A decision on the supernova data-product question (slide 5).

## Optional
Several speakers tie their talk to Karim Benabed's work. If there is an
honest link, one sentence on slide 4 or 5 is enough: the Planck likelihood is
among the most reused objects in any such graph.
