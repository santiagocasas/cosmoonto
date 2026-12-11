## Rules (all workstreams)

1. Never write a number you did not read in `swarm/corpus/<arxiv>/text.txt`. Not from memory, not from another paper.
2. Every claim has `source.arxiv`, `source.version`, `loc` and a verbatim `quote` (copied from text.txt, LaTeX as it is, at most 300 characters) that contains the value.
3. If the paper does not state something, write `value: null` and `note: "not stated"`. That is a good result, not a failure.
4. Write exactly one file, the one named in your job. Touch nothing else.
5. Output YAML only, in the format of `swarm/README.md` ("Output format"). No prose outside the file.
6. Write every `quote` in single quotes ('...', doubling any ' inside) or as a `|-` block. Never in double quotes: LaTeX backslashes break double-quoted YAML.
7. When unsure which table row or data combination is meant, give your best reading with `confidence: low` and say why in `note`.
