---
title: Hackathon
---

The afternoon of Day 2 is yours. You bring a project from your own research, work in a
group of people with related interests, and apply what you did on Day 1 to it. Groups are
formed by interest; the topics are announced at the start of Day 1, so you can think about
yours while you work through the solar system.

:::{warning} TODO (organisers)
How groups are formed (the 8 December plan: by interest, announced at the start of
Day 1), group size, how much time, whether groups report back at the end, and whether
there are small prizes. **Proposed:** the format below, with groups forming before lunch,
the whole afternoon to work, and a show-and-tell to close the day; prizes still open.
:::

## Proposed format

- **12:15–12:30, groups form.** Everyone says in a sentence what they would like to work
  on; groups form around shared interests: a kind of data, a method, a pipeline you all
  touch. Experience mixes where it happens naturally: someone who has used agents for a
  year and someone who started yesterday make a good pair.
- **14:00–17:30, the hackathon.** Work on one project per group, or side by side on
  related ones. Organisers walk around; ask.
- **17:30–18:00, show-and-tell.** Each group takes a few minutes to show what it tried,
  what worked, what did not, and the evidence for each. A failure you understand is as
  good to show as a success.

(own-code-tests)=
## Warm-up: three tests for your own code

Start with fifteen minutes on your own code, whatever your group's project. It is
[chapter 6](../day-1/06-verification.md) moved from the solar system to something you
care about: pick one function that much else depends on (a coordinate transform, a
likelihood, a selection cut, a unit conversion) and give it tests that can fail.

:::{tip} Try it
```text
Here is a function from my own code: [file and function name]. Without changing it, tell me in a few lines what it must get right. Then write the first three pytest tests for it, each checking something we know independently of the code: a known value, a limit, a symmetry or an invariant. For each test, tell me how it could fail. Run them.
```
**Look at:** the expected values. Did they come from outside the function, or from
calling it? A test that compares the code with itself cannot fail.
:::

:::{tip} Try it
```text
Now break the function on purpose, in a way that could plausibly happen: flip a sign, swap two axes, drop a factor of two, or use the wrong unit. Run the tests and show me which ones fail. Then restore the function and confirm they pass.
```
**Look at:** whether at least one test caught the break. If none did, your tests are
decoration: ask for one that would have.
:::

## Lines of questioning

We do not set problems. These questions apply to almost any research project; pick one or
two.

**What do you do every week that you could check automatically?** The best first target
is not the most impressive task but the most repetitive one that has a clear right
answer: a reduction step, a plot you remake, a format conversion, a sanity check you
always run by eye.

**Can you reproduce one figure from your last paper from scratch?** Point an agent at the
data and the paper, ask it to rebuild one figure, and compare. Where it differs, which of
you is right?

**Where is your missing test?** The [warm-up](#own-code-tests) tests one function. Which
other part of your code would do the most damage if it were silently wrong?

**Which decisions did you never write down?** Take an analysis you already have and list
the choices that could defensibly have been different, as in
[chapter 9](../day-1/09-lightcone.md). Which of them have you never varied? Run one.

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
