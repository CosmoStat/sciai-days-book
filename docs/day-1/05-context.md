---
title: 5. Context
short_title: 5. Context
---

:::{seealso} Sources and credit
Habits 1, 3 and 11 of Guilhem Lavaux's lecture *Working well with coding agents*
(GDR CoPhy Tools, IAP, 1 December 2026; Part 1 after Guillaume Tcherniatinsky, AG IA,
IAP, 5 October 2026) are reworked here. "Context is like RAM, compaction is lossy" and
"have the model write everything down" come from Cail Daley's talks (Heraklion,
18 September 2026; IAP, 2 December 2026).
:::

You now know that everything the agent knows is in its context, that the context fills,
and that every turn pays for all of it. This chapter is about the practical consequences:
watching the context fill on a growing project, deciding when to end a session, and making
sure nothing important is lost when you do.

## 5.1 Eight planets from real ephemerides

Your project is about to grow. This step reads real positions, adds bodies and
reorganises the code, so it fills the context quickly. Watch your harness's context
counter while it works.

:::{tip} Try it
```text
Extend the simulation to the Sun and the eight planets, starting from their real positions and velocities on 1 January 2027 from a standard ephemeris (astropy's built-in ephemeris is fine and needs no download). Integrate 200 years with a fixed time step of one day and plot the orbits seen from above, with the inner planets in a zoomed inset. Organise the code so that we can add more physics later.
```
**Look at:** the context counter before and after. How much of it is code the agent read,
and how much output it printed? Then the plot: do the orbits look right? How would you
know if Mars were slightly wrong?
:::

```{figure} ../figures/thread-02-solar-system.png
:label: fig-solar-system
:alt: Orbits of the eight planets over 200 years, with the inner planets in an inset
The eight planets over 200 years from the 1 January 2027 ephemeris, with the inner planets enlarged on the right. Mercury's thick ring is not physics: it is the one-day time step.
```

:::{note} What happened when we ran it
:class: dropdown

The agent split the code into a small package (forces, integrators, initial conditions) where each force is a plug-in function, so that chapter 8 needed no change to the integrator. 73,050 one-day steps took about 3 seconds; the energy error stayed below 3×10⁻⁶. Two things to notice:

- astropy's positions are in an *equatorial* frame. "Seen from above" means rotating to the ecliptic first, or every orbit is tilted by 23°. This agent did it; a weaker one may not.
- **Mercury's orbit is a thick ring.** Its perihelion turns by about −420° in 200 years; the real value is about +0.3°. That is a numerical artefact of the one-day step (only 88 steps per Mercury orbit), and the figure looks fine at a glance. The agent flagged it itself in its handoff note. Keep it in mind for [Verification](06-verification.md).
:::

## 5.2 How fast it fills

Rough numbers to calibrate your sense of scale:

- the harness's own instructions and tool descriptions, plus your first message: often
  10,000–30,000 tokens before you have said anything substantial;
- each source file the agent reads: a few thousand tokens;
- a command that prints a long log or a big array: easily tens of thousands;
- an afternoon in one session on a real project: hundreds of thousands.

As it fills, three things happen. Every turn costs more, because the whole context is
resent. The model's attention is spread over more material, so instructions from early
on carry less weight. And eventually the harness **compacts**: it summarises the history to
make room, and the summary drops details, often the numbers and caveats you cared about.

:::{tip} Try it
```text
Run the 200-year simulation again, but print the position of every planet at every time step to the screen.
```
Interrupt it after a few seconds if your harness lets you.

**Look at:** your context counter. This is the classic way to burn context: printing
output nobody reads. Ask the agent what it should have done instead (write to a file,
print a summary).
:::

## 5.3 One task per session, then start fresh

The habit that matters most: **one session per task**. When a task is finished, or you
switch to another, start a new session (`/clear`, `/new`, or quit and restart, depending
on your harness). A small, fresh context gives better answers and costs less.

Signs that it is time to end a session:

- the task is done, or you are changing topic;
- the context is more than about half full, or the harness has already compacted;
- you have been away longer than the cache lifetime (a coffee break, a meeting), so the
  next turn pays full price anyway;
- the agent is going in circles: two attempted fixes have failed, which usually means the
  diagnosis is wrong. A fresh session with a clear statement of the problem often does
  better than a third attempt in the old one.

To avoid: the three-hour session that does everything; pasting a 10 MB log (paste the
thirty relevant lines, or let the agent search it); re-explaining the project at the start
of every session (that is what the memory file is for).

If the agent took a wrong turn, most harnesses can **rewind** to an earlier point in the
conversation (often Escape twice, or `/undo`), which is cheaper than arguing it back.

## 5.4 A memory file

Every harness reads a project file at the start of each session. `AGENTS.md` is the
emerging common name; Claude Code reads `CLAUDE.md`. As you saw in
[chapter 4](04-minimal-harness.md), it is pasted into the context before your first
message, and paid for on every turn. So it should be **short and factual**: how to build
and test, conventions (units!), and what must never be touched. Most harnesses have an
`/init` command that drafts one; cut what it drafts.

:::{tip} Try it
```text
Write an AGENTS.md for this project in at most 10 lines: how to set up and run it, the units, how to test it, and anything that must not be changed.
```
**Look at:** every line. Would a new session need it? Could the agent find it out by itself
with one command? Delete those lines.
:::

:::{note} What happened when we ran it
:class: dropdown

Eight lines: setup and run commands, units and frame, the package layout, how to add physics, how to test, what not to change (units, step, integrator, start date), and "laptop only". Later, a fresh session given only these lines refused to change the time step without asking, because the file said so. The file also went stale: it said "no tests yet" until it was updated in chapter 6. Update the memory file when the state of the project changes.
:::

## 5.5 Write things down before you leave

A session's understanding of the project (what was tried, what was decided and why, what
comes next) dies with the session, or is compacted away. Anything worth keeping belongs in
a file under git, where the next session and your colleagues can read it: a handoff note, a
decision log, a short page per finding. Plain Markdown files in a folder, searchable with
`grep`, are enough. Cail's research notes, a few thousand such files shared across
projects, let a fresh session pick up a fix found months earlier in a different analysis.

```{figure} ../figures/talk-notes-wiki.svg
:label: fig-notes-wiki
:alt: Two folders of markdown notes from two projects, with a note in one project linking to a note in the other
Notes that outlive the session. A blinding scheme worked out in one project (left) is found and reused by a session in another (right) from one plain sentence of prompt, because the first was written down as a short, linked Markdown file. From Cail Daley's talk, IAP, Dec 2026.
```

:::{tip} Try it
```text
We are about to end this session. Write HANDOFF.md: what this project does, what state it is in, what was decided and why, and what the obvious next step is. Keep it under 30 lines. Then commit everything.
```
End the session, start a fresh one in the same folder, and paste:

```text
Read AGENTS.md and HANDOFF.md, then tell me in five lines what this project does and what you would do next. Don't change anything.
```
**Look at:** what the new session knows and what it lost. Was anything important missing
from the handoff? Add it.
:::

:::{note} What happened when we ran it
:class: dropdown

The handoff (25 lines) recorded the state with numbers, the decisions with their reasons (leapfrog, plug-in forces, ecliptic rotation, centre of mass removed, Moon not included), the Mercury artefact, and the next step: write tests. A fresh session that read only `AGENTS.md` and `HANDOFF.md` summarised the project accurately in five lines, Mercury caveat included, and proposed writing tests next.
:::

## 5.6 Keep the cache warm

From [chapter 3](03-how-it-works.md): the cache matches an exact prefix. Within a session:

- choose the model and tools at the start, and keep them;
- do not edit the memory file mid-session (edit it, then start a fresh session);
- add new information at the end of the conversation;
- after a long pause, consider starting fresh rather than paying full price for a stale
  history.

:::{tip} Try it
```text
I want to change the integrator's time step and add the dwarf planet Pluto. Should I do that in this session or a new one? Explain your reasoning in terms of context size, the prompt cache, and the risk of mixing two tasks. Don't do either yet.
```
**Look at:** whether its advice matches the habits above; then use your own judgment.
:::

:::{note} Picking up here
If you joined late or your project went astray, ask your agent to rebuild it from the
prompt in 5.1, or start from
[`reference/solar-system`](https://github.com/CosmoStat/sciai-days-book/tree/main/reference/solar-system)
on GitHub: the project as it stands at the end of Day 1, with its `AGENTS.md` and
`HANDOFF.md`. It is ahead of this point (it already has the tests of chapter 6 and the
new physics of chapter 8), which does no harm: the prompts that follow still work on it.
:::

:::{warning} TODO (organisers)
A figure of the context filling over a session and being compacted.
:::
