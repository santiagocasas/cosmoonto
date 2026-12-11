# W2: find same-data pairs (one variant analysis per output file)

Goal for the talk (TALK.md slides 7 and 8): pairs of analyses that use the same data products
and differ in exactly ONE recorded analysis choice, with the shift in H0 (or w0, wa) that the
choice causes. We have 3 strict pairs and need 10 to 15.

Job item: one paper from `swarm/corpus/` that is already in the compilation, or a candidate paper
listed in `swarm/tasks/W2-candidates.yaml`.

## What to do

1. Read the paper's results tables, robustness / consistency sections and appendices.
2. Find every variant result that keeps the data fixed and changes one choice relative to a row
   already in `kg/constraints/h0_w0wa.yaml` (or relative to the paper's own baseline). Typical
   choices: model (LCDM vs LCDM+sum mnu free vs w0wa), neutrino mass treatment, prior (BBN, theta*,
   SH0ES calibration), likelihood (Plik vs CamSpec vs HiLLiPoP), calibrator subset or anchor,
   statistic (posterior mean vs profile likelihood), SN sample cuts.
3. For each, write one file `swarm/out/W2/<paper-arxiv>__<slug>.yaml` with:
   - `item: new:<slug>`
   - `pair_with: <existing analysis id or the paper's baseline slug>`
   - `differs_in: <one field path>` and `differs_how: "<old> -> <new>"`
   - an `analysis:` block in exactly the schema of `h0_w0wa.yaml` (id, label, probe_class, route,
     source, datasets, model, neutrinos, external_priors, statistic, codes, constraints)
   - `claims:` with a quote for every number and for the choice that differs.
4. If the variant changes two things at once, still record it but set `differs_in: multiple`.

{{RULES}}
