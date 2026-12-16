# W1: verify one analysis of the H0 / w0-wa compilation against its paper

Job item: one `analysis_id` from `kg/constraints/h0_w0wa.yaml`.
Paper text: `swarm/corpus/<source.arxiv>/text.txt` (fetched for the version in `source.version`).
Write: `swarm/out/W1/<analysis_id>.yaml`.

## What to check

For the analysis entry (it is copied into your job file):

1. Every number in `constraints`: value, err_plus, err_minus, and the confidence level. Prefer the
   paper's main results table over the abstract; if they differ in digits, report the table and
   say so in `note`.
2. Every item in `to_verify`. Each becomes one or more claims, using the field path it is about
   (`neutrinos.sum_mnu`, `codes.sampler`, `codes.boltzmann`, `codes.likelihood`, `datasets`,
   `external_priors`, `statistic`, `model`).
3. `statistic`: is the quoted number a posterior mean, median, best fit / MAP, or profile
   likelihood maximum? Quote the sentence that says so.
4. `datasets`: list exactly the data combination the number belongs to, as the paper names it.

For each field also give `agrees_with_yaml: true|false`.

{{RULES}}
