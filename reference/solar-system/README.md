# Solar system: reference end state

The Day 1 project as a coding agent (Claude Opus) built it from the book's prompts, one commit per prompt, on 8 December 2026. Use it as a pick-up point for anyone who falls behind, and to check that the prompts still work.

- `uv venv && uv pip install -r requirements.txt`, then `uv run pytest` (5 tests, a few seconds).
- `two_body.py` (chapter 2), `run_solar_system.py` (chapter 5), `energy_error.py` (chapter 6), `dark_matter.py` and `black_hole.py` (chapter 8) each write a `.npz` of their run and a plot.
- `make_figures.py <this folder> <output folder>` renders the book's figures from those `.npz` files.
- `HANDOFF.md` is the snapshot written at the end of chapter 5, before the tests existed.
