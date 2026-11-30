# Personal Website & Research Notes

Source repository for my personal academic website and research notes: **[mateoroinard.fr](https://mateoroinard.fr)**.

Built with [Quarto](https://quarto.org/) in an editorial style inspired by [Distill.pub](https://distill.pub/), featuring interactive Observable JS (OJS) visualizations backed by pre-computed numerical results, KaTeX math rendering, and margin annotations.

## Repository Structure

```text
.
├── _quarto.yml          # Global site configuration (navbar, footer, grid, KaTeX)
├── styles.css           # Custom styling and OJS interactive components
├── index.qmd            # Home page (bio, publications, experience, education)
├── blog.qmd             # Research Notes listing
├── assets/
│   ├── img/             # Profile picture and favicon
│   └── pdf/             # CV and technical PDF notes
├── posts/
│   ├── _metadata.yml    # Shared post settings (margin captions, citations, TOC)
│   ├── 01-attention-specialization-statics/
│   └── 02-attention-specialization-dmft/
└── .github/workflows/
    └── publish.yml      # Automatic build & deployment to GitHub Pages
```

## Local Build

Requires [Quarto](https://quarto.org/docs/get-started/).

```bash
# Live local preview
quarto preview

# Full static build (outputs to _site/)
quarto render

```

The site is automatically built and deployed to GitHub Pages via GitHub Actions on every push to `main`.

## Authoring Notes

Internal conventions for adding new posts, exporting SVG figures, and reusing OJS interactive components are documented in [`AUTHORING.md`](AUTHORING.md).

## License

* **Content** (text, research notes, figures, and PDFs): © 2026 Matéo Roinard-Chauvet. All rights reserved.
* **Website source code** (`_quarto.yml`, `styles.css`, and layout templates): MIT License.

