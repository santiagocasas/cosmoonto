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

## How much did DESI DR2 move H<sub>0</sub>?

| DESI BAO + CMB, flat ΛCDM | DR1 | DR2 | ΔH<sub>0</sub> |
|---|---|---|---|
| Published baselines | 67.97 ± 0.38 (Plik) | 68.17 ± 0.28 (CamSpec) | **+0.20** |
| CamSpec in both | 67.73 ± 0.36 (CamSpec, appendix) | 68.17 ± 0.28 (CamSpec) | **+0.44** |

<div class="rule">

Neither comparison isolates the BAO release: the Planck + ACT lensing likelihood code also changed between the papers. I want to ask the literature for the closest matching analysis, appendix runs included, and get back a list of what still differs.

</div>

<div class="tiny">DESI Collaboration, arXiv:2404.03002 (summary table, CMB appendix) and 2503.14738v3 (Table V, CMB likelihood footnote). Differences of published means, not significances.</div>

<!--
~45 s. Open with the question, not the answer. 68.17 − 67.97 = +0.20; ask "what
else changed between releases?" DR1 used Plik, DR2 CamSpec; the DR1 appendix
CamSpec run gives 67.73, so +0.44. Even that spans a lensing code update.
Optional, if honest: the Planck likelihood is among the most reused objects in
any such graph (link to Karim's work).
-->

---

## Monday, in this room

A result is a **number plus its assumptions**, written in prose. From Monday:

| What we heard | What a machine would need to know |
|---|---|
| H<sub>0</sub>: "a curiosity" until the first Planck release, 2013 | **when, and on what evidence**, a discrepancy became a tension |
| Σm<sub>ν</sub> vs τ: moves with the CMB likelihood and experiment | which **likelihood** and which **τ**; and *how many such tensions exist?* |
| "Is the CMB *the CMB*?" TT, polarisation, lensing, foregrounds | a shared **taxonomy of data products**, before any reasoning |
| CMB vs BAO: the CMB experiments agree, the observables do not | tensions between **observables**, not only between experiments |

<div class="rule">

Every one of these is a comparison across papers, rebuilt by hand. None can be re-checked by a machine today.

</div>

<!--
~80 s. Credit speakers by name: Bouchet (Planck legacy: H0 from P13, tau-mnu),
Fabbian ("is the CMB the CMB?"), Atkins (SO LAT public chains, masks), Lesgourgues (Hubble world cup: model classes,
CMB vs BAO, Occam), Galli (SPT: Planck should have blinded), Wandelt (simulation-based, likelihood-free inference). Do not define ontology yet.
The field already knows there are many H0 (Verde, Schöneberg & Gil-Marín, "A
tale of many H0"); what is missing is a form a machine can use.
-->

---

## AI is already reading it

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

## Throwing everything at an LLM is not enough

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

## What an ontology is

<div class="cols">
<div class="box">

**Philosophy**
What exists? Does a concept survive when the theory changes?

</div>
<div class="box">

**Computer science**
An agreed vocabulary of *kinds of things* and *relations*, written so that software can check and reason over it.

</div>
</div>

| subject | relation | object |
|---|---|---|
| DESI DR2 BAO + BBN | *assumes* | flat ΛCDM |
| DESI DR2 BAO + BBN | *uses prior* | ω<sub>b</sub> = 0.02218 ± 0.00055 (BBN) |
| H<sub>0</sub> = 68.51 ± 0.58 | *was generated by* | DESI DR2 BAO + BBN |

<div class="small">

Not a database schema: a schema belongs to one database; an ontology is shared by groups that never coordinated. Design choice from the philosophy side: **record relations first**. If ΛCDM goes, "H<sub>0</sub> as a parameter" may not survive; "this dataset constrains that distance ratio" will.

</div>

<!--
~75 s. Two meanings, one example, one design decision. Structural realism,
at most named once in passing.
-->

---

## Other fields built this as a community

- **Gene Ontology** (biology, 1998): three model-organism databases agreed on terms; systematic comparison of gene function became possible
- **CF conventions** (climate): the shared metadata under every model intercomparison (CMIP)
- **PDG and HEPData** (particle physics): curated values, averages, machine-readable tables
- **IVOA, Unified Astronomy Thesaurus** (astronomy): catalogues and keywords, *not yet inference*
- **Closest to home: the H<sub>0</sub> Distance Network** (2025): anchors, indicators and calibration edges, swappable to make variants. A knowledge graph in all but name, but kept inside one covariance matrix

<div class="rule">

Each began with a few groups and one concrete pain, and grew by being useful. None was built by one person.

</div>

<!--
~50 s. Main message, part 3: this is a community effort. Cosmology has the
concrete pain (tensions); it does not have the shared vocabulary.
H0DN (arXiv:2510.23823; H0DN Collaboration incl. Riess, Scolnic, Verde; baseline
H0 = 73.50 ± 0.81): typed nodes (geometric anchors NGC 4258, LMC/SMC, MW
parallaxes; primary indicators Cepheids, TRGB, JAGB, Miras; secondary SNe Ia,
SBF, TF, FP), calibration edges, any indicator can be dropped and rerun. But the
graph lives implicitly in one design matrix; shared anchors and SN samples are
handled by hand. The ontology makes that graph explicit and reusable across
papers (e.g. SH0ES and CCHP share the NGC 4258 anchor). Bridge line: Licia
Verde is on both the "tale of many H0" paper and H0DN.
-->

---

## CosmoOnto today

![bg right:40% contain](img/cosmo-onto-hierarchy.png)

- **Ontology**: ~24 classes, ~18 relations; the inference chain *data → likelihood (explicit or learned) → Boltzmann code → sampler → posterior → constraint → tension*
- Built on **W3C PROV**: an inference *is* a provenance activity, so generic tools understand it
- **Compilation**: 36 published H<sub>0</sub> and w<sub>0</sub>w<sub>a</sub> analyses (8 EDE), 46 constraints, 3,566 triples; each with data products, release, likelihood, ℓ-range, model, priors, codes and the table the number came from
- **Tensions are computed, never typed**: a declared 2σ rule derives *in tension with* (48 pairs today); symmetric, deliberately not transitive
- **Shared observations are explicit**: two Planck products that reuse the same sky are linked by *overlaps observations with*, even when the likelihood names differ
- Consistency checks (SHACL + OWL-RL) run on every change; the graph is consistent after reasoning

<div class="tiny">

<span class="prelim">Status: row-by-row checks against the papers in progress.</span>

</div>

<!--
~60 s. Numbers, not syntax. The "not transitive" line is a nice aside for
cosmologists: A in tension with B and B with C says nothing about A and C;
an earlier, agent-written version of the ontology got this wrong.
-->

---

## Live: ask the graph

![w:1050](img/explorer.png)

<div class="small">

Four moves: (1) SH0ES as reference; (2) drop DESI DR2 BAO; (3) switch reference to Planck; (4) hide rows that share data → **3 independent groups** today. 1D Gaussian, correlations ignored; rows marked * still to verify.

</div>

<!--
~3 min. LIVE in the browser (offline HTML file); this screenshot is the
fallback if the laptop fails, and the recorded video is the second fallback.
Rehearse the four moves. Say what the counter means: groups of analyses that
share no data product. Point out the grey rows: their Nσ double counts.
-->

---

## One comparison, eight answers

![bg right:52% contain](img/spt-desi-consistency.png)

"Is the CMB consistent with DESI BAO in ΛCDM?", asked on Monday with the newest CMB data:

- The answer runs from **2.0σ to 3.7σ** depending on which CMB experiments are combined
- Swapping the lensing reconstruction (MUSE → QE) moves CMB-SPA **2.8σ → 2.1σ**
- The prior on τ moves it by **~0.4σ**
- Pass or fail is set by a **3σ threshold**: itself a choice

<div class="rule">

Each of these is a recorded choice. In the graph they become edges you can follow, not footnotes.

</div>

<div class="tiny">Values as shown in Monday's SPT-3G talk (Camphuis et al., SPT collaboration 2026); to be checked against the paper.</div>

<!--
~60 s. Credit the SPT/IAP speaker by name. This is the room's own result: the
same question has eight answers, and the spread (1.7σ) is larger than the
difference people argue about. Then go to the next slide: this is what the
compilation measures systematically.
-->

---

## Same data, different choice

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

## AI, with the ontology as the contract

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

## Let's build it together

<div class="cols">
<div>

**Starting today**
- An open GitHub organisation: **[org name, to decide]**
- The ontology, the compilation and the explorer, open and versioned
- Issues as the place to argue about terms: *is S<sub>8</sub> one thing? is the CMB?*
- SO LAT will release chains, masks and constraints: shipped as RO-Crates, they enter the graph with no typing

**Three ways to join**
1. Publish your next chains as an **RO-Crate** (input file, chains, masks, README)
2. Check one row of the compilation against your own paper
3. Propose or challenge one term

</div>
<div>

**What it takes**
- About thirty agreed terms
- An export from the samplers' input files at analysis time
- An open, versioned compilation that agents can fill and humans sign

<img src="img/explorer-qr.png" style="width:170px;height:170px;display:block;margin:10px 0;">

santiagocasas.github.io/cosmoonto/H0graph/

</div>
</div>

<!--
~90 s. The call to action. Be concrete: what you want from them this week.
If RedH0T is named as a first home, confirm with the PIs first.
-->

---

## Where this goes

- **Provenance of tensions**: with which release, and by whose threshold, did a discrepancy become a tension?
- **How many tensions are there?** Counted across the literature, experiment vs experiment and observable vs observable
- **Tension as a function of assumptions**: which minimal set of choices has to change for a tension to disappear?
- **Concept paper** (January): why cosmology needs an ontology, and why we should build it together

*What Mathlib is for Lean, a shared ontology can be for cosmology's results: a common library that every new result connects to and is checked against.*

<div class="rule">

Cosmology needs an ontology to handle its corpus. AI makes building it possible. The ontology makes the AI trustworthy. And it only works as a community.

</div>

<div class="small">

santiagocasas.github.io/cosmoonto/H0graph/ · [org link] · Santiago Casas, RWTH Aachen

</div>

<!--
~45 s. The Mathlib line is an analogy, not a claim of proof: OWL checks consistency and classifies; it does not verify that numbers are true. Repeat the four-sentence message. Leave the QR / link slide up for
questions.
-->

---

<!-- _class: part -->

# Backup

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
