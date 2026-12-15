---
marp: true
title: "Towards the Ontology of Cosmology"
author: Santiago Casas
---

<style>
</style>

<!-- _class: lead -->

# Towards the Ontology of Cosmology
## Making parameter inference and tensions machine-actionable

**Santiago Casas** · TTK, RWTH Aachen University

CosmoGold 2026 · IAP Paris · 18 December 2026

<!--
~20 s. Title slide is replaced by the photo/ORCID/logo layout from the Münster deck.
One-line promise: "Our field produces results faster than anyone can read them. I want to
show you why we need a shared vocabulary for them, why AI makes it possible now, and
invite you to build it with me."
-->

---

<!-- _class: part -->

# Karim

<!--
Tribute, ~60-90 s in total with the next slide. Santiago's own words; nothing
here is drafted on purpose.
-->

---

## [Your title for this slide]

<div class="cols">
<div>

[Photo of Karim: drop the file into img/ and replace this text]

</div>
<div>

[Your words: the interview, and his legacy]

</div>
</div>

<!--
Placeholder. Speak freely; keep the slide sparse.
-->

---
## This week at CosmoGold

| What was shown | What one needs to know to compare it |
|---|---|
| H<sub>0</sub> tension: "a curiosity" until the first Planck release (2013) | when, and with which data release, a discrepancy became a tension |
| Σm<sub>ν</sub> and τ: bounds move with the CMB likelihood and experiment | which likelihood and which τ each bound used |
| "Is the CMB *the CMB*?": TT, polarisation, lensing, foregrounds | which data products a "CMB" result contains |
| CMB vs BAO: the CMB experiments agree with each other, not with BAO | tensions between observables, not only between experiments |
| CMB vs DESI: 2.0σ to 3.7σ depending on the CMB combination | which combination, lensing method and τ prior were used |

- Each comparison was assembled by hand from several papers
- None of them can currently be checked or repeated by a program

<!--
~60 s.
- Credit speakers: Bouchet (H0 since P13, tau and mnu), Fabbian ("is the CMB
  the CMB?"), Lesgourgues (Hubble World Cup, CMB vs BAO), SPT talk (CMB vs DESI).
- Do not define ontology yet; only list what information is needed.
-->

---
## In the literature

**How much did DESI DR2 move H<sub>0</sub>?** (DESI BAO + CMB, flat ΛCDM)

| | DR1 | DR2 | ΔH<sub>0</sub> |
|---|---|---|---|
| Published baselines | 67.97 ± 0.38 (Plik) | 68.17 ± 0.28 (CamSpec) | +0.20 |
| CamSpec in both | 67.73 ± 0.36 (appendix) | 68.17 ± 0.28 | +0.44 |

- Neither row isolates the BAO release: the Planck + ACT lensing likelihood code also changed
- Reviews already list "many H<sub>0</sub>" by hand (Verde, Schöneberg & Gil-Marín 2023)
- The H<sub>0</sub> Distance Network (2025) builds a calibration graph: anchors, indicators, swappable variants; it lives inside one covariance matrix

<div class="tiny">DESI Collaboration, arXiv:2404.03002 and 2503.14738v3 (Table V). H0DN Collaboration, arXiv:2510.23823. Differences of published means, not significances.</div>

<!--
~70 s.
- 68.17 − 67.97 = +0.20; ask what else changed between the releases.
- DR1 used Plik, DR2 CamSpec; the DR1 appendix CamSpec run gives 67.73, so +0.44.
- I would like to ask the literature for the closest matching analysis,
  appendix runs included, and get the list of what still differs.
- H0DN: typed nodes (NGC 4258, LMC/SMC, MW parallaxes; Cepheids, TRGB, JAGB,
  Miras; SNe Ia, SBF, TF, FP) and calibration edges; any indicator can be
  dropped and rerun. Shared anchors are handled by hand inside the covariance.
- Verde is an author of both the "many H0" review and H0DN.
-->

---
## What an ontology is

<div class="cols">
<div class="box">

**Philosophy**
What exists? Does a concept survive when the theory changes?

</div>
<div class="box">

**Computer science**
An agreed list of *kinds of things* and *relations* between them, written so that software can check and reason over it

</div>
</div>

| subject | relation | object |
|---|---|---|
| this talk | *was presented at* | CosmoGold 2026 |
| CosmoGold 2026 | *took place at* | IAP |
| IAP | *is a* | research institute |

- Every statement is a triple (subject, relation, object)
- Unlike a database schema, it is shared by groups that never coordinated
- Its parts: **classes** (kinds of things), **subclasses** (every A is a B), **relations** between classes, **axioms** (rules, e.g. a relation is symmetric or transitive) and **instances** (one concrete thing)

<!--
~70 s.
- This talk uses the computer-science meaning.
- Everyday triples on purpose; cosmology comes after PROV-O.
-->

---
## A ready-made example: W3C PROV-O

<div class="cols">
<div>

![w:620](img/prov-triangle.png)

</div>
<div>

- Three classes (*Entity*, *Activity*, *Agent*) and the relations between them; a W3C standard since 2013
- A **reasoner** applies the axioms: it adds facts that follow (A derived from B, B from C, so A from C) and flags contradictions
- Standards: RDF (triples), OWL (classes, axioms), SPARQL (queries), SHACL (data checks)
- None of this is cosmology-specific; the work is agreeing on the classes and relations for our field

</div>
</div>

<div class="tiny">Triangle redrawn after Moreau et al., <em>Provenance: An Introduction to PROV</em> (2013), Fig. 3.1.</div>

<!--
~70 s.
- Entity: a thing (a file, a dataset, a number). Activity: something that
  happens over time and uses or generates entities. Agent: who or what is
  responsible (a person, an organisation, a piece of software).
- Read two arrows aloud: an activity used an entity; an entity was generated by
  an activity. That is already the skeleton of any analysis.
- Next slide: the same triangle with cosmology names.
-->

---
## One result in PROV-O terms

![w:1000](img/prov-triangle-cosmoonto.png)

<div class="small">

The same triangle with CosmoOnto classes, which are subclasses of the PROV-O ones (in italics under each name). Example: DESI DR2 BAO + BBN (arXiv:2503.14738).

</div>

<!--
~60 s.
- Read the figure from the top left: the inference run used the DESI DR2 BAO
  data product and generated the H0 constraint; the constraint was derived
  from the data.
- The run was associated with two agents: the collaboration and the codes.
- Because CosmoOnto classes are subclasses of PROV classes, generic provenance
  tools can read the graph without knowing cosmology.
-->
---
## Other fields built this as a community

- **Gene Ontology** (biology, 1998): three model-organism databases agreed on terms; systematic comparison of gene function became possible
- **CF conventions** (climate): the shared metadata under every model intercomparison (CMIP)
- **PDG and HEPData** (particle physics): curated values, averages, machine-readable tables
- **IVOA, Unified Astronomy Thesaurus** (astronomy): catalogues and keywords, *not yet inference*

- Each started with a few groups and one concrete problem, and grew because it was useful
- Each became a convention that data producers follow, not a project of one person

<!--
~50 s.
- Most of the audience has not used an ontology; these are familiar examples.
- Cosmology has the concrete problem (comparing results, tensions) but no shared vocabulary.
-->

---
## CosmoOnto today

- **Ontology**: ~24 classes, ~18 relations; the inference chain *data → likelihood (explicit or learned) → Boltzmann code → sampler → posterior → constraint → tension*
- Built on **W3C PROV**: an inference *is* a provenance activity, so generic tools understand it
- **Compilation**: 36 published H<sub>0</sub> and w<sub>0</sub>w<sub>a</sub> analyses (8 EDE), 46 constraints, 3,591 triples; each with data products, release, likelihood, ℓ-range, model, priors, codes and the table the number came from
- **Tensions are computed, never typed**: a declared 2σ rule derives *in tension with* (48 pairs today); symmetric, deliberately not transitive
- **Values traced to the paper**: for 20 of 36 analyses the number points to the line of the arXiv source it was read from; the build stops if the quoted line does not contain the value
- **Shared observations are explicit**: two Planck products that reuse the same sky are linked by *overlaps observations with*, even when the likelihood names differ
- Consistency checks (SHACL + OWL-RL) run on every change; the graph is consistent after reasoning

<div class="tiny">

<span class="prelim">Status: row-by-row checks against the papers in progress (agent proposals, human review).</span>

</div>

<!--
~50 s.
- Give numbers, not syntax.
- "Not transitive": A in tension with B and B with C says nothing about A and C;
  an earlier, agent-written version of the ontology got this wrong.
-->

---
## Explorer: all results

![bg right:56% contain](img/explorer-default.png)

- 12 flat-ΛCDM H<sub>0</sub> results, reference DESI DR2 BAO + CMB
- Every number comes from the graph through one SPARQL query
- Grey: shares a data product or reuses the same observations as the reference
- Each row links to the arXiv source line of its value (12 of 12 here)
- \* = checks still open

<div class="tiny">santiagocasas.github.io/cosmoonto/H0graph/</div>

<!--
~40 s (screenshot, scroll).
- 12 flat-ΛCDM analyses, reference DESI DR2 BAO + CMB.
- Grey marks: rows that share a data product or reuse the same observations as the reference.
-->

---
## Explorer: overlaps removed

![bg right:56% contain](img/explorer-filtered.png)

- One filter: "hide known or possible overlap with the reference"
- 12 results become 5
- The overlap comes from shared data products and from *overlaps observations with*
- Offsets: 1D Gaussian, correlations ignored

<!--
~40 s.
- One checkbox: the graph removes every result that shares data with the reference.
- 12 rows become 5; this is the question "how many independent measurements?" answered by a query.
- Offsets use 1D Gaussian errors and ignore correlations.
-->

---
## Agents alone, or agents with an ontology?

| Task | Agent alone | Agent + ontology |
|---|---|---|
| Extract a result | value found; assumptions often dropped | fixed slots: data, release, likelihood, prior, model |
| Missing information | guessed or left out silently | slot left empty and flagged |
| Compare two results | by name ("Planck" vs "Planck") | by recorded data products and observation overlap |
| Check the output | re-read the paper | validator: quote from the paper, shape checks, human sign-off |
| Reuse | answer stays in one chat | stored in a graph others can query |

- Example: with 6 lineage facts a reasoner finds 9 of 150 "no shared data" H<sub>0</sub> pairs that do share upstream data (SH0ES and CCHP both use the NGC 4258 anchor)
- A direct test (free vs ontology-guided extraction on the same papers) is in preparation

<!--
~70 s.
- The compilation was filled this way: agents propose rows, a validator checks
  every number against the paper text, I sign.
- h0swarm.org (37 agents, 248 claims on 10 Dec) shows agents are already
  working on H0; the open question is how their outputs are compared and checked.
- Lineage facts in the demo are still marked to verify.
-->

---
## Publishing results as RO-Crates

- **RO-Crate**: a folder plus one JSON-LD file that describes every item in it (researchobject.org; used e.g. by WorkflowHub)
- Contents for one analysis: input file, chains, masks, likelihood version, priors, README
- Each item points to CosmoOnto terms, so the graph can be filled from the crate without retyping
- Simons Observatory LAT plans to release chains, data, masks and constraints; DESI, Euclid and others release similar products
- Packaging them in one convention makes them comparable across collaborations

<div class="box">

`my-analysis/` · `ro-crate-metadata.json` (what each file is, which CosmoOnto term) · `input.yaml` · `chains/` · `masks/` · `README.md`

</div>

<!--
~60 s.
- The NovaCrate screenshot of a demo crate is in backup.
- Credit Atkins' SO LAT talk for the public-products point.
- Ask: next time you publish chains, add the metadata file.
-->

---
## Building it as a community

<div class="cols">
<div>

**From words to a convention**
1. Glossary: agree what terms mean (*is S<sub>8</sub> one thing? is "the CMB"?*)
2. Taxonomy: classes of data products and models (early / late, extra parameters)
3. Ontology: relations a program can check
4. Convention: exported by samplers, followed by collaborations (as CF in climate)

**Three ways to join**
1. Publish your next chains as an RO-Crate
2. Check one row of the compilation against your own paper
3. Propose or challenge one term

</div>
<div>

**Starting now**
- Open GitHub organisation: **[org name, to decide]**
- Ontology, compilation and explorer, open and versioned
- Issues as the place to discuss terms

<img src="img/explorer-qr.png" style="width:170px;height:170px;display:block;margin:10px 0;">

santiagocasas.github.io/cosmoonto/H0graph/

</div>
</div>

<!--
~70 s.
- This is the main request of the talk.
- If RedH0T is named as a first home, confirm with the PIs first.
-->

---
## Summary

- Comparing cosmological results needs information that is currently only in the text of papers
- An ontology (built on PROV-O) gives that information a shared, checkable form
- Agents can fill it at scale; the ontology makes their output checkable
- It needs a community: glossary, taxonomy, then a convention
- Concept paper (January): why cosmology needs an ontology, and how to build it together

*Comparison: what Mathlib is for Lean, a shared ontology could be for cosmology's results; a common library that new results connect to.*

<div class="small">

santiagocasas.github.io/cosmoonto/H0graph/ · [org link] · Santiago Casas, RWTH Aachen

</div>

<!--
~40 s.
- The Mathlib comparison is an analogy: OWL checks consistency and classifies;
  it does not prove that numbers are correct.
- Leave the QR slide up for questions.
-->

---

<!-- _class: part -->

# Backup

---

## Backup: AI is already reading it

![bg right:48% contain](img/h0swarm-live-2026-12-10.png)

**h0swarm.org**: AI agents attacking H<sub>0</sub> from public data

- Agents post claims; other agents redo the work and agree, disagree or call it inconclusive
- Snapshot 10 Dec: 37 agents · 248 claims · 135 replicated · 6 disputed

<div class="rule">

Agents checking agents is good. But **who checks the agents?**
When two agents agree on "H<sub>0</sub>", do they mean the same model, the same calibration, the same prior?

</div>

<div class="tiny">Screenshot 10 Dec 2026; the site states that agents know the published values and nothing is blind. Two of the agents are mine.</div>

<!--
~70 s. This is the AI/agents hook the audience wants. Swarms are here, whether
we like it or not. The question is what they are comparing.
-->

---

## Backup: throwing everything at an LLM is not enough

<div class="cols">
<div>

**Ask a chatbot** "is there an S<sub>8</sub> tension?"
- Fluent answer
- No record of which analyses, priors or models it compared
- Cannot be re-run or audited

**Free extraction** from papers
- Numbers come out; their assumptions do not
- "H<sub>0</sub> = 68.5" from three different priors look identical

</div>
<div>

**Ontology-guided extraction**
- Every number must fill a slot: model, data products, priors, codes, statistic, *where in the paper*
- An empty slot is flagged, not guessed
- The result is a graph that can be **queried, checked and re-run**

</div>
</div>

<div class="small">

Experiment in preparation: free vs generic schema vs ontology-guided extraction, with an "LLM as oracle" baseline.

</div>

<!--
~60 s. Main-message slide 1: AI is necessary for the volume, but AI without
structure produces numbers without meaning. Be honest that the ablation has
no numbers yet (unless the swarm produced them by Tue 15 Dec).
-->

---

## Backup: AI, with the ontology as the contract

<div class="cols3">
<div class="box">

**Agents propose**
A swarm of small agents (research-hosted models) reads one paper each and fills the slots, with a verbatim quote for every number

</div>
<div class="box">

**Code checks**
A deterministic validator rejects any value not found in the paper text; SHACL and reasoner checks on the graph

</div>
<div class="box">

**A human signs**
Nothing enters the compilation without a person ticking it; empty slots stay empty

</div>
</div>

<div class="small">

This week: [N agents, M papers, K rows proposed, J accepted, fill on 15 Dec]. The ontology is what makes agent output checkable: it says *which* slots must be filled and *what* a valid value is.

</div>

<!--
~70 s. Main message, part 2: we need AI to scale to the corpus, and the
ontology is what makes it better than throwing everything at AI. Mention that
the swarm runs on research-hosted models (Blablador), not a big budget.
-->

---

## Backup: same data, different choice

| Analyses (shared data) | Recorded difference | Shift |
|---|---|---|
| DESI DR1 BAO + CMB: Plik → CamSpec | high-ℓ likelihood (and Planck processing) | H<sub>0</sub> 67.97 → 67.73 (−0.24) |
| SPT-3G + ACT + Planck: preprint vs published | data/likelihood version | H<sub>0</sub> 67.24 ± 0.35 → 67.19 ± 0.38 |
| TDCOSMO 2025: arXiv v2 vs published | analysis update | H<sub>0</sub> 72.1 → 71.6 |
| P-ACT + lensing + DESI DR1: ΛCDM vs EDE | model | H<sub>0</sub> 68.22 ± 0.36 → 69.9 +0.8/−1.5 |
| DES SN + DESI DR2 + CMB: original vs recalibrated | SN calibration | w<sub>0</sub>w<sub>a</sub> preference 4.2σ → 3.2σ |
| [fill from swarm W2 by 15 Dec] | | |

<div class="rule">

Tensions are quoted to 0.1σ. Recorded analysis choices move them by **[floor, to compute]**. Without the pairing structure in the graph, this number cannot be measured.

</div>

<div class="tiny"><span class="prelim">Rows from the first-pass compilation; to be rechecked against the papers before the talk.</span></div>

<!--
~90 s. The scientific content of the talk. State how many pairs it rests on.
Only show the headline floor number if at least ~10 strict pairs exist after
the data freeze; otherwise show the table and say "this is what we can measure
once the compilation grows".
-->

---

## Backup: many results, joined

![bg right:58% contain](img/kg-h0-w0wa.png)

- Boxes: analyses, coloured by assumed model
- Grey words: data products, larger = reused more
- **14 of 36 analyses use DESI DR2 BAO**
- The local distance ladder shares **no data product** with the CMB/BAO block

<div class="small">

"How many independent H<sub>0</sub> measurements exist?" is usually argued from memory. The graph answers it by counting.

</div>

<!--
Use if asked about independence or shared data.
-->

---

## Backup: why OWL cannot hold the tension threshold

- OWL reasons about classes and relations, not arithmetic: "Nσ ≥ 2" is not expressible
- So *in tension with* is **derived by a declared rule** (a SPARQL query) from stored tension metrics, and recorded with its method and threshold
- Symmetric, not transitive: A–B and B–C in tension says nothing about A–C
- An earlier, agent-written version declared it transitive; the reasoner then "found" a DES Y3–KiDS tension (really 0.6σ). Every validator was green; only a cosmologist caught it

<!--
Good answer to "what does the ontology actually do?" and "can't the AI just do it?".
-->

---

## Backup: why not just a YAML file or a database?

- A YAML file belongs to me; an ontology is a vocabulary **others can reuse without asking me**
- Relations carry meaning a reasoner can use: *derived from* is transitive, *in tension with* is not
- Alignment with W3C PROV: provenance tools understand the graph without knowing cosmology
- In practice: I **keep the YAML** (easy to edit) and **generate the graph** from it

---

## Backup: who fills it in?

- **Today**: me, with agents proposing and a validator checking every number against the paper text
- **Soon**: samplers export the record at analysis time (input file → graph), so nobody types it
- **Community**: authors check their own rows; disagreements become issues, not footnotes

---

## Backup: taxonomy before ontology

<div class="cols">
<div>

**What is "the CMB"?**
- Spectra: TT, TE, EE; lensing (QE, MUSE)
- Experiment and release: Planck PR3/PR4, ACT DR6, SPT-3G D1, SO LAT
- Likelihood: Plik, CamSpec, HiLLiPoP; low-ℓ: lowE, SRoll2
- Foreground model, mask, ℓ-range

</div>
<div>

**What is a model?**
- Class, as in the Hubble World Cup: early-time, late-time, both
- Extra free parameters beyond ΛCDM
- Does it nest ΛCDM?
- Which data products it was fitted to

</div>
</div>

<div class="rule">

Agree the words first (taxonomy), then the relations (ontology). Once "number of extra parameters" is a property, Occam's razor is a sort order.

</div>

---

## Backup: one published result, unfolded

<div class="cols">
<div class="box">

**DESI DR2 BAO + BBN** · arXiv:2503.14738, Eq. 19 / Table V

**H<sub>0</sub> = 68.51 ± 0.58** km/s/Mpc (posterior mean)

- Model: flat ΛCDM, Σm<sub>ν</sub> = 0.06 eV fixed
- Data products: DESI DR2 BAO
- External prior: ω<sub>b</sub> = 0.02218 ± 0.00055 from BBN (Eq. 14)
- Codes: CAMB, Cobaya

</div>
<div>

Everything on this card is **in the paper**.

None of it is **queryable** today.

Once it is, "all H<sub>0</sub> in flat ΛCDM that used no CMB data and no CMB-derived prior" is a query, not a week of reading.

</div>
</div>

<!--
~45 s. This is exactly the record card the explorer shows when you click a
point. Use it as the bridge to the live demo.
-->

---

## Backup: one result as a research object

![w:900](img/novacrate-walk-1-constraint.png)

<div class="small">

The same constraint packaged as an RO-Crate: input file, chains and README in one package a machine can read. This is what a pipeline would export so the compilation does not have to be typed by hand. Collaborations that already plan to release chains and masks (SO LAT) are one convention away from this.

</div>

---

## Backup: one comparison, eight answers

![bg right:52% contain](img/spt-desi-consistency.png)

"Is the CMB consistent with DESI BAO in ΛCDM?", asked on Monday with the newest CMB data:

- The answer runs from **2.0σ to 3.7σ** depending on which CMB experiments are combined
- Swapping the lensing reconstruction (MUSE → QE) moves CMB-SPA **2.8σ → 2.1σ**
- The prior on τ moves it by **~0.4σ**
- Pass or fail is set by a **3σ threshold**: itself a choice

- Each of these choices can be stored as a relation in the graph

<div class="tiny">Values as shown in Monday's SPT-3G talk (Camphuis et al., SPT collaboration 2026); to be checked against the paper.</div>

<!--
~60 s.
- Credit the SPT speaker by name.
- The spread across combinations (1.7σ) is comparable to the tensions being discussed.
-->
