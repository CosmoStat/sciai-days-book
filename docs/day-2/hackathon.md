---
title: Hackathon
---

The afternoon of Day 2 is yours. You bring a project from your own research, work in a
group of people with related interests, and apply what you did on Day 1 to it. Groups are
formed by interest; the topics are announced at the start of Day 1, so you can think
about yours while you work through the solar system.

We do not set problems. Instead, here are lines of questioning that apply to almost any
research project. Pick one or two.

:::{warning} TODO (organisers)
How groups are formed (the 8 December plan: by interest, announced at the start of
Day 1), group size, how much time, whether groups report back at the end, and whether
there are small prizes.
:::

## Lines of questioning

**What do you do every week that you could check automatically?** The best first target
is not the most impressive task but the most repetitive one that has a clear right
answer: a reduction step, a plot you remake, a format conversion, a sanity check you
always run by eye.

**Can you reproduce one figure from your last paper from scratch?** Point an agent at the
data and the paper, ask it to rebuild one figure, and compare. Where it differs, which of
you is right?

**Where is your missing test?** Pick one function in your own code that everything else
depends on. What does it have to get right? Write the first three tests, then break the
function on purpose and see if they notice.

**What is your known truth?** Is there a simulation, a limit, a conservation law, or a
published value that your analysis must recover? Can you inject a signal and recover it?

**What would you need to trust a result you did not compute yourself?** Write the list
before you start, and hold the agent to it.

**What would you do if this took ten minutes instead of a week?** Is there an analysis you
have not tried because it was too much work: a systematics sweep, a comparison of
methods, a re-run on a new data release?

**What do you keep explaining?** A procedure you describe to every new student, or every
new session, is a skill waiting to be written.

**What must never leave your machine?** Before you start, decide what data you can send to
a model provider and what you cannot.

## Prompts to start from

:::{tip} Try it
```text
Here is a short description of my research project: [two or three sentences]. Before doing anything, ask me questions until you understand what I want to achieve this afternoon, what data and code I have, and how we will know whether the result is right. Then propose a plan with a check at each step. Wait for my go-ahead.
```
**Look at:** the checks in its plan. If a step has none, ask for one.
:::

:::{tip} Try it
```text
Read the code in this folder and tell me, without changing anything: what it does, what it depends on, what is untested, and the three places where a silent error would do the most damage to the scientific result.
```
**Look at:** whether its description of your own code matches yours. Where it does not,
who is wrong?
:::

:::{tip} Try it
```text
Write a self-contained report.html for my group summarising what we did this afternoon: what we tried, what worked, what did not, the evidence for each, and what we would do next.
```
**Look at:** whether every claim in the report points to something you can rerun.
:::
