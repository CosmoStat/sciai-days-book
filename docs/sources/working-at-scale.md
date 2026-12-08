---
title: Working at scale
short_title: Working at scale
---

:::{seealso} Sources and credit
Reworked from Cail Daley's talks *Scaling Scientific Labor with Agentic Engineering*
(FORTH, Heraklion, 18 September 2026) and *… and Lightcone Research* (GDR CoPhy Tools, IAP,
2 December 2026). The originals are under [Source talks](index.md).
:::

Day 1 is about one person and one agent. These are practices that appear once agents do a
large share of the work, collected from Cail's talks. They are further than the workshop
goes; they are here for the curious, and as material for the [panel](../day-2/panel.md).

## Just talk to the model

Convey intent, not commands. Speaking (with any dictation tool) is faster than typing and
carries the context, doubts and motivations that get lost when a request is compressed
into a one-line command. A meeting transcript is full of decisions and open questions;
each can become a pull request or a report.

```{figure} ../figures/talk-voice.svg
:width: 70%
:label: fig-voice
:alt: Spoken words and a meeting become a transcript, which becomes two pull requests and a report
A meeting transcript is a list of decisions and open questions; each can become a pull request or a report. From Cail Daley's talk, IAP, Dec 2026.
```

## Have the model write everything down

Plain Markdown notes in a folder under git, searchable with `grep`, let sessions with no
memory inherit earlier diagnoses, decisions and failure modes, across projects. Notes
should say what is true now, rather than accumulate as a log, and lead with a one-line
outcome so that a search returns conclusions. Some harnesses now let agents review their
logs between sessions to fix their notes and spot repeated mistakes, a process Anthropic
calls "dreaming".

## Delegation, teams and workflows

A main session holds the conversation with you and delegates scoped work (search,
implementation, review) to subagents with fresh contexts. A *team* goes further: a lead
coordinates workers while they run and can interrupt and redirect them. A *workflow* is a
small program, often generated for the task, that fans out candidate approaches or loops
implement → review until the checks pass. More agents do not automatically mean better
results; what matters is clear ownership and your ability to steer.

## Becoming a project manager

When agents remove the execution bottleneck, your attention becomes the bottleneck: they
are brilliant, amnesiac interns, and they push you into many threads at once. Written
notes, HTML reports and standing roles are how you scale past your own working memory.

## Do you still need to read code?

Sometimes. Agree on the design before delegating implementation; question the model until
its explanation makes sense (diagrams help); read the core yourself, especially scientific
assumptions and shared primitives. But reading all of it does not scale, which is why
[verification](../day-1/06-verification.md) has to be built into the environment.

## Software that changes constantly

If you are learning from data, your analysis code changes all the time, which fits badly
with a slow review gate in front of a pristine main branch. One answer: experiment fast,
notice breakage fast, and make every change to a scientific quantity carry the plots that
show its effect. Some changes still deserve a careful review; unblinding is never an
agent's decision.

```{figure} ../figures/talk-speed-of-main.svg
:width: 70%
:label: fig-speed-of-main
:alt: Above, a slow chain from pull request to a pristine main branch; below, a fast loop: push, run on data, read plots, notice and fix
From a slow review gate to the speed of main: push, run on the data, read the plots, notice and fix. From Cail Daley's talk, IAP, Dec 2026.
```

## Persistent roles

One agent, standing, responsible for one component (a data vector, a covariance, the
blinding) with a written charter: its craft, its standard of proof, what it watches. The
cost that matters is the time to *notice* a problem, not the time to fix it.

## Multiplayer research

Agents scale labour much better than people do, but collaboration stays essential: it is
where ideas are exchanged. When a result arrives in hours instead of weeks, the latency of
collaboration becomes the slow part. Shared note stores, and agents that can message each
other across machines, are early experiments in closing that gap.

## What scales

Agent effort scales verifiable pipelines, systematics sweeps and simulations. It does not
replace observing time, hardware or scientific consensus. Higher standards (more checks,
more null tests, more reproducibility) are a choice that cheaper labour makes affordable,
not one it makes for you.
