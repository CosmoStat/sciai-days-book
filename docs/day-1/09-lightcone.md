---
title: 9. Lightcone
short_title: 9. Lightcone
---

:::{seealso} Sources and credit
Cail Daley's talks (Heraklion, 18 September 2026; IAP, 2 December 2026) include
Lightcone Research tutorials; see [Source talks](../sources/index.md).
:::

:::{warning} TODO (organisers): placeholder
Cail leads this session. Its content, length and format are not yet decided.
:::

What the source talks contain, as raw material for this session:

**The problem.** Agents make iteration fast, and fast iteration without records produces
chaos: a hundred files from twenty experiments, notebooks called `final2.ipynb`, chains
nobody can trace back to the choices that made them. After [chapter 8](08-new-physics.md)
you have a small version of this already: several variants of the solar system, each run
with different physics and parameters.

**The idea.** Bind every result to what produced it: its inputs (with hashes), the
scientific decisions, the code commit and the recipe. Lightcone Research is an open project
(based at CNRS AISSAI and BIDS, UC Berkeley; Cail is a core member) that does this with two
parts: ASTRA, a specification of an analysis's inputs, decisions and outputs, and the
Lightcone stack (the `lc` command line, a Studio viewer, and agent skills) that runs it
with whichever coding agent you use.

**The tutorials in the source talks.**

- *Dark energy from 580 supernovae.* From an empty folder, a coding agent specifies and
  runs a flat ΛCDM fit to the Union2.1 compilation (Suzuki et al. 2012), checks the result
  against the published constraint by finding the exact quote in the paper, discovers that
  its error bar is two to three times too small because it used statistical errors only,
  and fixes it with the full systematic covariance, reproducing the published
  Ω<sub>Λ</sub> = 0.705 ± 0.04.
- *UNIONS-3500 B-modes.* A published weak-lensing paper opened in Lightcone Studio, where
  each figure links to the decisions behind it, and a decision (the PSF-leakage correction,
  the catalogue version) can be flipped and the figure rebuilt.

**A possible bridge from the solar system.** Express the solar system project's choices
(integrator, time step, halo density, black-hole parameters) as explicit decisions, so
that every figure in chapter 8 records exactly which universe it came from.

:::{warning} TODO (organisers)
Whether the session uses the solar system, the supernova tutorial, or both; the Lightcone
and ASTRA versions to pin; an offline fallback in case the Wi-Fi struggles.
:::
