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
- This chapter needs an **API key**. Claude and ChatGPT subscriptions do not come with
  API keys, so the workshop's key must cover everyone here, not only people without a
  subscription. **Proposed:** the Anthropic Messages API with the workshop's Anthropic key
  (the same one [Setup](02-setup.md) gives people without a subscription), one key per
  pair, read from `ANTHROPIC_API_KEY`; model `claude-haiku-5-5`, because it is fast and
  costs US$0.10 / $0.50 per million input / output tokens, and in our runs it found,
  checked and questioned the Earth's period on its own (dropdown in 4.3). The page below
  is written for this proposal.
- Individually, or one mini agent per table? The 24 September meeting suggested a group
  exercise, organised so that people are not all typing the same thing. **Proposed:**
  pairs at tables, one typing and one reading the code and predicting what it will print;
  swap at 4.3.
- The 4.2 prompt was run in Claude Code (Sonnet 5.5) and its file read; the reference
  `mini_agent.py` was checked against a scripted stand-in for the Messages API (thinking
  block, three tool calls in one reply, a failing tool) and against the real endpoint's
  error path. It has not yet run against the real model: there was no Anthropic API key
  where it was tested. The 4.3 and 4.4 dropdowns come from Claude Haiku 5.5 given the same
  tasks, system prompt and two tools (Claude Code limited to its Read and Bash tools).
  Rerun 4.3 and 4.4 with `mini_agent.py` and the workshop key before the day.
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

```{figure} ../figures/talk-oracle-to-agent.svg
:label: fig-oracle-to-agent
:alt: Above, code copied by hand from a chat window into an editor; below, a model calling read, edit and bash tools through a harness
Above: before agents, you carried code from the chat window to the editor and the error back. Below: the harness does the carrying, running each tool call and returning the result to the model. From Cail Daley's talk, Heraklion, Sept 2026.
```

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
First put the API key in the terminal where you will run the mini agent, as in
[Setup](02-setup.md):

```bash
export ANTHROPIC_API_KEY=...   # the workshop key
```

Then, in your coding agent:

```text
Write mini_agent.py: a minimal coding agent in a single Python file, standard library only (use urllib for HTTP), under 100 lines. It calls the Anthropic Messages API (POST https://api.anthropic.com/v1/messages) with the model claude-haiku-5-5, reading the key from the ANTHROPIC_API_KEY environment variable. It offers two tools, declared in the request's "tools" list: read_file(path) and run_shell(command), and asks me before running any shell command. The task comes from the command line. It loops: send all messages, append the assistant's content, run every tool_use block and send the outputs back as tool_result blocks in one user message, and stop when the reply's stop_reason is not "tool_use". Print every tool call as it happens, the token usage after each model call, and the final answer. Keep it short and readable: this is for teaching. Do not run it; I will.
```
**Look at:** find the `while` loop, the list of messages, and the line where tool outputs
are appended. If you cannot find them, ask the agent to point at the lines.
:::

:::{note} What happened when we ran it
:class: dropdown

Claude Code (Sonnet 5.5) wrote a 91-line file and did not run it, as asked. It was close to
the reference below, with three touches of its own: a small `tool()` helper that builds
each tool's JSON schema, a failing tool reported back to the model with `is_error` so it
can try something else, and the API's error message printed when a request is refused (a
wrong key gives `API error 401: ... invalid x-api-key`). Its confirmation question,
`Run this command? [y/N]`, does not repeat the command, but the line just above it does.

Claude Haiku 5.5 thinks before it answers, so a reply can start with a `thinking` block
before the tool calls. The loop sends the reply's content back unchanged, which is what
the API expects, so nothing in the code needs to know about it.
:::

:::{dropdown} Reference version, if yours does not work
Download [`mini_agent.py`](../files/mini_agent.py) into your folder, or ask your agent to
fetch it from this page. The model is set on the `MODEL =` line.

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

:::{note} What happened when we ran it
:class: dropdown

The simulation script does not print a period, so the model has to compute one. Claude
Haiku 5.5, with the same system prompt and only a file reader and a shell, listed the
folder, read `run_solar_system.py` and the project notes, ran the 200-year simulation
(about 5 seconds), then wrote a few lines of NumPy on the saved `solar_system.npz`: **365.36
days**, from both the spacing of Earth's successive revolutions and a linear fit to its
angle. It noticed that this is 0.1 day longer than the sidereal year (365.256 days), ran a
Sun-plus-Earth simulation to show the other planets are not the cause (365.37 days), and
said it had not found the reason. Eight model calls, about 35 seconds, under one US cent.

The reason is in the initial conditions. `nbody/ephemeris.py` starts the Earth from the
Earth's own position and velocity, not the Earth-Moon barycentre, so the Moon's monthly tug
(4 × 10⁻⁴ of the orbital speed) is frozen into the starting velocity. Starting from the
Earth-Moon barycentre gives 365.28 days over a 20-year run.

So the right answer for this code is about 365.36 days. An agent that says 365.25 has
answered from memory, not from your simulation.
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

:::{note} What happened when we ran it
:class: dropdown

The folder holds 15 Python files, 29 kB in all. Claude Haiku 5.5 listed them, then asked
for all 15 in a single reply: one model call, fifteen `read_file` calls, and all fifteen
results sent back together in one message. The input went from about 4,800 tokens to
23,600 between those two calls, and the final explanation (9,500 characters, file by
file with line numbers) cost about 15,000 output tokens, 8,800 of them thinking. About
a minute and one US cent. These counts include about 3,500 tokens of the harness used for
the run; your mini agent's first call starts smaller, a few hundred tokens of system
prompt and tool descriptions.
:::

## If you are ahead

4.5 and 4.6 are for pairs who finish early; everyone meets again at 4.7.

### 4.5 Permissions are a few lines of code

Your mini agent asks before running any shell command. Real harnesses do the same thing
with more care: allow-lists, deny-lists, per-folder rules, sandboxes.

:::{tip} Try it
```text
Change mini_agent.py so that commands from an allow-list (ls, cat, wc, head, grep, and running the simulation) run without asking, and every other command asks me first. Then explain what a confused or malicious model could still do with only those commands.
```
**Look at:** the answer to the last question. "Safe" commands can still read secrets and
send them to the model provider.
:::

### 4.6 A memory file is just text at the top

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
keeps the chapter. **Proposed:** 4.5 and 4.6 become the "If you are ahead" block, as laid
out above; 4.7 stays for everyone. Neither was run.
:::
