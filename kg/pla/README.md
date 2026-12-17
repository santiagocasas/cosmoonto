# Worked example: the Planck Legacy Archive parameter table

The Planck Legacy Archive (PLA) page
[Cosmological Parameters](https://wiki.cosmos.esa.int/planck-legacy-archive/index.php?title=Cosmological_Parameters)
lists about twenty dataset tags (`plikHM`, `lowE`, `BAO`, `Riess18`, ...) and a grid of MCMC chains
whose names are built from them, for example `base_mnu_plikHM_TTTEEE_lowl_lowE_BAO_post_Pantheon18`.
The table is already a community glossary with a naming convention. This folder turns it into
CosmoOnto data, one rung at a time:

| rung | what it is here | file |
|---|---|---|
| glossary | the 20 tags with the table's own definitions, as SKOS concepts | `pla_2018.yaml` `tags` |
| taxonomy | tags grouped under broader concepts (Planck high-ℓ, BAO, priors, ...) | `pla_2018.yaml` `groups` |
| ontology | each tag mapped to likelihoods or priors, the data products they evaluate, releases, and which products share observations | `pla_2018.yaml` rest |
| convention | the chain-name grammar, parsed into an inference process with a data combination | `build_pla.py` `parse_chain_name` |

```bash
python kg/pla/build_pla.py      # writes pla-2018.ttl and results/shared-data.md
python -m pytest tests/test_pla.py
```

The 20 definitions match [PLA revision 14657](https://wiki.cosmos.esa.int/planck-legacy-archive/index.php?title=Cosmological_Parameters&oldid=14657)
after normalising typography. The component mapping interprets
[the CosmoMC grid](https://github.com/cmbant/CosmoMC/blob/83f00ac4742c7b48563204a22d7a7d3bb597a3e1/python/planck/settings_planck_2018.py)
and its configuration references. These are not verified per-run settings. In particular,
the three `nonclik_v10_7` names come from the script, not files in the pinned `batch3`
directory, and JLA post-processing can use `JLA_marge.ini` rather than `JLA.ini`.

## Explore the published baseline tables

Open [the standalone explorer](results/index.html) locally. Start with **Same data ·
Different models**, then select **Same chain · Different updates** to inspect eight related
tables for the default reference (p. 27). **All 332 analyses** covers pp. 10–341 of the [68% v2 PDF](https://wiki.cosmos.esa.int/planck-legacy-archive/images/4/43/Baseline_params_table_2018_68pc_v2.pdf).
The 16 examples in `pla-2018.ttl` illustrate the grammar. Use `ex:pdfPage` to restrict
`results/baseline.ttl` to the 332 published headings (18 models, 72 primary and 260
post-processed). Parent links are inferred from the headings.

```bash
uv run -q kg/pla/baseline.py
```

This rebuilds the graph and HTML from `analyses.csv` and `results/tables.jsonl.gz`
without a network request for data. The compressed records preserve 31,807 rows,
tokens and coordinates. To refresh, supply `--cache PATH` to a complete directory of
worker tables, optionally adding `--pdf PATH` for missing pages. The build checks
the recorded PDF hash, headings and stage split. The numerical graph uses 27 exact
symbol mappings in `annotations.py` (4,187 intervals and 296 separate one-sided
limits). Unparsed cells remain in the archive.

**Parameters** compares any two pages or shows one profile. Try pp. 26 and 27
(reweighting) versus 92 and 106 (separate fits). Pages 27 and 106 finish with
the same data tags, but only the second varies Σmν. Follow `cosmo:assumesModel`
to `ex:sampledParameter`, `ex:determinedByBBN` or `ex:fixedSetting`
(`ex:parameter` and `ex:baselineValue`). Fixed values are glossary defaults,
not measurements. `ex:reportsDerivedParameter` describes mapped results on
a run. Nuisance labels use boldface and known symbol families in the viewer.
Unknown settings are not evidence of agreement.

**Parameters → Provenance & validation** compares `results/annotations.jsonl.gz` against the table
hashes, row IDs and model basis. Refresh with `--annotations PATH` pointing to a
complete worker cache. AI proposals never determine the plotted values or RDF.
At p. 245 (§14.12), compare the eight sampled cosmological parameters in cells
1.1–1.8 with the six derived tensor summaries in 3.15–3.20 (column.row).
See the glossary on pp. 2–3. In particular `AT` denotes the linear scaled amplitude,
not its logarithm. A correct count alone does not establish a correct mapping.

**Font conflicts** compares sampled/derived proposals with the independent
[GetDist `types.py` rule](https://github.com/cmbant/getdist/blob/adeb561a091af49728ce8279131e493ffd14a3b7/getdist/types.py#L374-L375):
`bold=not param.isDerived`. This is evidence for the convention, not a claim
that this exact commit generated the PDF. Bold includes nuisance parameters.
The test excludes AI nuisance and diagnostic categories. `results/label-fonts.jsonl.gz`
stores label weights and font names by page and cell (first token only for 26
unparsed rows). **Helium example** compares both occurrences of YP on p. 195.
Refresh the evidence and [source figure](../../docs/figures/getdist-types.svg) with:

```bash
uv run -q kg/pla/baseline.py --fonts ../Baseline_params_table_2018_68pc_v2.pdf
uv run -q docs/figures/getdist_fonts.py ../Baseline_params_table_2018_68pc_v2.pdf
```

Run [page27.rq](page27.rq) against `results/baseline.ttl` to match the exact
encoded final components across models. Of 17 matches, four add BAO to a primary
fit already containing lensing. The explorer uses tag equality for this preset.
Neither match establishes identical implicit priors or independent measurements.

## How the tags map

| tag | CosmoOnto class | component(s) | data product | release |
|---|---|---|---|---|
| plikHM | Likelihood | plikHM_TT, plikHM_TTTEEE | plik half-mission spectra | Planck 2018 PR3 |
| CamSpecHM | Likelihood | CamSpecHM_TT, CamSpecHM_TTTEEE | CamSpec half-mission spectra | Planck 2018 PR3 |
| CleanedCamSpecHM | Likelihood | CleanedCamSpecHM_TT | CamSpec cleaned TT | Planck 2018 PR3 |
| lowl | Likelihood | lowl (Commander) | low-ℓ TT | Planck 2018 PR3 |
| lowE | Likelihood | lowE (SimAll) | low-ℓ EE | Planck 2018 PR3 |
| lensing | Likelihood | lensing **or** lensonly, by context | SMICA lensing reconstruction | Planck 2018 PR3 |
| zre6p5, reion | PriorSpecification | prior on z_re | | |
| theta | PriorSpecification | prior on θMC | | |
| lenspriors | PriorSpecification | priors on ns, Ωbh², H0, τ fixed | | |
| DESpriors | PriorSpecification | priors on Ωm, Ωb, H0, As, YP, Σmν | | |
| BAO | Likelihood (three) | BAO_DR12, BAO_MGS, BAO_6DF | three BAO products | BOSS DR12, SDSS DR7, 6dFGS |
| Pantheon18, JLA | Likelihood | one each | SN Ia samples | Pantheon, JLA |
| Riess18 | Likelihood | Riess18 (H0 = 73.45 ± 1.66) | local H0 | Riess et al. 2018a |
| BK15 | Likelihood | BK15 | B-mode spectra | BK15 |
| WMAP | Likelihood | WMAP | WMAP 9-year | WMAP 9-year |
| DES, DESlens, DESwt | Likelihood | one each | 3x2pt, shear, ggl+clustering | DES Y1 |

The spectra tags (TT, TE, EE, TTTEEE) and model tags (base, mnu, nnu, omegak, w, wa, r, nrun,
Alens, yhe) are in two further SKOS schemes. A chain becomes:

```
pla:chain/base_mnu_plikHM_TTTEEE_lowl_lowE_BAO_post_Pantheon18
    a cosmo:InferenceProcess ;
    cosmo:assumesModel        pla:model/base_mnu ;          # hasParameter Σmν
    cosmo:usesDataCombination pla:combination/... .
pla:combination/...  a cosmo:DataCombination ;
    cosmo:hasComponent               plikHM_TTTEEE, lowl, lowE, BAO_DR12, BAO_MGS, BAO_6DF ;
    cosmo:addedByImportanceSampling  Pantheon18 .
```

## New ontology terms (minimal)

`DataCombination`, `hasComponent`, `addedByImportanceSampling`, `appliedByFiltering`, `usesDataCombination`, `priorOn`,
`hasTag` (subproperty of `dcterms:subject`, points at the SKOS tag), `subsetOf` (transitive,
implies `overlapsObservationsWith`) and `spectraSelection`. Shapes in `kg/shapes/pla-shapes.ttl`.

## What encoding the table showed (the gap, concretely)

1. **One tag, two likelihoods.** `lensing` means `lensing.ini` when CMB power spectra are in the
   fit and the CMB-marginalised `lensonly.ini` when they are not. The name alone does not say.
2. **Tags are not versioned.** In the 2015 grid `BAO` was DR11 + 6dF + MGS; in 2018 it is
   DR12 + 6dF + MGS. `plikHM` and `lensing` also changed between releases under the same name.
3. **A tag can be a bundle.** `BAO` is three likelihoods from three surveys and releases.
4. **The table's summary is not the selection.** `plikHM` says 30 ≤ ℓ ≤ 2508, which is the TT
   range; the per-spectrum and per-frequency cuts live in the likelihood files.
5. **Priors and data share one namespace.** `theta`, `lenspriors` and `DESpriors` sit in the
   data part of chain names; `lenspriors` also fixes τ = 0.055.
6. **Reweighting versus filtering.** `_post_` can introduce likelihoods, the `zre6p5`
   cut (CosmoMC keeps `zrei >= 6.5`), or both. The cut is not another observation.
7. **Shared data is nowhere in the table.** plik, CamSpec and cleaned CamSpec use the same
   half-mission maps; DESlens and DESwt are subsets of DES and share source galaxies; Pantheon
   contains most of JLA; BK15 uses Planck and WMAP maps. See `results/shared-data.md`.
8. **Correlation without shared observations has no term yet.** Planck and WMAP see the same
   CMB sky; Planck lensing and DES see the same large-scale structure. `overlapsObservationsWith`
   correctly does not link them, and CosmoOnto has nothing else to say about them yet.

Open items for the author: confirm the overlap judgements in `overlap_groups`, decide on the
`not_asserted` pairs (Riess18 vs Pantheon in particular), and decide whether item 8 needs a term.
