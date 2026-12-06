# Münster talk, 10 Dec 2026

*Small agents, traceable science: from everyday workflows to an ontology of cosmology*

Two versions of the same deck, same content and speaker notes:

| Version | Files | Use |
|---|---|---|
| Marp | `slides.md` (source), `slides.pdf`, `slides.html` | `npx @marp-team/marp-cli slides.md --pdf --allow-local-files --html` |
| SlideHouse / Slides.com | `slides_muenster-2026-12-10/` | open with `slidehouse --decks-dir talks/muenster-2026-12-10`, or copy the folder into your SlidesCom decks dir |

The SlideHouse deck is generated from `slides.md`:

```bash
python build_slidehouse.py --runtime /path/to/slidehouse/examples/slides_demo   # first time: copies lib/
CHROME_PATH=/path/to/chrome python layout_pass.py                               # measures and stacks blocks, rebuilds
```

Every title, text column, image and caption is its own `.sl-block`, so it can
be moved, edited and copied between decks in SlideHouse. Speaker notes are in
`<aside class="notes">` (press `S` in the presenter).

**Once you start editing in SlideHouse, the HTML is the source.** Re-running
the build overwrites `index.html` (SlideHouse keeps the previous file in
`.slidehouse-backups/`).

`slides_muenster-2026-12-10/lib/` is the reveal.js / Slides.com offline runtime
copied from the SlideHouse example deck; see SlideHouse's
`THIRD_PARTY_NOTICES.md` for its licences.
