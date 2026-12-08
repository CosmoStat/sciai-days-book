---
title: 7. Skills, MCP and subagents
short_title: 7. Skills, MCP, subagents
---

:::{seealso} Sources and credit
Skills and MCP rework Parts 4 and 5 of Guilhem Lavaux's lecture *Working well with coding
agents: habits, Skills and MCP* (GDR CoPhy Tools, IAP, 1 December 2026), including his
"Skill, MCP, or just a CLI?" rule and supply-chain advice, and habit 8 on subagents.
Hooks, delegation, teams and workflows come from Cail Daley's talks (Heraklion,
18 September 2026; IAP, 2 December 2026).
:::

By now you have explained some things to your agent several times: how to run the tests,
how to make the energy plot, what counts as a pass. This chapter is about packaging that
know-how so it loads only when needed (**skills**), plugging live tools into the agent
(**MCP**), and handing scoped work to helpers with their own context (**subagents**).

## 7.1 Skills: know-how that loads on demand

Putting every procedure in the memory file means paying for all of it on every turn. A
**skill** is a folder with a `SKILL.md` file: a short **description** that sits in the
context permanently, and a **body** (instructions, plus any scripts and reference files)
that loads only when the agent decides the description matches what you asked. Agent
Skills is an open format, read by Claude Code, Codex, OpenCode, Gemini CLI, Copilot and
others; skills live in the project (for example `.agents/skills/`, `.claude/skills/`) or
in your home folder, and can be shared through a git repository.

```{figure} ../figures/after-lavaux-skill.svg
:label: fig-skill
:alt: A skill folder whose name and description sit in the context every turn, while its body loads only on demand
Anatomy of a skill. Only the name and description cost context on every turn; the body is read when a request matches, and the script does the deterministic part without being read at all. Redrawn after Guilhem Lavaux, *Working well with coding agents* (GDR CoPhy Tools, IAP, 1 Dec 2026).
```

Good skills are short and imperative, put deterministic steps in a script, and have a
description written the way a user would ask ("check the simulation", "make this figure
paper-ready"). The description is the trigger: test that it fires when it should and
stays quiet when it should not.

:::{tip} Try it
```text
Create an Agent Skill for this project in .agents/skills/nbody-check/ (a folder with a SKILL.md that has a name and a description in its front matter, and a short body): when asked to check the simulation, it runs the tests, makes the energy-error plot, and reports pass or fail with the numbers. Keep the deterministic part in a script. Then add one line to AGENTS.md saying to use this skill when asked to check the simulation, and if this harness looks for skills in another folder, link that folder to this one.
```
**Look at:** the description in `SKILL.md`. Is it how you would ask? Your harness may
look for skills in a different folder (`.claude/skills/`, `.opencode/skills/`); ask it
where, and move or link the folder if needed.
:::

:::{note} What happened when we ran it
:class: dropdown

The skill came back as `SKILL.md` plus a script that runs the tests, measures the four numbers, remakes the plot, and prints PASS or FAIL per check with an overall verdict (about 9 seconds). But a fresh session asked to "check the simulation" did **not** find it: that harness (Claude Code) looks in `.claude/skills/`, not `.agents/skills/`. Adding a line to `AGENTS.md` and linking the folder fixed it, which is why the prompt above asks for both.
:::

:::{tip} Try it
Start a fresh session, so that the skill is discovered at startup, and ask in your own
words:

```text
Check the simulation.
```
**Look at:** whether your harness says it loaded the skill. Then make the description
vague ("does stuff with plots") and try again: does it still fire?
:::

:::{note} What happened when we ran it
:class: dropdown

After the fix, a fresh session found the skill through `AGENTS.md`, ran it, and reported PASS with the same numbers as in 6.2.
:::

:::{danger} Skills are code
A skill from the internet contains instructions your agent will follow and scripts that
run with your rights. Read it before installing it, pin a version, and prefer your
group's own repository: the same reflex as before `pip install some-random-package`.
:::

## 7.2 MCP: plugging live tools in

The **Model Context Protocol** (MCP) is a standard way to expose tools to any agent: write
a small server once, and every MCP-capable harness can call it. A server offers *tools*
(actions), *resources* (data to read) and *prompts* (templates), over a local process or
HTTP. Useful servers exist for git and GitHub, documentation search, databases, browsers,
office suites. An MCP server's tool descriptions sit in the context like any other tool's,
so install what you use, not everything you find.

```{figure} ../figures/after-lavaux-mcp.svg
:label: fig-mcp
:alt: Three MCP clients connected to three MCP servers through one protocol
One protocol between any agent and any tool: write a server once, and every MCP-capable harness can call it. Redrawn after Guilhem Lavaux, *Working well with coding agents* (GDR CoPhy Tools, IAP, 1 Dec 2026).
```

Which to use when:

| Need | Use | Example |
|---|---|---|
| Know-how, a procedure, conventions | A skill | `nbody-check` |
| Live access to data, a service, an application | An MCP server | an ephemeris service, a lab database |
| A command-line tool already exists | Just let the agent run it | `git`, `pytest` (plus a skill on how) |

### If you are ahead: write your own MCP server

:::{tip} Try it
```text
Write a minimal MCP server in Python (one file, using the official mcp package) with one tool: given a planet name and a date, return its heliocentric position and velocity in AU and AU/year from astropy's built-in ephemeris. Test it by hand first with the MCP inspector (its --cli mode needs no browser), then tell me the one command that registers it with the harness you are running in. Don't register it yet.
```
**Look at:** the tool's docstring: it is what the model reads to decide when to call it.
Then register it, start a fresh session, ask a question that needs it, and check two
things: did the agent call the tool, and did it add anything to the tool's answer from
memory?
:::

:::{note} What happened when we ran it
:class: dropdown

Claude Code (Sonnet 5.5) wrote `planet_mcp.py`, 50 lines with its dependencies declared at
the top so that `uv run planet_mcp.py` installs them (`mcp` 2.3, astropy 8.0). It took about
a minute and a half and 30 US cents. It tested the server with
`npx @modelcontextprotocol/inspector --cli`, checked all eight planets against the
project's own `nbody/ephemeris.py`, and fixed one thing it found: a date like `tomorrow`
first came back as a bare "Error executing tool", so it made the error say the date must be
ISO 8601. It chose the J2000 ecliptic frame to match the simulation, read dates as TDB, and
put the ephemeris's valid date ranges in the docstring. The registration command it gave
was `claude mcp add planets -- uv run /path/to/planet_mcp.py`.

Registered, a fresh session was asked *"How far is Mars from the Sun on 22 February 2027,
and how fast is it moving relative to the Sun, in km/s? Is it near perihelion or
aphelion?"* It called `planet_state(mars, 2027-02-22)` once and answered 1.6655 AU and
21.98 km/s, both correct from the tool's vectors. It added one thing from memory: Mars's
perihelion and aphelion distances (1.381 and 1.666 AU), to say it was close to aphelion.
It also worked out from the tool's radial velocity that aphelion comes about 11 days
later, around 5 March, and said this was its own estimate. Both check out: the same
ephemeris puts aphelion on 5 March 2027.
:::

:::{dropdown} Reference version
[`planet_mcp.py`](../files/planet_mcp.py), as written in that run. Run it with
`uv run planet_mcp.py`; register it with your harness's command, for example
`claude mcp add planets -- uv run /full/path/to/planet_mcp.py`.

```{literalinclude} ../files/planet_mcp.py
:language: python
```
:::

:::{warning} TODO (organisers)
Run the prompt in each harness and adjust; it has been run in Claude Code only. Decide
whether MCP stays on Day 1 or becomes an "if you are ahead" block. **Proposed:** keep the
explanation and the table above for everyone, and make writing a server the "If you are
ahead" block, as laid out here.
:::

## 7.3 Subagents: scoped work in a fresh context

A subagent works in its own context and returns a summary or a diff
([chapter 3](03-how-it-works.md) explains why that is cheap). The main session holds the
conversation with you and integrates the results. Good uses: broad searches ("every place
we compute the energy"), independent pieces of work in parallel, and **review** by a
context that did not write the code. Bad uses: a subagent for a one-line edit, ten
subagents when one would do, and trusting a summary you did not check.

```{figure} ../figures/talk-delegation.svg
:label: fig-delegation
:alt: You talk to an agent, which sends a scoped brief to a sub-agent in a fresh context and gets back a summary or diff
Delegation. The main session keeps the conversation with you; the sub-agent gets a brief, works in its own fresh context, and returns only a summary or a diff. From Cail Daley's talk, IAP, Dec 2026.
```

:::{tip} Try it
```text
Use a subagent with a fresh context and this brief: "Review the N-body code in this folder for physics and numerical bugs. Return at most ten lines." Then tell me what it found and whether you agree.
```
**Look at:** whether the main agent checked the subagent's claims or simply relayed them.
:::

:::{note} What happened when we ran it
:class: dropdown

The subagent found no physics bugs: it checked force signs, the energy, both integrators, G, the frame rotation, the masses and the centre-of-mass correction. It confirmed the Mercury drift and measured it at a smaller step, noted that total energy hides Mercury's error, and flagged that `AGENTS.md` and `HANDOFF.md` were out of date. Ten lines, and none of the reading it did ended up in the main session's context.
:::

## 7.4 Beyond: hooks, teams and workflows

A few more pieces exist in most harnesses; you do not need them today, but you will meet
them.

- **Hooks** run your own code at fixed moments: at session start (say, to print whether
  the branch is behind the remote), before a tool call (to block a destructive command),
  after an edit (to run a linter or the tests).
- **Teams**: a lead session that coordinates several workers while they run, and can
  clarify, interrupt and redirect, rather than firing a brief and waiting.
- **Workflows**: a script, often written by the agent for the task, that fans out several
  candidate approaches in parallel, or loops implement → review until the checks pass.
- **Model choice**: a strong model for judgment (design, debugging, review), a small cheap
  one for chores (renames, boilerplate, bulk searching). A strong lead with cheap workers
  is a common pattern; it is not automatically cheaper.

```{figure} ../figures/talk-workflow.svg
:label: fig-workflow
:alt: A task fans out to three candidates, which merge into a plan, then an implement and review loop until checks pass
A workflow, generated for the task: fan out candidate approaches, plan from what they find, then loop implement and review until the checks pass. From Cail Daley's talks, Heraklion, Sept 2026, and IAP, Dec 2026.
```

:::{tip} Try it (discussion)
Which of your own repeated procedures would make a good skill? Which tool or database in
your lab would you want as an MCP server? Write one of each on a card for the hackathon.
:::
