---
title: 4. Build a minimal harness
short_title: 4. Minimal harness
---

:::{seealso} Sources and credit
The loop in 4.1 comes from the CosmoStat *Agent Loops* tutorial (Daley, Lanusse, Murray)
and Cail Daley's "from oracles to agents" slide (Heraklion, 18 September 2026). What a
harness adds follows Guilhem Lavaux's lecture (GDR CoPhy Tools, 1 December 2026), after
Guillaume Tcherniatinsky (AG IA, IAP, 5 October 2026).
:::

Every coding agent you have heard of is, at its core, the same short loop. In this
chapter your agent builds one for you, in a single file of under a hundred lines, and you
point it at your solar system. The point is not the code. It is seeing with your own eyes
that "context" is a Python list that grows, that a "tool" is a function the model asks the
program to call, and that a "memory file" is text pasted at the top.

:::{warning} TODO (organisers)
- This chapter needs an **API key** for an OpenAI-compatible endpoint (OpenRouter,
  Albert, a provider's own API, or similar). Claude and ChatGPT subscriptions do not come
  with API keys, so the workshop's key must cover everyone here, not only people without
  a subscription. Which endpoint and model: not settled.
- Individually, or one mini agent per table? The 24 September meeting suggested a group
  exercise, organised so that people are not all typing the same thing.
- The prompts in this chapter have not yet been run against the workshop endpoint. The
  reference `mini_agent.py` below was tested against a local stand-in for the API, not a
  real model.
:::

## 4.1 The loop on one page

```python
context = system_prompt + user_message
while True:
    reply = model(context)
    context += reply
    if reply has tool calls:
        context += run(tool_calls)    # the harness executes them
    else:
        break                         # the model is done: back to the user
```

That is all. The model never runs anything itself: it writes a structured request ("call
`run_shell` with `python simulate.py`"), the harness runs it and appends the output to the
context. The model decides when it has finished, by replying without asking for a tool.

Before agents, you were the harness: you copied code out of a chat window, ran it, and
pasted the error back. The harness automates the clipboard.

:::{tip} Try it (predict first)
Discuss at your table before running anything: what happens if the model never stops
asking for tools? If a tool's output is a 10 MB log? If the model asks to run
`rm -rf ~`? Then ask your agent:

```text
Here is the core loop of a coding agent:

context = system_prompt + user_message
while True:
    reply = model(context)
    context += reply
    if reply has tool calls: context += run(tool_calls)
    else: break

What goes wrong with this loop if the model never stops calling tools, if a tool returns
a 10 MB log, or if the model asks to delete my home folder? For each, say what real coding
agents do about it.
```
**Look at:** whether its answers match your predictions, and which protections your own
harness has (you met one in [Setup](02-setup.md)).
:::

## 4.2 Have your agent build one

:::{tip} Try it
First put the workshop key in your environment (an organiser gives you the values):

```bash
export LLM_BASE_URL=...   # TODO (organisers)
export LLM_API_KEY=...
export LLM_MODEL=...
```

Then, in your coding agent:

```text
Write mini_agent.py: a minimal coding agent in a single Python file, standard library only, under 100 lines. It reads LLM_BASE_URL, LLM_API_KEY and LLM_MODEL from the environment and calls the OpenAI-compatible /chat/completions endpoint with tool calling. It offers two tools: read_file(path) and run_shell(command), and asks me before running any shell command. The task comes from the command line. It loops: send all messages, append the reply, run any tool calls and append their outputs as tool messages, and stop when the reply has no tool calls. Print every tool call as it happens, the token usage after each model call, and the final answer. Keep it short and readable: this is for teaching. Do not run it; I will.
```
**Look at:** find the `while` loop, the list of messages, and the line where tool outputs
are appended. If you cannot find them, ask the agent to point at the lines.
:::

:::{dropdown} Reference version, if yours does not work
Download [`mini_agent.py`](../files/mini_agent.py) into your folder, or ask your agent to
fetch it from this page.

```{literalinclude} ../files/mini_agent.py
:language: python
```
:::

## 4.3 Point it at the solar system

Run your mini agent from a terminal, not through your coding agent, so that you see
everything it prints:

```bash
python mini_agent.py "Run the solar system simulation in this folder and tell me the orbital period of the Earth it produces, in days."
```

:::{tip} Try it
Run it on two or three small tasks about your project: what integration method does the
code use, what time step, how long does a run take. Then ask your real coding agent:

```text
I just ran mini_agent.py on a few tasks about this project. Explain step by step what was sent to the model on each turn for a task that needed two tool calls. How did the list of messages grow?
```
**Look at:** each tool call your mini agent printed. Did it ever answer without calling a
tool? Did it call one it did not need? Compare its period with the one your real agent
gets.
:::

## 4.4 Watch the context grow

:::{tip} Try it
```bash
python mini_agent.py "Read every Python file in this folder and explain the simulation line by line."
```
**Look at:** the input-token count printed after each model call. It jumps when a file is
read, and every later turn pays for that file again. This is [Context](05-context.md) in
miniature.
:::

## 4.5 Permissions are a few lines of code

Your mini agent asks before running any shell command. Real harnesses do the same thing
with more care: allow-lists, deny-lists, per-folder rules, sandboxes.

:::{tip} Try it
```text
Change mini_agent.py so that commands from an allow-list (ls, cat, wc, head, grep, and running the simulation) run without asking, and every other command asks me first. Then explain what a confused or malicious model could still do with only those commands.
```
**Look at:** the answer to the last question. "Safe" commands can still read secrets and
send them to the model provider.
:::

## 4.6 A memory file is just text at the top

Coding agents read a project file such as `AGENTS.md` or `CLAUDE.md` at the start of
every session. There is nothing magic about it: the harness pastes it into the context
before your first message.

:::{tip} Try it
```text
Change mini_agent.py so that if a file called MINI.md exists in the current folder, its contents are appended to the system prompt. Then create MINI.md with one line: "Always answer in French, and always say how many tool calls you made."
```
Run your mini agent again on any task.

**Look at:** the instruction is obeyed without being in your task. This is exactly what
your real harness does with its memory file, and why [Context](05-context.md) says to keep
it short: it is paid for on every turn.
:::

## 4.7 What a real harness adds

:::{tip} Try it
```text
Read mini_agent.py. List the most important things you, as a full coding agent, do that this program does not. For each, say in one sentence why it matters to a scientist using you, and whether it is about cost, safety, or the quality of results.
```
**Look at:** typical answers include precise file editing, compaction when the context is
full, streaming, subagents, skills, permission systems, sandboxes, and control of the
prompt cache. Each is more code wrapped around the same loop. Harnesses differ in how much
they build in: some are minimal and extensible, some are integrated environments, much as
code editors range from a text editor to an IDE.
:::

:::{warning} TODO (organisers)
Decide whether 4.5 and 4.6 stay or move to an "if you are ahead" pile. The 6 October
meeting debated whether the harness exercise is worth its time (Ivan: the time could go to
usage skills; Cail: you cannot understand context without it); the 8 December outline
keeps the chapter.
:::
