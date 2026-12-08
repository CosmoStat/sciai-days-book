---
title: Day 1 · The pragmatic day
short_title: Overview
---

Monday 22 February 2027.

Day 1 runs in short sprints. Each chapter is cut into blocks; each block is a few minutes
of explanation followed by a **Try it** prompt that everyone runs on their own machine.
Sit with whoever you like and compare as you go: mixing harnesses at one table is a
feature, because you see what different tools do with the same prompt.

:::{warning} TODO (organisers)
- Timings for each chapter, and where coffee and lunch fall. **Proposed:** the table
  below.
- Whether chapter 4 is done in groups (one mini agent per table) or individually.
  **Proposed:** in pairs. Likewise chapter 8: **proposed** in groups of two or three.
- The order of chapters 7–9 (the 8 December outline put Lightcone seventh; the solar
  system thread adds the skills and new-physics chapters). **Proposed:** the order of the
  sidebar, with Lightcone last.
- A starter repository with the end state of each chapter, so that nobody is stuck. The
  reference project below holds the end of Day 1 only; per-chapter tags are still open.
:::

## Proposed timetable

| Time | Session |
|---|---|
| 9:00 | Welcome |
| 9:15–10:00 | [1. Setting the stage](01-setting-the-stage.md) |
| 10:00–10:40 | [2. Setup](02-setup.md) |
| 10:40–11:00 | Coffee |
| 11:00–11:40 | [3. How it works, briefly](03-how-it-works.md) |
| 11:40–12:30 | [4. Build a minimal harness](04-minimal-harness.md) (in pairs) |
| 12:30–14:00 | Lunch |
| 14:00–14:45 | [5. Context](05-context.md) |
| 14:45–15:35 | [6. Verification](06-verification.md) |
| 15:35–15:50 | Coffee |
| 15:50–16:30 | [7. Skills, MCP and subagents](07-extending.md) |
| 16:30–17:15 | [8. New physics](08-new-physics.md) (groups of two or three) |
| 17:15–18:00 | [9. Lightcone](09-lightcone.md) (hands-on, led by Cail Daley) |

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
| [9. Lightcone](09-lightcone.md) | Binding results to their inputs, decisions and recipes | The solar system's choices as ASTRA decisions |

## If you arrive late or fall behind

Nobody needs to be stuck. Two ways to catch up:

- **Ask your agent to rebuild it.** Paste the prompts of the chapters you missed, in
  order, into a fresh session in your working folder, or ask the agent to read them from
  this book and reproduce the state of the project at the start of the chapter you are
  joining.
- **Start from the reference project.** The finished project that these pages were written
  with is in the book's repository at
  [`reference/solar-system/`](https://github.com/CosmoStat/sciai-days-book/tree/main/reference/solar-system).
  Copy it into your working folder and ask your agent to read it and summarise where
  things stand.

## A working folder

Everything happens in one folder on your laptop, under version control, so that you can
always see and undo what the agent changed. [Setup](02-setup.md) walks through it:

```bash
mkdir solar-system && cd solar-system
git init
```
