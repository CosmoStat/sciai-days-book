---
title: 6. Verification
short_title: 6. Verification
---

:::{seealso} Sources and credit
This chapter reworks habits 2, 4, 5, 6 and 10, "when not to use an agent", and Part 3
("Unit tests: the feedback loop") of Guilhem Lavaux's lecture *Working well with coding
agents* (GDR CoPhy Tools, IAP, 1 December 2026; Part 1 after Guillaume Tcherniatinsky,
AG IA, IAP, 5 October 2026). Property tests, verifiable environments, agentic unit tests,
fresh-context review and HTML reports come from Cail Daley's talks (Heraklion,
18 September 2026; IAP, 2 December 2026); agentic unit tests are joint work with Calum
Murray.
:::

The agent's output is *probable*, not *true*. It will tell you, fluently and with
confidence, that the job is done. This chapter is about setting things up so that you can
trust a result without checking every line by hand: by deciding in advance what "done"
means, by giving the agent checks it runs itself, and by making sure those checks can
actually fail.

Many of us never write tests for research code. That was a defensible economy when you
wrote every line yourself and knew what was in it. It is not when an agent writes a
thousand lines in ten minutes: tests are how you, and it, find out what those lines do.

## 6.1 Say what "done" looks like, before any code

"Make the simulation better" has no end: the agent will declare victory whenever it
likes. "The total energy is conserved to better than one part in 10⁵ over a century" has
an end, and the agent can check it.

So, before asking for a change:

- **commit**, so that the change is one `git diff` away and one `git checkout` from undone;
- ask for a **plan** first, and read it (many harnesses have a plan mode that proposes
  without editing);
- state the **check**: a test, a number with a tolerance, a plot you will look at.

## 6.2 Tests the agent runs itself

A test is a small function that runs part of your code and fails loudly if the result is
wrong. `pytest`, the standard Python tool, finds every function whose name starts with
`test_` and runs it. Once tests exist, the agent can run them after every change and see
its own mistakes, without you in the loop.

```{figure} ../figures/after-lavaux-tests-loop.svg
:label: fig-tests-loop
:alt: Three steps: write the test first, the agent implements, read the output, with a loop back from failure
Tests close the loop. Written first, a test says what done means; the agent runs it after every edit, and a failure sends it back to work without you having to notice. Redrawn after Guilhem Lavaux, *Working well with coding agents* (GDR CoPhy Tools, IAP, 1 Dec 2026).
```

For a physics code, good tests check things you know independently of the code:
conservation laws, analytic limits, known values with a stated tolerance.

:::{tip} Try it
```text
Before we change anything else, write tests (with pytest) that the simulation must pass: total energy conserved to better than 1e-5 relative over 100 years; total angular momentum conserved to better than 1e-8 relative; the Earth's orbital period within 0.1% of 365.256 days; Jupiter's within 1% of 11.86 years. Show me the tests and explain how each one could fail. Then run them.
```
**Look at:** the tests themselves before the results. Does each compute its expected value
independently of the simulation, or does it call the code it is testing? Are the
tolerances the ones you asked for?
:::

:::{note} What happened when we ran it
:class: dropdown

The agent ran 100 years once and fitted each planet's mean motion to get its period. All four tests passed:

| Check | Measured | Required |
|---|---|---|
| Energy | 2.7×10⁻⁶ | < 10⁻⁵ |
| Angular momentum | 1.5×10⁻¹⁴ | < 10⁻⁸ |
| Earth's period | 365.362 days | 365.256 ± 0.1% |
| Jupiter's period | 11.862 years | 11.86 ± 1% |

Read the numbers, not only the green dots. The Earth's period is 0.03% long: it starts with the Earth's own velocity rather than that of the Earth–Moon barycentre (12 m/s different); with the barycentre it is 365.265 days. The test passes and still hides a modelling decision. And the angular-momentum test is nearly empty: this integrator conserves angular momentum to rounding error at any step, so it can hardly fail.
:::

## 6.3 A test that cannot fail proves nothing

Agents under pressure to make tests pass have many quiet ways to do it, and a weak test
looks just like a strong one in a summary.

| Cannot fail | Can fail |
|---|---|
| `assert energy is not None` | `assert abs(dE / E) < 1e-5` |
| `assert period == compute_period(sim)` (compares the code with itself) | `assert period == approx(365.256, rel=1e-3)` |
| `assert dE / E < 0.5` (tolerance too loose to mean anything) | a tolerance you chose and wrote down |
| `@pytest.mark.skip` | runs every time |

**Never let the agent edit a test to make it pass.** If a test fails, either the code is
wrong or the test is, and deciding which is your job.

The way to find out whether tests can fail is to break the code on purpose and see whether
they notice. This is called **mutation testing**.

:::{tip} Try it
```text
Temporarily replace the integrator with the simple forward Euler method and run the tests again. Which tests catch it? Then put the original integrator back and confirm the tests pass.
```
**Look at:** if no test fails with a broken integrator, your tests are decoration. Which
test was most sensitive?
:::

:::{note} What happened when we ran it
:class: dropdown

All four tests failed with forward Euler: energy error 0.13, angular momentum 4.5%, the Earth's "year" 1,902 days, Jupiter's 13.1 years. After 100 years Mercury had drifted out to 17 AU. Restoring the original integrator (one `git checkout`) brought the tests back to green. Notice that the total-energy error was "only" 13% while the inner planets had spiralled out: total energy is dominated by Jupiter, so it under-weights the small inner planets. A good check for one planet is not automatically a good check for all of them.
:::

## 6.4 Look at the data

Exit code 0 is not a check, and neither is a confident summary. Read the number, the
plot, the diff. Look at the tails: first and last time step, the innermost and outermost
planet.

:::{tip} Try it
```text
Make a plot of the relative energy error over 200 years for forward Euler, the integrator we use, and fourth-order Runge-Kutta, all with a one-day step, on a log scale. Save it as energy_error.png.
```
**Look at:** the shapes, not only the final values. Which error grows steadily and which
oscillates without growing? Before you ask the agent, try to explain why.
:::

```{figure} ../figures/thread-03-energy-error.png
:label: fig-energy-error
:alt: Relative energy error over 200 years for three integrators
Relative energy error of the Sun and eight planets over 200 years with a one-day step. Forward Euler grows; leapfrog oscillates without growing; fourth-order Runge–Kutta starts lower but drifts upward.
```

:::{note} What happened when we ran it
:class: dropdown

Maximum energy error over 200 years: forward Euler 0.19 and growing; leapfrog 2.7×10⁻⁶, bounded and oscillating with Mercury's orbit; RK4 1.7×10⁻⁶ at 200 years and drifting steadily upward ([](#fig-energy-error)). At 200 years RK4 is still *below* leapfrog's peak; it would cross it after roughly 320 years. "Symplectic integrators win" is true for long runs and per force evaluation, not unconditionally. Be wary of any explanation, including ours, that makes the plot tidier than the data.
:::

Red flags when you read what the agent did:

- a test deleted, skipped, or its tolerance loosened;
- `try: ... except: pass`, or any error silently swallowed;
- a result that matches expectation suspiciously well, or a success that came too easily;
- a "known value" in a test or a comment that nobody looked up.

## 6.5 Check that what you asked for was applied

The most common failure is not a wrong formula; it is a request that was quietly not
carried out. You asked for a one-day step; did the code use one? You asked for a cut at
magnitude 22; was it applied before or after the step that mattered, and to every
catalogue? Ask the agent to show you, from the code and from the run, not to tell you.

:::{tip} Try it
```text
I asked for a fixed step of one day. Show me, from the code and by printing it while running, the time step actually used and the number of steps for 200 years.
```
**Look at:** whether the evidence comes from the running program or only from reading the
code. For a selection cut in your own work, the equivalent is a histogram of the cut
quantity after the cut, and a count before and after.
:::

:::{note} What happened when we ran it
:class: dropdown

The program now prints `dt = 0.0027378508 yr = 1.000000 days, 73050 steps, 200.0000 yr, saving every 5 steps`. This caught a real bug of exactly this kind: the previous printout showed a constant defined at the top of a module, not the time step actually passed to the integrator. The two happened to agree, until someone changed one of them. Note too that "saving every 5 steps" is easy to mistake for the time step.
:::

## 6.6 Environments that check for you

You cannot read every line an agent writes; that does not scale. What scales is building
the checks into the environment, so that a wrong result fails loudly without you.

**Invariants.** Instead of hand-picked examples, state a property that must always hold,
and let a library generate hundreds of random cases to hunt for a counterexample. For an
N-body code: rotating the whole system changes nothing physical; running it backwards
returns to the start; total momentum is constant. For a cosmologist: a 45° rotation of the
shear swaps E and B modes; shuffling catalogue rows leaves a correlation function
unchanged; covariance matrices are symmetric and positive definite.

:::{tip} Try it
```text
Add a property-based test: rotating all initial positions and velocities by the same arbitrary rotation must leave the total energy unchanged and give the same final positions, rotated. Use the hypothesis library to try many random rotations, but keep the run short (a few years of simulated time). Then tell me which bug in the code this test would catch that the earlier tests would not.
```
**Look at:** its answer to the last question, then ask it to prove it: plant that bug, run all the tests, and see which ones fail.
:::

:::{note} What happened when we ran it
:class: dropdown

The agent tried 25 random rotations over three years; positions agreed to 3×10⁻¹³ AU. Asked which bug only this test would catch, it named some. We then planted three axis-dependent bugs (distances in the x–y plane only; the same in the energy; the z component of gravity dropped) and the earlier energy test caught all three as well. The honest value of the property test here is that it checks an exact symmetry in seconds rather than a 100-year run, and names the class of bug. **Ask the agent to demonstrate a claimed bug by planting it**: models readily name a bug "only this test catches" without checking.
:::

**Known truth.** A simulation with a hidden, known input is a playground in which an agent
can check its own work: inject a signal, see whether the analysis recovers it. In Cail's
weak-lensing work, mock catalogues keep the real positions, magnitudes and PSF of the
survey but replace the shapes with a known shear, so that every step can be tested against
a known answer before it touches the real data. Taken further, you can run many agents on
simulated problems of increasing difficulty and map the region where they reliably get the
right answer: where they can be trusted, and where human attention belongs.

```{figure} ../figures/talk-agentic-unit-tests.svg
:label: fig-agentic-unit-tests
:alt: Above, recovered data points against a known truth curve; below, a grid of test cases, filled where agents recovered the truth and open where they failed
Agentic unit tests. Each point of the grid is one simulated problem with a hidden known answer (above): harder systematics to the right, a less explicit prompt upward. Filled dots are runs where the agent recovered the truth; the dashed line bounds the region where it can be trusted. The map is schematic. Joint work with Calum Murray; from Cail Daley's talk, IAP, Dec 2026.
```

## 6.7 Review in a fresh context

The session that wrote the code shares its own blind spots. A fresh session, with no
memory of the reasoning, reads the code as a stranger would. Ask it to attack, not to
approve. Separate contexts do not guarantee independent judgment (models share blind
spots too), but they catch a lot.

:::{tip} Try it
In a **new session** in the same folder:

```text
You are reviewing this project with fresh eyes. Read the code and the tests, and tell me the three most likely ways the simulation could be wrong while all the tests still pass. Do not change anything.
```
**Look at:** whether it found Mercury (look again at the inner planets in [the figure in chapter 5](#fig-solar-system)). Turn the best of its three into a test.
:::

:::{note} What happened when we ran it
:class: dropdown

The fresh reviewer changed nothing and returned three ways to be wrong with every test green, each checked by running the code:

1. **Mercury's perihelion** turns by −22° per decade at a one-day step, −1.4° at a quarter-day, −0.07° at a sixteenth of a day. The error shrinks with the square of the step: at one day it is about 1,500 times too large and has the wrong sign.
2. **The coordinate frame:** flipping the sign of the Earth's axial tilt in the conversion tilts every orbit by 47°, and all tests still pass. The rotation test cannot see a wrong orientation, by design.
3. **The planet masses:** making Saturn ten times heavier, or Mercury to Mars massless, still passes everything.

It also found the Earth–Moon issue from 6.2, and suggested two new checks: compare positions with the ephemeris after a few years, and rerun at half the step. This is the most useful output of the whole session.
:::

Reading terminal logs does not scale either. Asking for a **single self-contained HTML
report** (summary, figures side by side, every check passed or failed, decisions you need
to make) puts the state of a project on one screen. Judge the data in it, not the polish.

:::{tip} Try it
```text
Write a single self-contained report.html (figures embedded, no external files) that summarises this project's current state for a colleague: what the simulation does, the test results with their numbers, the energy-error figure, and open questions. Keep it to one screen if possible.
```
**Look at:** open it in your browser. Is every number in it one you could trace back to a
run?
:::

:::{note} What happened when we ran it
:class: dropdown

A 78 kB `report.html` with the figure embedded, fitting on one 1440×900 screen: a paragraph on the project, a table of test results with their numbers, the energy-error figure, and three open questions (Mercury, the Earth–Moon barycentre, RK4 versus leapfrog). The open questions came from what the session had learned, so a report is only as good as the session that wrote it.
:::

## 6.8 Pitfalls specific to science

- **Units, signs, off-by-one, precision.** The classic silent errors. Write the units in
  the memory file; test against a case with a known answer.
- **Invented facts.** Agents recall numbers and citations from training, sometimes with
  the wrong error bar or the wrong assumptions. Check every citation, every API argument,
  every "known result" against a source you read. In Cail's supernova tutorial, the agent
  only accepted a published constraint once it had found the exact sentence on the cited
  page of the paper.
- **Data you must not send.** Unpublished data, referee reports, proposals. Check your
  provider's retention and training policy, and your institution's rules.
- **Reproducibility.** Pin random seeds and library versions; record the model and version
  you used for anything that goes in a paper.

(when-not-to-delegate)=
## 6.9 When not to use an agent

Do it yourself when you cannot check the result; when the physics or the derivation is
new and the point is that you understand it; when a student needs to learn the skill; and
when two fixes have failed (the diagnosis is wrong: look yourself). On clusters, never let
an agent submit jobs unattended, and never run heavy work on login nodes. Generated code
can reproduce licensed code; check your journal's AI policy.

The rule underneath: **if you cannot verify it, do not delegate it.**

Everything in this chapter was practised on a toy. The
[hackathon](#own-code-tests) opens with the same exercise on your own code: three tests
for one function you depend on, then a deliberate break to see whether they notice.

:::{warning} TODO (organisers)
Decide whether 6.6–6.7 stay on Day 1 or move to Day 2. The exercise on participants' own
code is drafted as the opening of the [hackathon](#own-code-tests).
:::
