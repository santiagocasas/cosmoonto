# Working with the RO-Crate

How to check, open, edit and fill the research object in this repository.
Written 16 Nov 2026 against NovaCrate v1.14.2 and RO-Crate 1.2.

The whole repository is the crate: `ro-crate-metadata.json` at the top level
describes the files next to it. Nothing has to be installed to open it.

## What was tested, and where

Tested on 16 Nov 2026 in a Linux sandbox, not on your machine:

| Check | Result |
|---|---|
| `scripts/check_crate.py` | 0 errors, 17 warnings (all about placeholder payloads) |
| Load with `ro-crate-py` | loads, 53 entities |
| NovaCrate built from source, crate imported as zip | imports; entity list, entity editor and graph view all work |
| NovaCrate validation | not conclusive: the sandbox could not reach schema.org, so every type was reported as "missing schema" |
| `rocrate-validator` | not run: the sandbox could not reach w3id.org |

The two inconclusive rows need a machine with normal internet access. Steps 2
and 3 below are those two checks.

## 1. Check the crate offline (10 seconds)

```bash
python scripts/check_crate.py
```

It reports files that are listed but missing, files that exist as entities
but are not in `hasPart`, dangling `@id` references, undeclared prefixes, size
mismatches, and payloads that are still placeholders. Exit code 1 on errors.

Run it after every edit of `ro-crate-metadata.json`.

## 2. Open it in NovaCrate (no installation)

NovaCrate is a web application. The hosted instance keeps the crate in the
browser's private storage; nothing is uploaded to a server.

1. Make a zip of the committed files:
   ```bash
   python scripts/check_crate.py --zip /tmp/cosmoonto-crate.zip
   ```
   This uses `git archive`, so it contains tracked files at `HEAD` only.
   Commit first if you changed the crate. On Windows with WSL, the file is
   reachable from the browser under `\\wsl$\<distro>\tmp\`.
2. Open <https://novacrate.datamanager.kit.edu/editor>.
3. Close the tour, choose **Import RO-Crate**, and select the zip.
4. You should see the root entity, 20 contextual entities and 32 data
   entities. The left rail switches between entities, files, graph, the raw
   JSON and the context.
5. The counter at the top right is the number of validation issues. Open it
   and note what it says on your machine; see the table above for why the
   sandbox result is not usable.

The alternative entry, **Start with data**, opens a local folder directly. It
needs a Chromium-based browser. Use the zip import if in doubt.

### Getting edits back into the repository

Edits made in NovaCrate live in the browser, not in the repository.

1. In NovaCrate: **Crate → Export**, as zip or as the metadata file alone.
2. Replace `ro-crate-metadata.json` in the repository with the exported one.
3. `git diff ro-crate-metadata.json` and read the diff. NovaCrate may reorder
   keys or normalise the context. The repository rule is to keep the JSON-LD
   context inline (see `AGENTS.md`); if the export replaced it, restore the
   `@context` block from git.
4. `python scripts/check_crate.py`, then commit.

For small changes, editing the JSON by hand and re-importing is faster and
gives cleaner diffs.

## 3. Validate against the specification

```bash
pip install roc-validator
rocrate-validator validate -l required .
rocrate-validator validate -l recommended .
```

Run at `required` first. The crate declares RO-Crate 1.2, which the validator
selects automatically. It needs network access to w3id.org on first use.

## 4. Running NovaCrate yourself (optional)

Only needed offline, or to pin a version for the talk demo.

**Docker**, the project's own compose file:

```yaml
services:
  novacrate:
    image: "ghcr.io/kit-data-manager/novacrate:1"
    ports:
      - "3000:3000"
```

`docker compose up`, then open <http://localhost:3000/editor>. Not tested here.

**From source** (tested here, with two caveats):

```bash
git clone https://github.com/kit-data-manager/NovaCrate
cd NovaCrate
npm install
npm run build
npm run serve        # http://localhost:3000
```

- `package.json` asks for Node 24 or 26. It built with Node 22 when the engine
  check was relaxed (`npm ci --engine-strict=false`), but use 24 if you can.
- The deployment page says `npm run start`; that script does not exist in
  v1.14.2. The command is `npm run serve`.
- The build downloads two fonts from Google Fonts and fails without internet
  access.

## 5. From demo crate to a real one

The crate is structurally sound, but its scientific content is a placeholder.
`check_crate.py` lists the seven files concerned: two FITS summaries, three
configuration files, the chain file and the posterior summary are each under
200 bytes, and three of them declare a `contentSize` that does not match.

To replace them with the weak-lensing and 21cm run:

1. **Copy the real files in under the same names**, or under new names. If
   the names change, change the `@id` of the entity, the matching `hasPart`
   entry, and every reference to it (the `object` and `result` lists of
   `#joint-lss-inference-run`, `usesPrior`, `summarisedBy`).
2. **For each file entity, update** `description` (remove "dummy"),
   `encodingFormat`, and `contentSize` (in bytes; `stat -c %s <file>`).
   Adding `sha256` is recommended for the data and chain files.
3. **Update the run itself**, `#joint-lss-inference-run`: `startTime`,
   `endTime`, the real sampler and theory-code entities with `version`, and
   `agent` (you, with ORCID).
4. **Update the three constraint entities** (`#constraint-omega-m-demo` and
   its siblings) with the values from the real posterior summary, or generate
   them from it.
5. **Large files.** Chains of more than a few tens of MB should not go into
   git. Deposit them (Zenodo) and describe them as a remote data entity: use
   the download URL as `@id` and keep `contentSize` and `sha256`. A crate may
   reference remote files; `check_crate.py` skips them.
6. **Root entity.** The name still says "CosmoOnto v0.2" while the ontology
   is v0.3; update `name`, `datePublished`, and add `author`.
7. Run `python scripts/check_crate.py` until it prints no warnings, then
   repeat steps 2 and 3.

## Rules that already apply (from `AGENTS.md`)

- A file added to the crate needs both a `hasPart` entry and an entity.
- Relative `@id` paths exactly as in the repository, never absolute paths.
- Keep the JSON-LD context inline.
- New relation terms go into the inline context, `ontology/cosmo-context.jsonld`
  and `ontology/cosmo-onto.ttl` together.

A repository file that is not listed in the crate is allowed by the
specification. The planning and talk notes under `docs/` are deliberately not
listed.
