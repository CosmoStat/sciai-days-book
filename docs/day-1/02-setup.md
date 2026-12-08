---
title: 2. Setup
short_title: 2. Setup
---

:::{seealso} Sources and credit
The free-service options and the OpenCode install steps come from Guilhem Lavaux's
lecture *Working well with coding agents* (GDR CoPhy Tools, 1 December 2026; checked by
him in late November 2026). The permissions advice in 2.5 adapts his "habit 7".
:::

The goal of this session: everyone has a coding agent running in a folder on their own
laptop, and the Earth is going round the Sun. Organisers walk around; if you get stuck,
put a hand up or ask your neighbour.

:::{warning} TODO (organisers)
Re-run every install command on this page on clean macOS, Linux and Windows machines the
week before the workshop: tools change their install instructions often.
:::

(setup-access)=
## 2.1 Pick your path

The workshop is **harness-agnostic**: use whatever you already have. A *harness* is the
program that runs the model in a loop and gives it tools; Claude Code, Codex, OpenCode,
Pi and Copilot are all harnesses. Different harnesses at the same table is fine and
useful.

| If you have… | Use |
|---|---|
| A Claude subscription (Pro, Max, Team) | Claude Code |
| A ChatGPT subscription (Plus, Pro, Team) | Codex |
| GitHub Copilot | The Copilot CLI |
| Nothing | An API key from the workshop (proposed: Anthropic), in Pi or Claude Code |
| Curiosity about free models (toy code only) | OpenCode with a free model |

:::{warning} TODO (organisers): access for participants without a subscription
The plan is API credits for an open model, used through Pi. Which provider, which model,
how keys are handed out, and the budget per person are not settled (estimates on
6 October ranged from 5–10 € to about 25 € per person, depending on the model). Also
open: whether Albert API, the French State's free inference service for public servants
who can log in with ProConnect, accepts CEA staff.

**Proposed:** an Anthropic API key handed out on the day and paid for by the workshop,
used in Pi or Claude Code, with Claude Sonnet 5.5 as the default model and Opus 5.5 for
harder reasoning. The instructions below are written for that case.
:::

**With an API key from the workshop** (as proposed above): an API key is a secret string
that lets a program call the model directly and bills the workshop's account per token. Pi
and Claude Code both accept an Anthropic key. Put it in your terminal's environment before
you start the harness:

```bash
export ANTHROPIC_API_KEY=...   # paste the key you were given
```

On Windows PowerShell the same line is `$env:ANTHROPIC_API_KEY = "..."`. The variable
lasts as long as that terminal window; open a new window and you need to set it again.
Treat the key like a password: do not commit it to git or paste it into a prompt.

With the key, the proposed model is **Claude Sonnet 5.5** (`claude-sonnet-5-5`) for the
day's work: it is fast, strong at coding, and half the price of Opus. Switch to **Claude Opus 5.5**
(`claude-opus-5-5`) when a problem needs harder reasoning, for example a review in
[Verification](06-verification.md). The install tabs below show how to choose each.

Everyone, whatever the path: Python 3.11 or later with `numpy`, `matplotlib`, `astropy`,
`pytest` and `hypothesis` should already be installed, and so should the Lightcone tools
for [chapter 9](09-lightcone.md) (see [Before you arrive](#before-you-arrive)).

:::{warning} TODO (organisers): install packages in advance
While this book was written, downloads from the Python package index ran at about 40 kB/s
on the lab network, and installing astropy took several minutes. [Before you
arrive](#before-you-arrive) asks participants to install the packages in advance;
still open: a local mirror for those who did not.
:::

:::{danger} Free tiers and your data
Some free tiers log prompts or use them for training. On a free model, work only on toy
code and public data. Never send unpublished data, referee reports or proposals to a
service whose retention policy you have not checked.
:::

(setup-install)=
## 2.2 Install

Pick the tab for your harness. Each one installs the tool, checks that it runs, and says
how to start it. You start it for real in 2.3, from inside your working folder.

::::{tab-set}
:::{tab-item} Claude Code
```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```
On Windows PowerShell: `irm https://claude.ai/install.ps1 | iex`.

**With a Claude subscription:** start it with `claude`; the first run opens a browser to
log in.

**With the workshop key:** set `ANTHROPIC_API_KEY` as in 2.1, then start it with

```bash
claude --model sonnet
```

If it asks whether to use the API key it found in your environment, answer yes. Inside a
session, `/model opus` switches to Opus 5.5 and `/model sonnet` switches back.
:::
:::{tab-item} Codex
```bash
npm install -g @openai/codex
codex --version
```
Start it with `codex`; the first run asks you to sign in with your ChatGPT account.
:::
:::{tab-item} OpenCode
```bash
curl -fsSL https://opencode.ai/v2/install | bash
opencode --version
```
Start it with `opencode`, type `/models` and pick a model whose name ends in `-free`. No
account is needed. Free models are rate-limited, and not all of them handle tools well.
:::
:::{tab-item} Pi
[Pi](https://pi.dev) is a small, open-source coding agent that works with many model
providers.

```bash
curl -fsSL https://pi.dev/install.sh | sh
pi --version
```
On Windows PowerShell: `irm https://pi.dev/install.ps1 | iex`. If you already have
Node.js 22.19 or later, `npm install -g --ignore-scripts @earendil-works/pi-coding-agent`
does the same.

Set `ANTHROPIC_API_KEY` as in 2.1, then start it with

```bash
pi --model anthropic/claude-sonnet-5-5
```

Inside a session, `/model` (or Ctrl+L) opens the model picker: choose
`claude-opus-5-5` for harder reasoning. `pi --list-models anthropic` lists every
Anthropic model your key can use.
:::
:::{tab-item} Copilot
The Copilot CLI is GitHub Copilot's coding agent for the terminal, included in Copilot
subscriptions.

```bash
npm install -g @github/copilot
copilot --version
```
This needs Node.js 22 or later. Without Node, use `brew install --cask copilot-cli`
(macOS, Linux) or `winget install GitHub.Copilot` (Windows).

Start it with `copilot`. If you are not logged in, type `/login` and follow the GitHub
sign-in. `/model` chooses the model for the session; pick one of the strongest on the
list.

If you prefer to stay in VS Code, choose **Agent** in the Copilot Chat view's agent
picker: the prompts in this book work there too.
:::
::::

## 2.3 A working folder under git

Agents edit files quickly. **Git**, the version-control tool, makes every change visible
and every mistake cheap to undo. Make one folder for the project and put it under git
before the agent touches anything:

```bash
mkdir solar-system && cd solar-system
git init
```

Then start your harness *from inside that folder*: the agent works in the folder it was
started in. If you have never used git, that is fine. You can ask the agent to do the git
parts and to explain what it did.

:::{tip} Try it
```text
Hello! Tell me which model you are, which program is running you, and which tools you can use (for example reading files, running shell commands, searching the web). Then create a README.md that says in one line that this folder is a solar system simulation built during a workshop, and commit it to git. Show me the git log afterwards.
```
**Look at:** the commands it ran (most harnesses show them). You typed no git command,
but you can see every one it used. If it says it cannot run commands or write files, your
harness is in a chat-only or read-only mode: ask your neighbour.
:::

## 2.4 The Earth goes round the Sun

Now the request you gave a chat tool in [Setting the stage](01-setting-the-stage.md), to
an agent that can write files and run code.

:::{tip} Try it
```text
Create a small Python project in this folder for simulating the solar system with Newtonian gravity. Start with just the Sun and the Earth: put the Earth on a circular orbit at 1 AU, integrate its motion for 3 years with a simple, standard integration method, and save a plot of the orbit to orbit.png. Use units of AU, years and solar masses. Install any packages you need in a virtual environment in this folder. Run it and tell me what you see.
```
**Look at:** open `orbit.png` yourself. Is the orbit closed, or does it spiral? Which
integration method did it choose, and did it say why? Compare with the chat tool's answer.
:::

```{figure} ../figures/thread-01-two-body.png
:label: fig-two-body
:alt: The Earth's orbit around the Sun over three years
The first result: the Earth on a closed circular orbit at 1 AU, three years of one-day leapfrog steps.
```

:::{note} What happened when we ran it
:class: dropdown

The agent chose a kick-drift-kick **leapfrog** integrator, set G = 4π² (natural in AU, years and solar masses), and took 1,096 one-day steps. The Earth–Sun distance stayed between 1.000000 and 1.000148 AU over three years: a clean circle ([](#fig-two-body)). The small wobble comes from how the integrator starts, not from physics. A weaker model may pick forward Euler, whose orbit visibly spirals outward even in three years.
:::

## 2.5 Permissions: what the agent may do without asking

The agent runs commands **with your rights on your computer**. Every harness has a way of
asking before risky actions (deleting files, unfamiliar commands, network access) and a
way of approving things permanently. The details differ; the principle does not: give it
only what the task needs.

- Keep confirmation on for anything that deletes, pushes, or sends.
- Allow-list commands that are safe and repeated, such as running your tests.
- Use "approve everything" modes only inside a container or a throw-away virtual machine,
  never in your home folder next to SSH keys and cluster credentials.
- Text the agent reads (web pages, README files, tool output) is data, not instructions.
  A web page can contain text written to manipulate an agent.

:::{tip} Try it
```text
Before you do anything else in this project: list every command you ran so far, say which ones needed my permission and which did not, and explain where this harness keeps the rules for what you may do without asking.
```
**Look at:** find those settings yourself. Decide which commands you would allow
permanently for this project (running the simulation? installing packages?) and which you
want to approve each time.
:::

## 2.6 If you are ahead

:::{tip} Try it
```text
Make the plot nicer: equal aspect ratio, the Sun marked at the centre, axes labelled in AU, and a title that says which integration method was used and the time step. Then commit, with a message that says what changed.
```
**Look at:** whether it ran the script again and checked the new plot, or only edited
the code.
:::
