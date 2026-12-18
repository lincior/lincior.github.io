# lincior.github.io

Personal website and CV of Riccardo Lincetto, served at <https://www.lincior.com> by GitHub Pages.

## Single source of truth

All CV content lives in [`_data/cv.json`](_data/cv.json), in the [JSON Resume](https://jsonresume.org/schema/) format (v1.0.0).
Edit that file only; everything else is generated from it:

- `index.md` renders the home page from `site.data.cv` (Liquid template, built by GitHub Pages).
- `assets/curriculum-vitae.json` publishes the same data at `/assets/curriculum-vitae.json`.

`education[].thesis` is an extra field (the schema allows extra fields there).

## Local preview

Open the folder in the dev container (`.devcontainer/`), which runs `bundle exec jekyll serve` on port 4000.
