---
title: Day 1 · The pragmatic day
short_title: Overview
---

Monday 22 February 2027.

Day 1 runs in short sprints. Each chapter is cut into blocks; each block is a few minutes
of explanation followed by a **Try it** prompt that everyone runs on their own machine.
Work in pairs or threes if you like: mixing harnesses at one table is a feature, because
you get to compare what different tools do with the same prompt.

## The project

All day you build one project with your coding agent: a simulation of the solar system,
grown from two bodies to new physics. Each chapter's skill is practised on it, and each
chapter starts where the previous one stopped.

| Chapter | What you learn | What happens to the solar system |
|---|---|---|
| [1. Setting the stage](01-setting-the-stage.md) | Where the tools are today; chat tools versus agents | Ask a chat tool for an orbit |
| [2. Setup](02-setup.md) | Get an agent running, safely | The Earth orbits the Sun |
| [3. How it works, briefly](03-how-it-works.md) | Tokens, context, caching, cost | Weigh the project in tokens |
| [4. Build a minimal harness](04-minimal-harness.md) | An agent is a short loop | A hundred-line agent runs the simulation |
| [5. Context](05-context.md) | Context fills; memory files; fresh sessions | Eight planets from real ephemerides |
| [6. Verification](06-verification.md) | Tests the agent runs itself; checks that fail | Energy, momentum and periods under test |
| [7. Skills, MCP and subagents](07-extending.md) | Packaging know-how; delegating | A reusable "check the simulation" skill |
| [8. New physics](08-new-physics.md) | Open-ended work on a trusted base | A dark matter halo; a passing black hole |
| [9. Lightcone](09-lightcone.md) | Placeholder | Placeholder |

If you fall behind, each chapter says where to pick up: you can always ask your agent to
build the state of the project at the start of a chapter from the prompts before it.

:::{warning} TODO (organisers)
- Timings for each chapter, and where coffee and lunch fall.
- Whether chapter 4 is done in groups (one mini agent per table) or individually.
- The order of chapters 7–9 (the 8 December outline put Lightcone seventh; the solar
  system thread adds the skills and new-physics chapters).
- A starter repository with the end state of each chapter, so that nobody is stuck.
:::

## A working folder

Everything happens in one folder on your laptop, under version control, so that you can
always see and undo what the agent changed. [Setup](02-setup.md) walks through it:

```bash
mkdir solar-system && cd solar-system
git init
```
