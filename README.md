# DAp SciAI Days

Materials for **DAp SciAI Days — From Scratch to Research Tools**, a two-day beginner-friendly workshop on AI coding agents for research, CEA DAp, 22–23 February 2027.

The participant-facing material is a web book in [`docs/`](docs/): one Markdown file per chapter, with a sidebar grouped into Day 1, Day 2 and Source talks. It is projected at the front and followed on each participant's laptop. Day 1 threads one worked example through every chapter: a solar system N-body simulation built from scratch with a coding agent, then verified and extended with new physics.

Organisers: Emma Ayçoberry, Ivan, Calum Murray, Cail Daley.

## The book

Built with [MyST Markdown](https://mystmd.org) (`mystmd`, book theme): plain Markdown that anyone can edit, a chapter sidebar, copy buttons on code blocks, tabs, cards, figures and admonitions, and a static site from one command.

```bash
npm install -g mystmd      # once; needs Node.js 18 or later
cd docs
myst start                 # live preview at http://localhost:3000
myst build --html          # static site in docs/_build/html
```

- The chapter order and sidebar groups are the `toc` in [`docs/myst.yml`](docs/myst.yml).
- Styling is [`docs/style.css`](docs/style.css). Figures are in `docs/figures/`.
- [`.github/workflows/pages.yml`](.github/workflows/pages.yml) builds the book on every push to `main` and deploys it to GitHub Pages. It needs Pages switched on in the repository settings (Source: GitHub Actions).

### Writing conventions

- Every Day 1 block ends in a **Try it** box holding a prompt in a ```` ```text ```` code block (it gets a copy button), followed by one or two lines starting **Look at:**. Prompts are harness-agnostic: they should work in Claude Code, Codex, OpenCode, Pi or Copilot.

  ````markdown
  :::{tip} Try it
  ```text
  The prompt participants copy.
  ```
  **Look at:** what to notice in the answer.
  :::
  ````

- Open decisions and missing content are `:::{warning} TODO (organisers)` boxes, visible on the page. Search for `TODO (organisers)` to find them all.
- `:::{note} What happened when we ran it` boxes (collapsed, `:class: dropdown`) record what came back when the prompt was run while writing the book; `reference/solar-system/` is the project those runs produced.
- Chapters drawing on the source talks credit them in a `:::{seealso} Sources and credit` box at the top. Reused or redrawn slides and figures carry a credit to their author in the caption.
- Line drawings are SVG on a transparent ground, drawn for a light page; `style.css` inverts them (hues kept) in the dark theme. `scripts/deck_svg.py` turns a schematic from Cail Daley's house-style decks into such an SVG, `scripts/lavaux_figures.py` draws the diagrams redrawn after Guilhem Lavaux's lecture, and `scripts/metr_figure.py` draws the capability trend from METR's data (`uv run scripts/<name>.py`).

## Planning

The organisers' plan and meeting notes are in the private repository [CosmoStat/sciai-days](https://github.com/CosmoStat/sciai-days).
