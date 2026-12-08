---
title: DAp SciAI Days
subtitle: From Scratch to Research Tools · a beginner-friendly workshop on AI coding agents
short_title: Welcome
---

**22–23 February 2027 · Cassini room, DAp, CEA Paris-Saclay**

Two days to find out, from your own hands-on experience, what AI coding agents can and
cannot do for your research. No programming background beyond a little Python is needed,
and no subscription: if you have none, we provide access.

:::{figure} figures/thread-02-solar-system.png
:alt: Orbits of the eight planets integrated for 200 years, inner planets in an inset
:label: fig-hero
The solar system built during Day 1: eight planets from real ephemerides, integrated for 200 years by code a coding agent wrote from a few plain-language prompts. Mercury's thick ring is a numerical artefact; finding out why is part of the day.
:::

## How this book works

This is the workshop material, written as a short book instead of a slide deck. The same
pages are projected at the front and open on your laptop, so you can follow along, go
back, and copy prompts straight out of them.

Day 1 runs in **sprints**: a few minutes of explanation, then everyone does the step
themselves. Every block ends in a **Try it** box with a prompt. Copy it with the button in
the corner of the box, paste it into your coding agent, change whatever you like, and run
it. A line or two under the prompt says what to look at in what comes back.

:::{tip} Try it
```text
Hello! Before we start, tell me which model you are, which program is running you, which folder you are working in, and which tools you can use. Check rather than guess, and don't change anything.
```
**Look at:** whether it checks the last two by running something, or guesses.
:::

The prompts are starting points, not recipes. They are written to work in any coding
agent (Claude Code, Codex, OpenCode, Pi, Copilot, or another). Rewrite them in your own words, in
French if you prefer, and push them somewhere we did not anticipate.

## One project, all day

Everything on Day 1 builds one thing: a **simulation of the solar system**, written from
scratch by your coding agent and extended step by step. Two bodies first, then the eight
planets from real positions, then the tests that let you trust it, then the tools that
keep a growing project manageable, and finally new physics: a dark matter halo, a black
hole passing through. Day 2's hackathon is where you take what you learned to your own
research.

We chose it because it is buildable from scratch in minutes, because everyone in the room
can tell a wrong orbit by eye, and because there is always another piece of physics to
plug in.

::::{grid} 1 1 2 2

:::{card} Day 1 · Pragmatic
:link: day-1/index.md
Get an agent running, learn just enough of how it works to explain its behaviour and its
cost, build a tiny one, then practise the two skills that matter most: managing context
and verifying results.
:::

:::{card} Day 2 · Reflective
:link: day-2/index.md
A talk on learning with AI, a public panel, and a hackathon on your own research.
:::

::::

## What we hope you leave with

We are not here to sell you anything. The goal is that by Tuesday evening you can decide
for yourself, from experience rather than headlines, whether and how to use these tools:
what they do well, where they fail, what they cost, and what it takes to trust a result
they produce.

(before-you-arrive)=
## Before you arrive

Please do these before Monday 22 February, so that the first morning goes to the work and
not to downloads.

1. **Bring a laptop** you can install software on, and its charger. You need a terminal you
   are willing to open; you do not need to be a programmer.
2. **Install Python 3.11 or later** with these packages, which the Day 1 project uses:

   ```bash
   python3 -m pip install numpy matplotlib astropy pytest hypothesis
   ```

   Any way of installing them is fine (pip, conda, uv, your system's package manager), as
   long as `python3 -c "import numpy, matplotlib, astropy, pytest, hypothesis"` runs
   without an error.
3. **Install one coding agent**, following [Setup](#setup-install). If you have
   a subscription to Claude, ChatGPT or GitHub Copilot, install the matching tool (Claude
   Code, Codex or the Copilot CLI) and log in once. If you have none, install Pi or Claude
   Code; [Setup](#setup-access) says how you get access on the day.
4. **Install the Lightcone tools** for [chapter 9](day-1/09-lightcone.md): `git`, `jq`,
   [`uv`](https://docs.astral.sh/uv/) 0.7 or later, and then
   `uv tool install lightcone-cli==0.5.1`. Section 9.2 of that chapter gives the commands.

:::{warning} TODO (organisers)
- The pre-workshop email: what to install in advance, how participants without a
  subscription get access (API credits through Pi or similar; models and budget not yet
  settled), and a link to [Setup](day-1/02-setup.md). The list above is drafted for it.
  **Proposed:** an Anthropic API key handed out on the day and paid for by the workshop,
  used in Pi or Claude Code (see [Setup](#setup-access)).
- This is a first draft that deliberately puts everything in; trim before 20 February.
:::

## Proposed timetable

:::{warning} TODO (organisers)
Timetable for both days (Cassini is booked 9:00–20:00), coffee and lunch, and where the
panel happens. **Proposed:** the tables below: 9:00 start, coffee mid-morning and
mid-afternoon, lunch 12:30–14:00, end around 18:00; Day 1 in chapter order with chapter 4
in pairs and chapter 8 in groups of two or three; Day 2 as learning with AI, then the
panel, then the hackathon closing with a show-and-tell; everything, panel included, in
Cassini.
:::

**Day 1 · Monday 22 February**

| Time | Session |
|---|---|
| 9:00 | Welcome |
| 9:15–10:00 | [1. Setting the stage](day-1/01-setting-the-stage.md) |
| 10:00–10:40 | [2. Setup](day-1/02-setup.md) |
| 10:40–11:00 | Coffee |
| 11:00–11:40 | [3. How it works, briefly](day-1/03-how-it-works.md) |
| 11:40–12:30 | [4. Build a minimal harness](day-1/04-minimal-harness.md) (in pairs) |
| 12:30–14:00 | Lunch |
| 14:00–14:45 | [5. Context](day-1/05-context.md) |
| 14:45–15:35 | [6. Verification](day-1/06-verification.md) |
| 15:35–15:50 | Coffee |
| 15:50–16:30 | [7. Skills, MCP and subagents](day-1/07-extending.md) |
| 16:30–17:15 | [8. New physics](day-1/08-new-physics.md) (groups of two or three) |
| 17:15–18:00 | [9. Lightcone](day-1/09-lightcone.md) (hands-on, led by Cail Daley) |

**Day 2 · Tuesday 23 February**

| Time | Session |
|---|---|
| 9:00–9:15 | Recap of Day 1 |
| 9:15–10:15 | [Learning with AI](day-2/learning-with-ai.md), Michelle Awad (CentraleSupélec) |
| 10:15–10:45 | Coffee |
| 10:45–12:15 | [Panel](day-2/panel.md) |
| 12:15–12:30 | Hackathon groups form |
| 12:30–14:00 | Lunch |
| 14:00–17:30 | [Hackathon](day-2/hackathon.md) (coffee around 15:45) |
| 17:30–18:00 | Show-and-tell |

## Credit

Day 1 reworks three talks, linked in full under [Source talks](sources/index.md): Guilhem
Lavaux's *Working well with coding agents: habits, Skills and MCP* (GDR CoPhy Tools, IAP,
1 December 2026), whose first part adapts Guillaume Tcherniatinsky's seminar *Chatbots &
coding assistants: a glimpse inside the black box* (AG IA, IAP, 5 October 2026); and Cail
Daley's *Scaling Scientific Labor with Agentic Engineering* (FORTH, Heraklion,
18 September 2026) and *Scaling Scientific Labor with Agentic Engineering and Lightcone
Research* (GDR CoPhy Tools, IAP, 2 December 2026). See
[Acknowledgements](sources/acknowledgements.md).

Organisers: Emma Ayçoberry, Ivan, Calum Murray, Cail Daley.
