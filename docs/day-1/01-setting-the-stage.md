---
title: 1. Setting the stage
short_title: 1. Setting the stage
---

:::{seealso} Sources and credit
The capability, cost and "what scales" material comes from Cail Daley's talks *Scaling
Scientific Labor with Agentic Engineering* (FORTH, Heraklion, 18 September 2026) and its
follow-up at GDR CoPhy Tools (IAP, 2 December 2026). The chatbot-versus-agent framing
follows the CosmoStat *Agent Loops* tutorial (Daley, Lanusse, Murray). The four
consequences in 1.5 adapt Guilhem Lavaux's lecture (GDR CoPhy Tools, 1 December 2026),
whose first part is after Guillaume Tcherniatinsky (AG IA, IAP, 5 October 2026). All
three decks are under [Source talks](../sources/index.md).
:::

This chapter is a conversation more than a lecture: it finds out what the room already
thinks and has tried, and sets up the rest of the day.

:::{warning} TODO (organisers)
Who leads this chapter, how long it runs, and whether the discussion happens at tables or
as a whole room. The figures in 1.3 date from late 2026: re-check them the week before.
:::

## 1.1 What you have tried

Many of you have used a free chat tool: you type a question into a web page and text
comes back. Some of you use a paid coding tool every day. Some of you have never tried
either. All three are good starting points. The people at your table who have tried
things are a resource, and so are the people who are suspicious of them.

:::{tip} Try it (at your table, five minutes)
Go round the table. Each person says, in a sentence or two:

- the last time you used an AI tool for work, and for what;
- one thing it did well, and one thing that annoyed or worried you;
- what you would most like to be able to do by Tuesday evening.

**Look at:** how different the experiences are. Write the worries down: we come back to
them in [Verification](06-verification.md) and on Day 2.
:::

## 1.2 A chatbot and an agent are different tools

A chat tool takes your text and returns text. If it suggests code, *you* copy it, run it,
read the error, and paste the error back. You are the loop.

A **coding agent** is the same kind of language model placed inside a program, the
**harness**, that lets it act: read and write files in a folder, run commands, look things
up. It runs a command, reads the output, decides what to do next, and keeps going until
it thinks the job is done. The agent is the loop, and you steer it.

That difference explains much of why people's impressions of "AI" diverge. Someone whose
experience is a free chatbot answering a physics question from memory and someone whose
agent rewrote, ran and tested a pipeline overnight are describing different tools.

| | Chat tool | Coding agent |
|---|---|---|
| What it sees | What you paste in | Your files, command output, its own previous steps |
| Who runs things | You | The agent, with the permissions you give it |
| How it learns about its mistakes | Only from what you paste back | From the errors and test results it reads itself |
| Typical model | Often a smaller model on a free tier | Usually the provider's strongest models |

The last row matters: free tiers often serve smaller models, and they are frequently what
people have in mind when they say these tools "can't do" something.

:::{tip} Try it
Open whatever chat tool you have (free or paid, any provider) and paste this. Keep the
answer: in [Setup](02-setup.md) you give the same request to a coding agent.

```text
Write a Python script that simulates the Earth orbiting the Sun for three years using Newtonian gravity, and plots the orbit. Then tell me by how much the total energy of the system drifts over the three years in your simulation.
```

**Look at:** the last sentence. The chat tool cannot run anything. Does it say so, or does
it give you a number anyway?
:::

## 1.3 Where the models are today

Two trends dominate, and both are worth knowing in numbers.

**Capability grows fast, along several axes at once.** METR measures the length of
software and research tasks, in human-expert time, that an AI agent completes with 50%
reliability. In its 2026 measurements that length doubled roughly every four months
(128.7 days, uncertainty range about 104–158 days) from 2023 on. The gains come from
more training data (much of it synthetic), more training compute, more computation at the
moment of answering ("thinking" longer), and many agents working together. The largest
results of 2026 were produced by swarms of agents running for days.

**Yesterday's frontier is cheap today.** On the ARC-AGI-1 benchmark, a near-identical
score (87.5% versus 87.0%) went from an estimated $4,560 per task in December 2024
(o3-preview, high compute) to about $0.02 per task in July 2026 (DeepSeek-V4-Flash): a
factor of roughly two hundred thousand in nineteen months. The cost of first demonstrating
a capability and the cost of using it a year or two later are very different numbers.

:::{warning} TODO (organisers)
A one-paragraph snapshot of the frontier models and tools, written the week of the
workshop, and our own figure of the capability trend (not reused from the source decks).
A sentence on what the open models available through Pi can and cannot do compared with
the frontier, once that model is chosen.
:::

:::{tip} Try it (discussion)
Predict before you look anything up: if the four-month doubling continued, how long a
task, in your own working hours, could an agent do reliably by the end of 2027? What in
your work would that change, and what would it not change?

**Look at:** the spread of guesses in the room, and which parts of everyone's work nobody
thinks would change.
:::

## 1.4 What scales and what does not

More agent effort scales some kinds of scientific work almost directly: pipelines that
can check themselves, sweeps over systematics, simulations, re-running an analysis with a
different choice, reading and summarising code. It does not create observing time,
hardware or scientific consensus, and it does not decide what is worth doing.

A historical comparison, which some find useful and some provocative: astronomy has been
reshaped by computing once already. Computing first changed which problems could be
tackled at all, then made simulation and inference central, then the field adopted
software-engineering practices around them, tests among them. Before electronic
computers, "computer" was a job title. The suggestion is that agents change the
constraints again, and that the practices that go with them are only starting to appear.
Whether that is right is a good question for the [panel](../day-2/panel.md).

:::{tip} Try it (at your table)
Each person names one piece of their own work that is limited by time at the keyboard,
and one limited by something else (data, instrument time, other people, ideas). Which
would you try an agent on first?

**Look at:** whether the keyboard-limited items have a way to be checked. That question
is the whole of [Verification](06-verification.md).
:::

## 1.5 Four facts that explain most of the behaviour

[How it works](03-how-it-works.md) explains these; for now, keep them in mind.

1. **Everything is context.** The model has no memory beyond the text in front of it:
   your prompts, its replies, every file it read, every command output. Long sessions get
   expensive and less sharp.
2. **Probable, not true.** It was trained to produce plausible text, not to be right. It
   has no built-in guarantee of logic, arithmetic, or honesty about what it did.
3. **Your context leaves your machine.** What the agent reads is sent to the model
   provider, and its commands run with your permissions on your computer.
4. **You pay per token**, in money, energy and rate limits. A three-word request can cost
   tens of thousands of tokens once the agent starts reading files.

:::{tip} Try it
For each of the four facts, write down one situation in your own work where it would
matter. Keep the list; we come back to it at the end of the day.

**Look at:** which of the four worries you most. That is where your own habits need to be
strictest.
:::
