# lincior.github.io

Personal website and CV of Riccardo Lincetto, served at <https://www.lincior.com> by GitHub Pages.

## Single source of truth

All CV content lives in [`_data/curriculum-vitae.json`](_data/curriculum-vitae.json), in the [JSON Resume](https://jsonresume.org/schema/) format (v1.0.0).
Edit that file only; everything else is generated from it:

- `index.md` renders the home page from `site.data["curriculum-vitae"]` (Liquid template, built by GitHub Pages).
- `assets/curriculum-vitae.json.liquid` publishes the same data at `/assets/curriculum-vitae.json`.
- `resume.html` renders a print-ready, ATS-friendly page at `/resume/`. The `Build resume PDF` workflow turns it into `assets/resume.pdf` and commits it whenever `_data/curriculum-vitae.json` changes on `main`.

`education[].thesis` is an extra field (the schema allows extra fields there).

## Local preview

Open the folder in the dev container (`.devcontainer/`), which runs `bundle exec jekyll serve` on port 4000.
