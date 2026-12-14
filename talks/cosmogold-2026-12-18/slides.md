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

## A corpus nobody can read any more

- Thousands of cosmology papers a year; each result is a **number plus its assumptions**
- The assumptions live in prose: model, data release, likelihood version, priors, scale cuts, sampler, quoted statistic
- Chains and likelihoods sit in tarballs, README files and supplementary tables
- Meta-analyses (whisker plots, tension tables) are rebuilt **by hand**, every time

<div class="rule">

Same symbol, different objects: a distance-ladder H<sub>0</sub> is an expansion rate at z ≈ 0; a CMB H<sub>0</sub> is a parameter of flat ΛCDM fitted at z ≈ 1100. We put both on one plot and quote "5σ".

</div>

<div class="small">

The field already knows there are many H<sub>0</sub> (Verde, Schöneberg & Gil-Marín, "A tale of many H<sub>0</sub>"). What is missing is a form a machine can use.

</div>

<!--
~70 s. Do not define ontology yet. Make them feel the problem: they have all
built a whisker plot by hand from Table 3 of twenty papers.
-->

---

## Monday, in this room

| What we saw on Monday | What a machine would need to know |
|---|---|
| Σm<sub>ν</sub> from DESI DR2 + CMB with CamSpec PR4, Plik PR3 or HiLLiPoP PR4, and "it hinges on τ" | which **likelihood** and which **τ** each bound used |
| The H<sub>0</sub> tension "appears with the first Planck release, in 2013" | which **data release** each point came from |
| Planck, ACT and SPT "agree within 1.1σ", then are combined | which results **share data**, so they are not counted twice |
| DESI vs CMB in r<sub>d</sub>h–Ω<sub>m</sub> (2.0σ, 1.6σ), then w<sub>0</sub>w<sub>a</sub> at 2.8σ, Σm<sub>ν,eff</sub> < 0 | how one discrepancy **propagates** when the model is extended |
| S<sub>8</sub>: 3 CMB predictions vs 12 low-z results, "2–3σ low" | each row's **scale cuts, priors, method**: today a whisker plot built by hand |
| A decade of implicit-likelihood inference | inference **without an explicit likelihood** must still be described |

<div class="rule">

Every one of these is a comparison across papers. None of them can be re-checked by a machine today.

</div>

<!--
~60 s. Point at Monday's speakers by name if appropriate. Each row is a tension
or a comparison the audience already accepted; the right column is the slot the
ontology adds. The last row is a promise: CosmoOnto's inference chain must cover
simulation-based / implicit-likelihood inference, not only Gaussian likelihoods.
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

## CosmoOnto today

![bg right:40% contain](img/cosmo-onto-hierarchy.png)

- **Ontology**: ~24 classes, ~18 relations; the inference chain *data → likelihood (explicit or learned) → Boltzmann code → sampler → posterior → constraint → tension*
- Built on **W3C PROV**: an inference *is* a provenance activity, so generic tools understand it
- **Compilation**: 29 published H<sub>0</sub> and w<sub>0</sub>w<sub>a</sub> analyses, each with data products, model, priors, codes, and the table or equation the number came from
- **Tensions are computed, never typed**: a declared 2σ rule derives *in tension with* from the stored constraints; symmetric, deliberately not transitive
- Consistency checks (SHACL + OWL-RL) run on every change

<div class="tiny">

<span class="prelim">Status [fill on 15 Dec]: N of 29 rows verified against the papers.</span>

</div>

<!--
~60 s. Numbers, not syntax. The "not transitive" line is a nice aside for
cosmologists: A in tension with B and B with C says nothing about A and C;
an earlier, agent-written version of the ontology got this wrong.
-->

---

## One published result, unfolded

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

## Other fields built this as a community

- **Gene Ontology** (biology, 1998): three model-organism databases agreed on terms; systematic comparison of gene function became possible
- **CF conventions** (climate): the shared metadata under every model intercomparison (CMIP)
- **PDG and HEPData** (particle physics): curated values, averages, machine-readable tables
- **IVOA, Unified Astronomy Thesaurus** (astronomy): catalogues and keywords, *not yet inference*

<div class="rule">

Each began with a few groups and one concrete pain, and grew by being useful. None was built by one person.

</div>

<!--
~50 s. Main message, part 3: this is a community effort. Cosmology has the
concrete pain (tensions); it does not have the shared vocabulary.
-->

---

## Let's build it together

<div class="cols">
<div>

**Starting today**
- An open GitHub organisation: **[org name, to decide]**
- The ontology, the compilation and the explorer, open and versioned
- Issues as the place to argue about terms: *is S<sub>8</sub> one thing?*

**Three ways to join**
1. Send the input file of your last analysis (Cobaya, MontePython, CosmoSIS)
2. Check one row of the compilation against your own paper
3. Propose or challenge one term

</div>
<div>

**What it takes**
- About thirty agreed terms
- An export from the samplers' input files at analysis time
- An open, versioned compilation that agents can fill and humans sign

[QR code to the repository]

</div>
</div>

<!--
~90 s. The call to action. Be concrete: what you want from them this week.
If RedH0T is named as a first home, confirm with the PIs first.
-->

---

## Where this goes

- **Tension as a function of assumptions**: which minimal set of choices has to change for a tension to disappear?
- **Agents that propose or check analyses** need exactly this layer to compare like with like
- **Paper**: arXiv in January, built from the same compilation

<div class="rule">

Cosmology needs an ontology to handle its corpus. AI makes building it possible. The ontology makes the AI trustworthy. And it only works as a community.

</div>

<div class="small">

github.com/santiagocasas/cosmoonto · [org link] · Santiago Casas, RWTH Aachen

</div>

<!--
~45 s. Repeat the four-sentence message. Leave the QR / link slide up for
questions.
-->

---

<!-- _class: part -->

# Backup

---

## Backup: thirty results

![bg right:58% contain](img/kg-h0-w0wa.png)

- Boxes: analyses, coloured by assumed model
- Grey words: data products, larger = reused more
- **12 of 29 analyses use DESI DR2 BAO**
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

## Backup: one result as a research object

![w:900](img/novacrate-walk-1-constraint.png)

<div class="small">

The same constraint packaged as an RO-Crate: input file, chains and README in one package a machine can read. This is what a pipeline would export so the compilation does not have to be typed by hand.

</div>
