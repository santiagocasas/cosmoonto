# Reading priorities for the CosmoGold talk (18 Dec 2026)

Ordered by what the talk and the compilation need, not by importance to the field.
Time estimates assume targeted reading of the named sections, not the whole paper.

arXiv ids marked (*) were recalled from memory and not checked in this session.
Check them before citing.

## Tier 1: needed to stand behind the demo (about 8 h)

These are the sources of the rows in `kg/constraints/h0_w0wa.yaml`. The goal is
to clear the `to_verify` lists and to know each analysis well enough to answer
"what exactly did they assume?" from the floor.

1. **DESI DR2 Results II**, arXiv:2503.14738. Sections on external data, the
   BBN and theta* priors, Table V, and the dark energy section. Note the
   w0, wa prior ranges and how the significance is computed (Delta chi2_MAP,
   not a posterior statistic). This is the hub of the graph.
2. **DES-SN5YR recalibration (Dovekie)**, arXiv:2511.07517. Table 1 lists what
   changed between two analyses of the same supernovae. It is the cleanest
   published example of "analysis choices move the tension", and it changes
   four things at once (calibration, SALT model, CMB data, sampler).
3. **DES dynamical dark energy, all probes**, arXiv:2605.27221 (id taken from a
   DES talk slide, check it), with **DES Y6 3x2pt**, arXiv:2601.14559. The
   no-CMB and no-SN combinations are natural filters for the live query.
4. **ACT DR6**: LCDM parameters arXiv:2503.14452 and extended models
   arXiv:2503.14454. From the second, only the early dark energy and
   dark energy sections, plus Appendix G on DESI DR2. Same data, different
   model: a pair of rows that differ in one field.
5. **SPT-3G D1**, arXiv:2506.20707. Section on the combination with ACT and
   Planck, and on consistency with DESI. Note the value change between v1
   and the published version.
6. **CCHP status report**, arXiv:2408.06153, and **SH0ES 2022**,
   arXiv:2112.04510 (only the anchors and the variants table). Needed to fill
   the `ladder` fields. You know H0DN (arXiv:2510.23823) already; check only
   which upstream data it shares with these two.

## Tier 2: framing for cosmologists (about 5 h)

7. **Verde, Schöneberg, Gil-Marín, "A tale of many H0"**, arXiv:2311.13305.
   Its four families of H0 determinations are close to a ready-made class
   hierarchy; compare with `route` and `probe_class` in the YAML. Also the
   natural bridge to RedH0T.
8. **Schöneberg et al., "The H0 Olympics"**, arXiv:2107.10291. Sections on the
   three tension metrics (Gaussian tension, Q_DMAP, Delta AIC) and on why one
   fixed data compilation is needed to compare models. That argument is your
   talk's argument, made by hand.
9. **CosmoVerse White Paper**, arXiv:2504.01669. Do not read it. Use the H0
   whisker plot and its table as the checklist for which rows are missing.
10. **Bernal et al.**, arXiv:2102.05066. "It is an Omega_m problem too":
    motivates storing more than one parameter per analysis.
11. The CosmoGold talks that touch the same issue (Balkenhol on profile
    likelihoods, Bonici on posterior-predictive tension, Lesgourgues on model
    comparison, the w0wa prior talk in your own session). Read the abstracts
    and the latest paper of each, so you can refer to them by name.

## Tier 3: tension statistics, for the TensionMethod class (about 3 h)

12. **Handley and Lemos**, suspiciousness, arXiv:1902.04029 (*).
13. **Raveri and Hu**, concordance and discordance, arXiv:1806.04649 (*);
    **Raveri and Doux**, non-Gaussian parameter shifts, arXiv:2105.03324 (*).
14. **Lemos et al. (DES)**, assessing tension metrics, arXiv:2012.09554 (*).
    Best single overview; its table of metrics is a candidate vocabulary.
15. **Herold, Ferreira, Komatsu**, profile likelihood for early dark energy,
    arXiv:2112.12140 (*). Why `statistic` must be a field.
16. **Efstathiou**, evolving dark energy or supernova systematics,
    arXiv:2408.07175 (*). The critique that led to the recalibration in item 2.

## Tier 4: the semantic-web side, for the paper more than the talk (about 3 h)

17. **Wilkinson et al. 2016**, the FAIR principles (Scientific Data).
18. **Soiland-Reyes et al. 2022**, RO-Crate (Data Science).
19. **PROV-O** W3C recommendation, the starting-point terms only; **IVOA
    Provenance Data Model** for what astronomy already standardised.
20. **HEPData** (Maguire et al. 2017, arXiv:1704.05473 (*)) and the PDG review
    methodology section: the precedent you will be asked about.
21. **Cobaya** (Torrado and Lewis, arXiv:2005.05290 (*)): its YAML input is
    already a near-complete description of an analysis, which answers
    "where would the metadata come from?".

## What to skip for now

Structural-realism literature, BFO/DOLCE alignment, SHACL, and anything on
S8: none of it is needed before 18 December.
