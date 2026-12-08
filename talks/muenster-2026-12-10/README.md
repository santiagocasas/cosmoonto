# Münster talk, 10 Dec 2026

*Small agents, traceable science: from everyday workflows to an ontology of cosmology*

**Source of truth: `slides_muenster-2026-12-10/index.html` (SlideHouse).**
Edit it in SlideHouse or by hand, commit between editing sessions, and export
the PDF from SlideHouse.

```bash
slidehouse --decks-dir talks/muenster-2026-12-10
```

Every title, text column, image and caption is its own `.sl-block` on a
1280x720 canvas, so it can be moved, edited and copied between decks. Speaker
notes are in `<aside class="notes">` (press `S` in the presenter).

## Archived: Marp version and one-time import

| Files | Status |
|---|---|
| `slides.md`, `slides.html`, `slides.pdf` | Marp version as of commit `ee7b2b0`. **Frozen**: not updated with later HTML edits. |
| `build_slidehouse.py`, `layout_pass.py`, `fit.json` | One-time import that generated the SlideHouse deck from `slides.md`. **Do not run**: it overwrites `index.html` and discards every edit made since. |

For the record, the import was run as:

```bash
python build_slidehouse.py --runtime /path/to/slidehouse/examples/slides_demo   # first time: copies lib/
CHROME_PATH=/path/to/chrome python layout_pass.py                               # measures and stacks blocks, rebuilds
```

`slides_muenster-2026-12-10/lib/` is the reveal.js / Slides.com offline runtime
copied from the SlideHouse example deck; see SlideHouse's
`THIRD_PARTY_NOTICES.md` for its licences.
