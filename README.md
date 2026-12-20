# lincior.github.io

Personal website and CV of Riccardo Lincetto, served at <https://www.lincior.com> by GitHub Pages.

## Single source of truth

All CV content lives in [`_data/curriculum-vitae.json`](_data/curriculum-vitae.json), in the [JSON Resume](https://jsonresume.org/schema/) format (v1.0.0).
Edit that file only; everything else is generated from it:

- `index.md` renders the home page from `site.data["curriculum-vitae"]` (Liquid template, built by GitHub Pages).
- `assets/curriculum-vitae.json.liquid` publishes the same data at `/assets/curriculum-vitae.json`.
- `curriculum-vitae.html` renders a print-ready, ATS-friendly page at `/curriculum-vitae/`. The `Build curriculum vitae PDF` workflow turns it into `assets/curriculum-vitae.pdf` and commits it whenever `_data/curriculum-vitae.json` changes on `main`.

`education[].thesis` is an extra field (the schema allows extra fields there).

## Local preview

Open the folder in the dev container (`.devcontainer/`), which runs `bundle exec jekyll serve` on port 4000.

## Reading log

`/reads/` (`reads.html`) lists papers from one Zotero collection (or tag), with your Zotero notes as the takeaway and your Zotero tags as topics.
The `Sync reading log from Zotero` workflow runs weekly at midnight between Sunday and Monday, Milan time (and on demand from the Actions tab). It calls the [Zotero Web API](https://www.zotero.org/support/dev/web_api/v3/start) through `scripts/zotero-reading-log.py`, writes `_data/reading-log.json` and commits it when it changed. Only the chosen collection or tag is read, so the rest of the library stays private. The home page links the reading log once it has at least one entry.

Setup, once:

1. In Zotero, make a collection such as `Reading log` and put the papers you want public in it. Child notes on those items are published as your takeaway, so keep private notes elsewhere, or set `ZOTERO_NOTE_TAG` to publish only notes with that tag. Sync Zotero so the items reach zotero.org.
2. At <https://www.zotero.org/settings/keys>, note "Your user ID" and create a key with read-only library access ("Allow library access", nothing else).
3. In the repo, Settings › Secrets and variables › Actions:
   - Secret `ZOTERO_API_KEY`: the key.
   - Variable `ZOTERO_USER_ID`: the numeric user ID.
   - Variable `ZOTERO_COLLECTION`: the collection name (or its 8-character key). Leave it unset to use a tag instead, set by `ZOTERO_TAG` (default `reading-log`).
   - Optional variables: `ZOTERO_NOTE_TAG`, and `ZOTERO_LIBRARY_TYPE=groups` for a group library.
4. Run the workflow once from the Actions tab.

The workflow is skipped while `ZOTERO_USER_ID` is unset. Both your own tags and automatic ones (the subject tags imported from arXiv or publishers) are shown; only the selection tag itself is left out.
