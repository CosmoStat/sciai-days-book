---
title: 9. Lightcone
short_title: 9. Lightcone
---

:::{seealso} Sources and credit
This session is led by Cail Daley. It reworks the Lightcone part of his talks (Heraklion,
18 September 2026; IAP, 2 December 2026; see [Source talks](../sources/index.md)): "with
great output comes great chaos", and the two hands-on tutorials, *dark energy from 580
supernovae* and *UNIONS-3500 B-modes*. The supernova tutorial follows the one in the
[ASTRA documentation](https://astra-spec.org/).
:::

:::{warning} TODO (organisers)
Cail leads this session; its length, place in the day and format are still to be agreed.
**Proposed:** the last session of Day 1, about 45 minutes, hands-on: the supernova
tutorial from an empty folder (9.3–9.6), then the UNIONS-3500 B-mode paper as a finished
example (9.7), pinned to `lightcone-cli` 0.5.1, with the kit in 9.8 as the offline
fallback.
:::

You end the day with more results than you started with. After
[chapter 8](08-new-physics.md) your folder holds a solar system with and without a halo,
with and without a passing black hole, at more than one time step, and the figures from
each. Which figure came from which run? Which time step made the plot you liked? Agents
make iteration fast, and fast iteration without records produces chaos: a hundred files
from twenty experiments, notebooks called `final_final.ipynb`, chains nobody can trace
back to the choices that made them.

```{figure} ../figures/talk-provenance-chaos.svg
:label: fig-provenance-chaos
:alt: A cannon firing scripts, notebooks, plots and chains; beside it, inputs, decisions and recipe bound to a committed output
Left: agents make iteration fast, and fast iteration without records scatters files whose origins nobody remembers. Right: what Lightcone binds together for every result: its inputs with their hashes, the scientific decisions, and the recipe and code commit that made it. From Cail Daley's talk, IAP, Dec 2026.
```

This session is hands-on, and about binding every result to what
produced it: its **inputs**, the scientific **decisions** behind it, and the **recipe**
that turned one into the other. You do it on a real measurement, from an empty folder:
dark energy from 580 supernovae, checked against the published value. Then you look at a
finished paper built the same way.

## 9.1 Lightcone Research

[Lightcone Research](https://www.lightconeresearch.org/) is an open ecosystem for
reproducible, composable, verifiable science, based at CNRS AISSAI and BIDS, UC Berkeley
(Cail is a core member). It has two parts:

- **[ASTRA](https://astra-spec.org/)**, a specification and validator: one file,
  `astra.yaml`, records an analysis's inputs, its outputs, the recipe that makes each
  output, and the decisions they depend on, with the alternatives that were considered.
- **The Lightcone stack**, which runs that specification with whichever agent you bring:
  the `lc` command line, Lightcone Studio and Lightcone Lab for reading the result, and
  agent skills that teach your agent the format.

ASTRA specifies the analysis; the agent implements it. You say what you want in a few
sentences, the agent writes the specification, and a hook validates the file each time
the agent saves it. `lc` then runs each recipe in a sandbox and commits each output to
git with a record of how it was made.

A decision, in ASTRA's sense, is anything that could defensibly have been different: the
covariance you used, a scale cut, a catalogue version. Writing it down, with its options
and the reason for the one you chose, is what turns "a number" into "a number you can put
beside someone else's".

## 9.2 Install (before the session)

Install this before the workshop or during a break, not at the start of the session:
`lightcone-cli` brings about a hundred Python packages with it, and the lab network can be
slow. You need
[`uv`](https://docs.astral.sh/uv/) (0.7 or later), `git`, and `jq` (the plugin's hooks use
it: `brew install jq` on a Mac, `apt install jq` on Debian or Ubuntu).

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh    # only if you have no uv
uv tool install lightcone-cli==0.5.1
lc --version                                       # lc, version 0.5.1
```

Then give your agent the Lightcone plugin, which bundles the ASTRA skill and its hooks:

::::{tab-set}
:::{tab-item} Claude Code
```bash
claude plugin marketplace add LightconeResearch/agent-skills
claude plugin install lightcone@lightcone-research
```
:::
:::{tab-item} Codex
```bash
codex plugin marketplace add LightconeResearch/agent-skills
codex plugin add lightcone@lightcone-research
```
:::
:::{tab-item} OpenCode and others
```bash
npx -y skills add LightconeResearch/agent-skills --skill astra --skill lightcone -a opencode -y
```
For any other harness, start your agent and ask it to set up Lightcone by following the
[Quick Start](https://docs.lightconeresearch.org/quickstart), adapting the plugin step to
itself. Agents do this well.
:::
::::

Start a fresh agent session after installing, so that it loads the plugin. Then make an
empty folder for the analysis, beside your solar system rather than inside it, and start
your agent there:

```bash
mkdir sn-cosmology && cd sn-cosmology
```

## 9.3 Specify and run a flat ΛCDM fit

Type Ia supernovae are standardisable candles: their brightness gives a distance, their
spectrum a redshift, and the distance–redshift relation depends on the expansion history.
The Union2.1 compilation (Suzuki et al. 2012) holds 580 of them, from z = 0.015 to 1.414.
Fitting a flat ΛCDM model to it, with Ω<sub>Λ</sub> as the only free parameter, is a
one-dimensional least-squares fit: small enough to run in seconds, real enough to go
wrong in an interesting way.

:::{tip} Try it
```text
Start a new Lightcone analysis fitting a flat LCDM model to the Union2.1 supernova compilation to recover Omega_Lambda, holding H0 = 70 km/s/Mpc as given in the file's header.
Download the data into data/:
  https://supernova.lbl.gov/Union/figures/SCPUnion2.1_mu_vs_z.txt
Use numpy, scipy (scipy.integrate.quad for the luminosity distance), and matplotlib. Produce two outputs in astra.yaml:
1. best_fit (metric, format: json): Omega_Lambda, its 1-sigma uncertainty from delta-chi2 = 1, chi2, dof
2. hubble_diagram (figure, format: png): distance modulus against redshift with the best-fit LCDM and Einstein-de Sitter curves, plus a residuals panel
Don't add any decisions yet. As you add each element of astra.yaml, explain it to me in a sentence. Then run both outputs locally and report the fitted Omega_Lambda.
```
**Look at:** `astra.yaml`: the inputs, the two outputs, and the recipe (the exact command)
that makes each. Then run `lc status` in another terminal: every output is listed with the
git commit that made it.
:::

:::{note} What happened when we ran it
:class: dropdown

The agent ran `lc init` (a uv environment, a git repository, a results folder), wrote
`astra.yaml`, added numpy, scipy and matplotlib, started a local cluster with
`lc compute launch --wait`, and made both outputs into `results/baseline/`, each in its own
commit. One number came back: **Ω<sub>Λ</sub> = 0.722 ± 0.013**, with
χ²/dof = 562.2/579 = 0.97.

Why scipy rather than astropy: a five-line luminosity distance with `scipy.integrate.quad`
agrees with astropy's `FlatLambdaCDM` to seven digits and installs in under a second,
which matters when thirty laptops share one network. If your agent marginalised over the
absolute magnitude instead of fixing H<sub>0</sub>, it gets 0.722 ± 0.019: the same central
value with a wider error bar. Keep that in mind for 9.5.
:::

## 9.4 Check it against the paper

Is the result consistent with the paper that published these supernovae? Agents, like
graduate students, sometimes remember papers saying things they do not say: the right
number with the wrong error bar, or the right error bar under different assumptions. So
the agent does not recall the published value; it quotes it, and ASTRA checks the quote.

:::{tip} Try it
```text
The paper that published this catalogue is Suzuki et al. 2012, arXiv:1105.3470 (DOI: 10.48550/arXiv.1105.3470).
Cache the paper with astra paper add, find their supernova-only, flat-LCDM constraint on Omega_Lambda (including systematics), record it in astra.yaml as a prior insight with the exact quote and page number, validate the evidence with astra validate --verify-evidence, and compare our constraint with theirs.
```
**Look at:** the quote and its page, and the line saying the evidence was verified. Then
the two error bars, side by side.
:::

:::{note} What happened when we ran it
:class: dropdown

The agent cached the PDF and recorded a *prior insight*: a claim with evidence, the
evidence being an exact quote with a location.

```yaml
prior_insights:
  suzuki_2012_result:
    claim: "Suzuki et al. (2012) constrain Omega_Lambda = 0.705 (+0.040, -0.043) in a flat Universe from SNe Ia alone including systematics."
    evidence:
      - doi: "10.48550/arXiv.1105.3470"
        quote:
          exact: "In a flat Universe, SNe Ia alone constrain the dark-energy density, ΩΛ, to be ΩΛ = 0.705+0.040−0.043 including systematics"
        location:
          value: "page=17"
```

`astra validate --verify-evidence` searches the cached PDF for that exact text and reports
`Evidence (prior_insights): 1/1 verified`. The central values agree. The error bars do
not: ours is **three times tighter**, on the same 580 supernovae, with the same model.
Something is missing, and it errs in the direction that should worry you: we are *too*
confident.
:::

## 9.5 Diagnose, and record the decision

Same data, same model, a third of the error bar. The Union2.1 release comes with two
covariance matrices, one with systematic errors and one without. Which one was our fit
using?

:::{tip} Try it
```text
Let's find out why our error bars are 3x tighter than Suzuki et al. (2012). Download both Union2.1 covariance matrices into data/:
  https://supernova.lbl.gov/Union/figures/SCPUnion2.1_covmat_nosys.txt
  https://supernova.lbl.gov/Union/figures/SCPUnion2.1_covmat_sys.txt
Check which covariance matrix's diagonal matches the data table's error column. Then add a `covariance` decision to astra.yaml with options `stat_only` and `full` (default `full`), define two universes (`baseline` and `stat_only`), run both locally, and print a comparison table.
```
**Look at:** the decision in `astra.yaml`: its options, its default, and the rationale the
agent wrote for it. Then the comparison table. Does the result now agree with the paper?
:::

A *universe* is one choice of option for every decision; `lc` makes each universe's
outputs side by side, under `results/baseline/` and `results/stat_only/`.

With the full covariance the fit gives 0.714 ± 0.030 against the published
0.705 (+0.040, −0.043): close, but not the same. One more prompt:

:::{tip} Try it
```text
We're at 0.714 +/- 0.030 vs Suzuki et al.'s 0.705 (+0.040, -0.043). What do you think accounts for the remaining gap? Test it, and add a decision if needed.
```
**Look at:** whether the agent tests its explanation by running it, or only proposes one.
:::

:::{note} What happened when we ran it
:class: dropdown

The data table's error column matches the square root of the diagonal of the
*no-systematics* covariance to one part in 10¹²: the fit in 9.3 was statistical only, and
everything the systematic covariance knows was sitting in a file nobody had opened.

| Analysis | Ω<sub>Λ</sub> | χ²/dof |
|---|---|---|
| Statistical only (`stat_only`, H<sub>0</sub> fixed) | 0.722 ± 0.013 | 562.2/579 |
| Statistical + systematic (`full`, H<sub>0</sub> fixed) | 0.714 ± 0.030 | 545.2/579 |
| Statistical + systematic, marginalised over the zero point ΔM | **0.705 ± 0.041** | 545.1/578 |
| Suzuki et al. (2012), page 17 | 0.705 (+0.040, −0.043) | |

The systematic covariance widens the error bar by a factor of 2.3. The remaining gap is a
second, hidden decision: whether the magnitude zero point (equivalently H<sub>0</sub>) is
held fixed or marginalised over. Marginalising it analytically reproduces the published
constraint to three significant figures: their data, their systematics, their method.

Notice what each decision did to the central value: almost nothing. Ranked by its effect
on the best fit, the covariance choice looks irrelevant. It is the difference between a
number that *resembles* theirs and a number you can *put beside* theirs. Science is made
of thousands of such choices, almost none of them written down.
:::

```{figure} ../figures/talk-union21-hubble.png
:label: fig-union21-hubble
:alt: Distance modulus against redshift for 580 supernovae, with the best-fit flat ΛCDM curve and an Einstein–de Sitter curve, and residuals below
The 580 Union2.1 supernovae with the full covariance: the best-fit flat ΛCDM model (Ω<sub>Λ</sub> = 0.714 ± 0.030, H<sub>0</sub> fixed) and, dashed, a universe without dark energy. The two curves part beyond a redshift of a few tenths, where distant supernovae are fainter than a matter-only universe allows. Below: residuals from the fit. From Cail Daley's talk, IAP, Dec 2026.
```

## 9.6 Back to the solar system

Your solar system is full of decisions too: the integrator, the time step, the ephemeris
and its frame, whether the Earth starts at its own velocity or at the Earth–Moon
barycentre, what goes into a dark matter halo. [Chapter 6](06-verification.md) found that
some of them change the answer while every test stays green.

:::{tip} Try it
In your `solar-system` folder:

```text
Without changing any code, read this project and list the choices in it that could defensibly have been different: for each, the option we used, the alternatives, and where in the code it is set. Then sketch, in a new file astra-sketch.yaml, the inputs, outputs and decisions an ASTRA specification of this project would have. Mark which choices you think are scientific decisions and which are just the parameters of the scenario we were exploring.
```
**Look at:** where it draws the line. Is the halo density a decision, or the experiment
itself? Is the one-day time step a decision, after what you saw of Mercury in 6.7?
Deciding what counts as a decision is itself a scientific judgment, and ASTRA makes you
make it.
:::

## 9.7 A finished example: the UNIONS-3500 B-mode paper

*UNIONS-3500 Weak Lensing: II. B-mode validation for cosmic shear* (Daley et al. 2026,
A&A, accepted; [arXiv:2604.03227](https://arxiv.org/abs/2604.03227)) is one of the first
observational cosmology analyses conceived and executed end to end with agents, and the
first to be published in ASTRA's format. It is the same idea at the scale of a paper:
nested sub-analyses, hundreds of outputs, and decisions such as the catalogue version, the
blinding, the PSF-leakage correction and the binning, each beside the results it produces.

Open it in your browser; there is nothing to install:

- **[Lightcone Studio](https://cailmdaley.github.io/unions-bmodes-mystra/studio/)**: the
  analysis decisions beside the figures they produce, with each figure's lineage,
  provenance, data and bibliography a click away.
- **[Interactive report](https://cailmdaley.github.io/unions-bmodes-mystra/report/)**: the
  accepted paper with its numbers bound to the analysis, and a *Provenance* control on
  each figure that traces the choices behind it.

:::{tip} Try it
Open the Studio, pick one figure in the paper, and follow it back: which decisions does it
depend on, which inputs, and which commit made it? Then find the same figure in the
report and open its provenance.

**Look at:** how long it takes you to answer "which catalogue made this figure?" here,
compared with your own last paper.
:::

:::{note} Going further: flip a decision on your laptop
:class: dropdown

The [repository](https://github.com/cailmdaley/unions-bmodes-mystra) ships the
end-of-chain measurements and covariances for every catalogue and PSF-leakage variant, so
a decision can be changed and a figure remade on a laptop in under a minute, without the
shear catalogues or a cluster. Its README gives the setup; it pins the `lightcone-cli`
commit that produced the recorded results (installing it replaces the 0.5.1 you installed
above). Then start your agent in the clone and ask, for example:

```text
Switch fiducial_catalog to initial, remake the pure E/B data vector figure (significance.pure_eb_data_vector_figure) in a new universe, and summarise how the B-mode PTEs change.
```

```text
Turn off the PSF leakage correction (leakage_correction=uncorrected), remake the harmonic-space C_ell data vector figure (significance.cl_data_vector_figure) in a new universe, and compare the full-range and fiducial B-mode PTEs with the baseline.
```

When this was run live at IAP: with the initial catalogue, the PTE of ξ<sub>−</sub><sup>B</sup>
over the adopted scales dropped from 0.019 to 0.001 (it fails the null test that the
paper's catalogue passes). Without the leakage correction, the full-range
C<sub>ℓ</sub><sup>BB</sup> PTE dropped from 0.136 to 0.077 while the fiducial scale cut
held (0.299 to 0.292). Asking for something that cannot run on a laptop ("switch to
Blind B") made the agent read the project's instructions and decline. Run
`lc compute down local` when you are done.
:::

## 9.8 If the network or your API key fails

The supernova analysis is small enough to run without an agent. The kit
[`union21-lightcone.zip`](../files/union21-lightcone.zip) holds the finished
specification of 9.5 (the data, both covariance matrices, the `covariance` decision, the
prior insight from Suzuki et al., two universes) and the two scripts its recipes call. It
needs `lc` installed (9.2) and no model.

```bash
unzip union21-lightcone.zip && cd union21-lightcone
tar xzf data/union21_covmats.tar.gz -C data/
git init
lc init
uv add numpy scipy matplotlib
git add -A && git commit -m "Union2.1 kit"
lc compute launch --wait
lc materialize local baseline/best_fit baseline/hubble_diagram stat_only/best_fit stat_only/hubble_diagram
lc status
lc compute down local
```

The fits take about ten seconds and give Ω<sub>Λ</sub> = 0.714 ± 0.030 in
`results/baseline/best_fit.json` and 0.722 ± 0.013 in `results/stat_only/best_fit.json`
(H<sub>0</sub> fixed, the first two rows of the table in 9.5). Read `astra.yaml`, then
`git log`: each output has its own commit, recording the command that made it.

## Where to go next

- [astra-spec.org](https://astra-spec.org/): the format reference, the schema, and a
  getting-started guide.
- [docs.lightconeresearch.org](https://docs.lightconeresearch.org/quickstart): the
  Quick Start, *Your first analysis*, running recipes on an HPC cluster, and
  [Lightcone Lab](https://docs.lightconeresearch.org/lightcone-lab/getting-started), which
  shows a project's results, decisions and cited papers inside JupyterLab.
- Three more decisions are sitting in the supernova analysis: the optimiser, the redshift
  range, and whether to fix w = −1 or fit it. Each is one more option, one more recipe
  argument, and one more reason written down.

Tomorrow's [hackathon](../day-2/hackathon.md) is a good place to try this on your own
work: an analysis you already have, specified after the fact, is often the quickest way
to find the decisions you never wrote down.
