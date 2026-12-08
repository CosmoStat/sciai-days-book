---
title: Source talks
short_title: The decks
---

The Day 1 chapters rework three talks given in late 2026. Here are the originals, in full,
for anyone who wants the source rather than our retelling. Every chapter says which parts
it draws on.

## Working well with coding agents: habits, Skills and MCP

**Guilhem Lavaux** (Institut d'Astrophysique de Paris, CNRS & Sorbonne Université). GDR
CoPhy Tools workshop, IAP, 1 December 2026. Part 1 summarises and adapts **Guillaume
Tcherniatinsky**'s seminar *Chatbots & coding assistants: a glimpse inside the black box*
(AG IA seminar, IAP, 5 October 2026); the slides marked "after G. Tcherniatinsky" adapt his
figures.

Six parts: what an agent really is (tokens, attention, the KV cache, the agentic loop,
prompt caching); eleven good habits and when not to use an agent; unit tests as the
agent's feedback loop; Agent Skills; MCP; and his own workflow, with tutorials on free
services (Albert API, OpenCode with free models, OpenRouter, ollama).

- Slides (PDF): [Agents_habits.pdf](https://indico.aquila-consortium.org/event/2/contributions/135/attachments/2/2/Agents_habits.pdf) on the workshop's Indico page, or [a copy here](../files/Agents_habits.pdf)
- Tutorials: [s.guilhem-lavaux.eu/cophy-tools-tuto-2026](https://s.guilhem-lavaux.eu/cophy-tools-tuto-2026)
- Workshop programme: [indico.aquila-consortium.org/event/2](https://indico.aquila-consortium.org/event/2/)

:::{iframe} https://cosmostat.github.io/sciai-days-book/files/Agents_habits.pdf
:width: 100%
:::

## Scaling Scientific Labor with Agentic Engineering

**Cail Daley** (CosmoStat, CEA Paris-Saclay). Closing keynote, FORTH Workshop on
Physics-Informed Machine Learning, Heraklion, 18 September 2026.

Capabilities and falling costs; from oracles to agents; harnesses, context as RAM, prompt
caching; skills, hooks, subagents, teams and workflows; a live tutorial measuring dark
energy from supernovae with Lightcone; then the practices: talking to the model, writing
everything down, iterating on long work, HTML reports, reading code, becoming a project
manager, and which kinds of scientific labour scale.

- Slides (web, use the arrow keys): [cailmdaley.github.io/talks/2609_FORTH_Crete](https://cailmdaley.github.io/talks/2609_FORTH_Crete/)

:::{iframe} https://cailmdaley.github.io/talks/2609_FORTH_Crete/
:width: 100%
:::

## Scaling Scientific Labor with Agentic Engineering and Lightcone Research

**Cail Daley**. GDR CoPhy Tools workshop, IAP, 2 December 2026, the morning after
Lavaux's lecture and built to follow it.

Part 1: which research scales with agents, and the practices emerging in response
(delegation and teams, wikis and "dreaming", multiplayer research, project management,
property tests, simulations as verifiable environments, agentic unit tests). Part 2:
Lightcone Research, with two hands-on tutorials (Union2.1 supernovae from scratch;
exploring and modifying the UNIONS-3500 B-mode paper).

- Slides (web): [cailmdaley.github.io/talks/2612_IAP_Tools_WG](https://cailmdaley.github.io/talks/2612_IAP_Tools_WG/)
- Archive with the tutorial material: `talk.zip` on the [workshop page](https://indico.aquila-consortium.org/event/2/)

:::{iframe} https://cailmdaley.github.io/talks/2612_IAP_Tools_WG/
:width: 100%
:::

:::{warning} TODO (organisers)
A link to Guillaume Tcherniatinsky's seminar slides, if he is happy to share them.
:::

## Also used

- *Agent Loops: Software Engineering in 2026*, CosmoStat tutorial by Cail Daley, François
  Lanusse and Calum Murray: [github.com/CosmoStat/Tutorials](https://github.com/CosmoStat/Tutorials/blob/tutorial/agent-loops/README.md).
- S. Raschka, *Build a Large Language Model (From Scratch)*, Manning, 2024, and
  [github.com/rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch).
- [Agent Skills](https://agentskills.io) and the [Model Context Protocol](https://modelcontextprotocol.io).
