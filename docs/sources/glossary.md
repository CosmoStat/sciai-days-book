---
title: Glossary
---

Agent (coding agent)
: A language model in a loop with tools: it reads files, runs commands, reads the results,
  and decides what to do next until it thinks the task is done.

Harness
: The program that runs the loop: sends requests to the model, runs the tools it asks
  for, manages permissions and context. Claude Code, Codex, OpenCode, Pi and Copilot are
  harnesses.

Model
: The trained neural network that predicts the next token. It runs on the provider's
  servers, a lab server, or your laptop.

Token
: The unit text is cut into: about three quarters of an English word. Everything is
  billed and limited in tokens.

Context, context window
: Everything the model sees on a turn: instructions, tool descriptions, memory file, the
  whole conversation, every tool output. The window is the maximum size, between about
  128k and 1M tokens.

Compaction
: When the context is full, replacing the history with a summary. Lossy.

KV cache, prompt cache
: Stored intermediate results for a prefix of tokens. Providers reuse them between turns
  when a request starts with exactly the same tokens, at about a tenth of the price.

Tool, tool call
: A function the harness offers the model (read a file, run a command). The model writes a
  structured request; the harness runs it and returns the output.

Memory file
: `AGENTS.md`, `CLAUDE.md`: a project file the harness pastes into the context at the
  start of every session.

Skill
: A folder with a `SKILL.md` whose short description is always in context and whose body
  (instructions, scripts) loads only when needed. An open format read by most harnesses.

MCP (Model Context Protocol)
: A standard for exposing tools and data to any agent through a small server.

Subagent
: A second model instance with its own fresh context and a scoped brief, returning a
  summary.

Plan mode
: A harness mode in which the agent proposes a plan without editing anything.

Mutation testing
: Breaking code on purpose to check that the tests notice.

Property-based test
: A test that states an invariant and lets a library generate many random inputs to look
  for a counterexample.

Lightcone, ASTRA
: An open project for recording which inputs, decisions and code produced each result of
  an analysis; ASTRA is its specification. See [chapter 9](../day-1/09-lightcone.md).
