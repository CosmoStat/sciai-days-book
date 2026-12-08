---
title: Habits cheat sheet
short_title: Habits cheat sheet
---

:::{seealso} Sources and credit
Reworked from the eleven habits in Guilhem Lavaux's lecture *Working well with coding
agents: habits, Skills and MCP* (GDR CoPhy Tools, IAP, 1 December 2026), whose first part
adapts Guillaume Tcherniatinsky (AG IA, IAP, 5 October 2026). The wording here is ours;
the original is under [Source talks](index.md).
:::

One page to keep open on a second screen. Each habit links to the chapter where you
practise it on the solar system.

| # | Habit | In one line | Practised in |
|---|---|---|---|
| 1 | **Context hygiene** | One task per session; start fresh between tasks; paste the thirty relevant lines, not the whole log. | [5. Context](../day-1/05-context.md) |
| 2 | **Say what done looks like** | Ask for a plan, read it, and state the check (a test, a number, a plot) before any code. | [6. Verification](../day-1/06-verification.md) |
| 3 | **A memory file** | `AGENTS.md`: how to build and test, conventions, what not to touch. Short: it is paid for every turn. | [5. Context](../day-1/05-context.md) |
| 4 | **Evidence, not memory** | Point at the real file, paste the real traceback, give the input that triggers the bug. Reproduce before fixing. | [6. Verification](../day-1/06-verification.md) |
| 5 | **Verification is your job** | Read the diff, the plot, the number. A confident tone proves nothing. | [6. Verification](../day-1/06-verification.md) |
| 6 | **Git is the safety net** | Commit before a large change; small steps; never let the agent force-push. | [2. Setup](../day-1/02-setup.md) |
| 7 | **Least privilege** | Confirm deletes, pushes and sends; allow-list safe repeated commands; "approve everything" only in a sandbox. | [2. Setup](../day-1/02-setup.md) |
| 8 | **Subagents for searches** | A fresh context for broad searches and independent work; a summary is not proof. | [7. Skills, MCP, subagents](../day-1/07-extending.md) |
| 9 | **The right model for the job** | Strong models for design, debugging and review; small ones for chores; local ones for private data. | [7. Skills, MCP, subagents](../day-1/07-extending.md) |
| 10 | **Science pitfalls** | Check units, signs, citations and every "known result"; don't send unpublished data; record the model version. | [6. Verification](../day-1/06-verification.md) |
| 11 | **Keep the cache warm** | Stable things first, new things last; don't switch model, add tools or edit the memory file mid-session. | [3. How it works](../day-1/03-how-it-works.md) |

## Red flags

- A test deleted, skipped, or loosened.
- `try: ... except: pass`.
- Success that came too easily, or a result that matches expectation suspiciously well.
- A number in a paper without a source you checked.

## When not to use an agent

When you cannot check the result; when the physics is new and the point is that you
understand it; when a student must learn the skill; when two fixes have failed. **If you
cannot verify it, do not delegate it.**
