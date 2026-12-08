---
title: 8. New physics
short_title: 8. New physics
---

You now have a solar system you have reasons to trust: it conserves energy and angular
momentum to known precision, it reproduces the planets' periods, its tests can fail, and
a skill re-runs all of that on demand. That is the point of the last three chapters: a
verified base is what makes open-ended exploration safe. Now break the physics on purpose.

This chapter is deliberately open. The two prompts below are examples; the real exercise
is to invent your own extension, predict what it will do, and find out. In a group, try
different extensions and compare, or run the same one in different harnesses. It is also a
rehearsal for the [hackathon](../day-2/hackathon.md), where you do the same on your own
research.

:::{warning} TODO (organisers)
How long this chapter runs, and whether it is done in groups. **Proposed:** about 45
minutes, in groups of two or three. The organiser who proposed the solar system thread
used it for a bachelor thesis; their experience of which extensions work well in a short
session would check the split in 8.3 between what fits in the session and what takes
longer.
:::

Before each extension: **commit**, and **predict** in a sentence what you expect to see.
After it: **run the checks**. New physics should change the orbits, not break the
conservation laws that still apply.

## 8.1 A dark matter halo

A smooth halo of constant density adds a force that grows linearly with distance from the
Sun. It barely touches Mercury and matters most for the outer planets. Its main effect on
a bound orbit is to make the ellipse turn slowly: the orbit **precesses**.

:::{tip} Try it
```text
Add an optional extra force from a smooth dark matter halo of constant density rho centred on the Sun (inside a uniform sphere the extra acceleration is -(4/3) pi G rho r). Run the full system for 200 years with rho = 0 and with a rho large enough that Neptune's orbit visibly precesses, and plot Neptune's orbit for both. Tell me what rho you used and how it compares with the real local dark matter density.
```
**Look at:** predict first: does the halo make Neptune's year longer or shorter? Then
compare the density the agent needed with the real one. What would it take to detect the
real halo with planetary orbits?
:::

```{figure} ../figures/thread-04-dark-matter.png
:label: fig-dark-matter
:alt: Neptune's orbit with and without a dense dark matter halo
Neptune over 200 years without a halo (grey) and inside a constant-density halo of 10⁻⁵ solar masses per AU³, some 10¹² times denser than the real one: the orbit becomes a rosette whose perihelion turns backwards.
```

:::{note} What happened when we ran it
:class: dropdown

The agent added the halo as one more plug-in force and used ρ = 10⁻⁵ solar masses per AU³: about 8×10¹² times the local dark matter density (0.011 solar masses per pc³), or a whole solar mass of dark matter inside Neptune's orbit. Neptune then traces a rosette, its distance from the Sun ranging from 16 to 30 AU, and its perihelion turns by about −100° per orbit ([](#fig-dark-matter)). At ρ = 10⁻⁶ the turn is about −39° per orbit, barely visible in 200 years. The precession runs *backwards*, as for any mass spread out around the Sun. The real halo is about twelve orders of magnitude too weak to see this way.
:::

## 8.2 A black hole passes through

:::{tip} Try it
```text
Add an optional passing black hole of 10 solar masses, coming in at 20 km/s on a path aimed to miss the Sun by 100 AU, with the near pass about 100 years into a 300-year run (it should feel the planets and the planets should feel it). Plot the outer planets' orbits with and without it, report the actual closest approach, and print how each planet's semi-major axis and eccentricity changed.
```
**Look at:** predict first: which planet suffers most, and why? Does the total energy of
the planets stay constant now? Should it? What about the energy of planets plus black
hole?
:::

```{figure} ../figures/thread-05-black-hole.png
:label: fig-black-hole
:alt: The outer planets' orbits with and without a passing black hole
A 10-solar-mass black hole aimed 100 AU from the Sun passes 82 AU away after 98 years. Grey: the same 300 years without it. Neptune's orbit goes from nearly circular to an eccentricity of 0.16.
```

:::{note} What happened when we ran it
:class: dropdown

Our first version of this prompt asked for a straight path with a closest approach of 50 AU. That is inconsistent: at 20 km/s a 10-solar-mass black hole is strongly deflected (20 km/s is about the escape speed of the pair at 50 AU), so a path *aimed* at 50 AU actually came within 32 AU, and it was destructive (Neptune thrown to a = 82 AU, e = 0.69; Uranus looped round the black hole). Aimed at 100 AU, the real closest approach was 82 AU at year 98 ([](#fig-black-hole)):

| | a before | a after | e before | e after |
|---|---|---|---|---|
| Neptune | 30.08 AU | 31.73 AU | 0.009 | 0.160 |
| Uranus | 19.17 AU | 18.90 AU | 0.046 | 0.056 |
| Saturn | 9.53 AU | 9.52 AU | 0.055 | 0.058 |

Jupiter was unchanged. A good agent tells you when what you asked for is physically inconsistent; check whether yours did.
:::

## 8.3 Your own extension

Pick one, or invent your own. The best extensions for a short session show their effect
within a few hundred years of simulated time and come with a number you can check.

**Fits in the session:**

- Make the Sun lose mass, as it will on the red-giant branch, and watch the orbits widen.
  For slow mass loss, a·M stays constant: a check with a known answer.
- Add Pluto and watch its 3:2 resonance with Neptune keep the two apart, even though
  Pluto's orbit crosses Neptune's.
- Replace the fixed-step integrator with an adaptive one and compare cost and accuracy,
  with Mercury's orbit as the test.
- Add the leading general-relativistic correction and measure Mercury's perihelion
  precession (about 43 arcseconds per century). Use the Sun and Mercury alone, so that GR
  is the only source of precession, and remember from [6.7](06-verification.md) what a
  one-day step does to Mercury: how small a step do you need?

**Takes longer** (the effects build up over millions of years, so save them for the
hackathon or for home):

- A few hundred test particles in the asteroid belt, and the Kirkwood gaps.
- A stellar companion on a wide orbit, and Kozai–Lidov oscillations in a planet's
  eccentricity.
- The Galactic tide, or a passing molecular cloud.

:::{tip} Try it
```text
I want to add [your idea] to the simulation. Before writing any code: explain the physics in a paragraph, propose how to implement it in this code, say what you expect to see, and propose one test that would tell us the implementation is right. Wait for my go-ahead.
```
**Look at:** the proposed test. Is it independent of the implementation? Would it fail if
the new force had the wrong sign? If not, ask for a better one before saying go.
:::
