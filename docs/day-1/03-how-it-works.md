---
title: 3. How it works, briefly
short_title: 3. How it works
---

:::{seealso} Sources and credit
This chapter reworks Part 1 of Guilhem Lavaux's lecture *Working well with coding agents:
habits, Skills and MCP* (GDR CoPhy Tools, IAP, 1 December 2026), which itself summarises
and adapts Guillaume Tcherniatinsky's seminar *Chatbots & coding assistants: a glimpse
inside the black box* (AG IA, IAP, 5 October 2026). The transformer and KV-cache
explanations follow S. Raschka, *Build a Large Language Model (From Scratch)* (Manning,
2024). "Context is like RAM" and the cost accounting come from Cail Daley's talks
(Heraklion, 18 September 2026; IAP, 2 December 2026).
:::

Just enough mechanics to explain two things you will notice all day: **how the agent
behaves** (why it forgets, why it gets worse in long sessions, why it sounds sure when it
is wrong) and **what it costs** (why a long session is expensive, why some habits make it
cheaper). No equations needed.

## 3.1 Text becomes tokens

A language model does not see letters or words. Text is cut into **tokens**: common words
are one token, rarer words are split into pieces, and numbers and code are often split in
surprising places. Each token is an entry in a fixed vocabulary of tens of thousands.

Rules of thumb worth remembering:

- one token is about three quarters of an English word;
- a 1,000-line source file is roughly 10,000 tokens;
- the **context window**, the most text a model can consider at once, is between about
  128,000 and 1,000,000 tokens for current coding models.

Everything is billed and limited in tokens: what you send, what it reads, what it writes.

:::{tip} Try it
```text
How many tokens is each file in this project, roughly? How many tokens would it cost you to read the whole project once, and how does that compare with your context window?
```
**Look at:** how it estimated. Did it count characters and divide, use a tokenizer, or
guess? The answer sets the scale for everything else today: the whole project is still a
tiny fraction of the window.
:::

:::{note} What happened when we ran it
:class: dropdown

The agent estimated about four characters per token: the simulation script was about 460 tokens, and the whole project about 1,500 tokens, under 1% of a 200,000-token window. The plot would be about 11,000 tokens if read as text but about 1,000 as an image, and the virtual environment (90 MB) is never read. The lesson is the 1%: the cost of a session is the conversation and tool output, not the code. Tell the agent not to read `.venv` or data files.
:::

## 3.2 Predict one token, append it, repeat

The model itself is a fixed function. It takes the sequence of tokens so far and returns a
score for every possible next token. The program running it turns the scores into
probabilities, **draws** one token at random, weighted by those probabilities, appends it,
and calls the model again. A whole answer is this loop, one token at a time.


```{figure} ../figures/after-lavaux-next-token.svg
:label: fig-next-token
:alt: Tokens go into the model, which scores every possible next token; one is drawn and appended
One step of generation. The model only ever scores the next token; the randomness is in the draw, and the drawn token becomes part of the input for the next step. Redrawn after Guilhem Lavaux, *Working well with coding agents* (GDR CoPhy Tools, IAP, 1 Dec 2026), after Guillaume Tcherniatinsky (AG IA seminar, IAP, 5 Oct 2026).
```
Two consequences:

- The same prompt can give different answers, because of the random draw.
- The model was trained to continue text plausibly, not to be correct. A plausible
  citation, a plausible orbital period, or a plausible "all tests pass" comes out of
  exactly the same process as a true one.

:::{tip} Try it
```text
Without running any code and without looking anything up: what is the orbital period of Neptune in days, to five significant figures, and what is the mass of Ceres in solar masses? Then say how confident you are in each, and check both against a source you can actually read.
```
**Look at:** whether the confidence it states matches how far off it was. A fluent answer
is not evidence of a correct one.
:::

## 3.3 Attention looks back, and that makes caching possible

Inside the model, each token's internal vector is refined many times by looking at the
tokens **before** it. This is attention: each token asks a question (a *query*), every
earlier token offers an answer (a *key*) and a payload (a *value*), and the token mixes in
the values of the earlier tokens that answer its question best. Tokens never look forward.


```{figure} ../figures/after-lavaux-attention.svg
:label: fig-attention
:alt: A lower-triangular table of attention weights for the tokens Time, flies, fast
Attention weights for three tokens (illustrative values). Each row is a token asking, each column a token answering; everything above the diagonal is masked. Appending a token adds a row and changes no earlier row, which is why the earlier keys and values can be kept. Redrawn after Guilhem Lavaux, *Working well with coding agents* (GDR CoPhy Tools, IAP, 1 Dec 2026), after S. Raschka, *Build a Large Language Model (From Scratch)*.
```
That one-way rule has an important consequence. When a new token is appended, the
computations for all earlier tokens are unchanged; only the new token needs new work, and
it needs the keys and values of everything before it. So the program keeps those keys and
values in memory, the **KV cache**, instead of recomputing them. The cache stays valid only
while every earlier token is exactly the same.

:::{tip} Try it (if you are curious)
```text
Using only numpy, write a short script that implements causal self-attention on 5 random token vectors of dimension 8 (random query, key and value matrices are fine). Append a 6th token and show numerically that the first 5 output rows do not change. Then change the 2nd token instead and show which output rows change. Explain the result in three sentences for a physicist who has never seen a transformer.
```
**Look at:** changing an early token changes every row after it. Keep that picture for
prompt caching in 3.5.
:::

## 3.4 The harness and the agentic loop

A coding agent is the model plus a **harness**: the program on your machine that sends
requests to the model, shows you its replies, and, when the model asks for it, runs a
**tool** (read a file, edit a file, run a shell command, fetch a web page) and sends the
result back. The model may run anywhere: on the provider's servers, a lab server, or your
laptop. The harness is what you install; the model is what you pay for.

At each turn the model reads the **whole context**:

1. the harness's system prompt (how to behave, how to use tools);
2. a description of every tool it can call;
3. the project memory file, if there is one (`AGENTS.md`, `CLAUDE.md`);
4. every previous turn: your messages, its replies, every tool call and every tool output;
5. your new message.

If its reply contains tool calls, the harness runs them, appends the outputs, and calls
the model again. When a reply contains no tool call, the turn ends and control comes back
to you. Three words from you ("fix the tests") can become dozens of tool calls and tens of
thousands of tokens of file contents and command output.


```{figure} ../figures/after-lavaux-agentic-loop.svg
:label: fig-agentic-loop
:alt: You, the coding agent, the model and the tools, connected in a loop
The agentic loop. Follow the arrows from your prompt: the harness sends the whole context to the model, runs the tool calls it asks for, appends their output, and goes round again until the model replies without a tool call. Redrawn after Guilhem Lavaux, *Working well with coding agents* (GDR CoPhy Tools, IAP, 1 Dec 2026), after Guillaume Tcherniatinsky (AG IA seminar, IAP, 5 Oct 2026).
```
Context behaves like a computer's **RAM**: a finite working space that every file read and
every command output fills, with no way to free a piece of it in the middle of a session.
When it is full, the harness **compacts**: it replaces the history with a summary. That
summary is lossy; exact numbers, caveats and decisions are what it tends to drop.


```{figure} ../figures/talk-context-compaction.svg
:label: fig-context
:alt: A session context filling with blocks, then compacted into a summary in a fresh context
Context as working memory. Every message, reply, tool output and file read is appended; nothing can be freed mid-session. Compaction replaces the history with a summary: what is not in the summary, or written to a file, is gone. From Cail Daley's talk, IAP, Dec 2026.
```
:::{tip} Try it
```text
Describe as concretely as you can what is in your context right now: the instructions from the program running you, the tools described to you, whether a project memory file was loaded, and roughly how many tokens our conversation has used. Say which parts you can see directly and which you are guessing.
```
**Look at:** compare its estimate with your harness's own counter, if it has one (often in
the status line, or a command such as `/context`, `/status` or `/cost`). Agents are often
vague or wrong about their own context.
:::

## 3.5 Every turn resends everything, at a discount

The model keeps no state between turns: turn 30 sends turns 1 to 29 again, in full.
Without a cache, that history would be recomputed every turn, and a long session would
cost roughly the square of its length.

Providers therefore keep the KV cache of recent requests for a few minutes (five is a
common default) and reuse it when a new request **starts with exactly the same tokens**.
Reading from the cache is typically about ten times cheaper than processing fresh input;
writing to it costs a little more than fresh input; output is the most expensive of all.

| | Relative price |
|---|---|
| Fresh input | 1 |
| Input written to the cache | about 1.25 |
| Input read from the cache | about 0.1 |
| Output (what the model writes) | about 5 |

A worked example: a 30-turn session that starts with 20,000 tokens of instructions and
files, then adds 10,000 tokens of new reading and writes 2,000 tokens each turn, ends at
about 370,000 tokens of context. Summed over the session, it costs about **five times
less** with a warm cache than without.

The cache matches a **prefix**. Change one early token (switch model, add a tool, edit
the memory file mid-session) and everything after it is recomputed at full price. Pause
longer than the cache lifetime and the next turn pays full price for the whole history
once.


```{figure} ../figures/after-lavaux-prefix-cache.svg
:label: fig-prefix-cache
:alt: Three requests drawn as segmented bars, showing which segments are read from the cache
The cache matches a prefix. Turn 30 pays full price only for what is new; editing the memory file mid-session invalidates everything after it, so the whole conversation is processed again at full price. Redrawn after Guilhem Lavaux, *Working well with coding agents* (GDR CoPhy Tools, IAP, 1 Dec 2026).
```
:::{tip} Try it
```text
Using this conversation as the example, explain which part of my next message will probably be read from the provider's prompt cache and which part will be processed fresh. Then list five things I could do in this session that would make the next turn much more expensive, and why.
```
**Look at:** whether its list includes switching model, adding tools, editing the memory
file, and a long break. If your harness shows cost or cache statistics, check them before
and after the coffee break.
:::

## 3.6 Why subagents cache well

Most harnesses can launch a **subagent**: a second instance of the model with its own
fresh context and a short brief, which works on its own and returns only a summary. Two
reasons this is cheap:

- The subagent's context starts with the same system prompt and tool descriptions as
  every other subagent of its kind, so that prefix is usually already cached.
- The bulky work (reading twenty files to find something) happens in the subagent's
  context and is thrown away afterwards. The main session grows only by the summary, so
  its cache stays warm and its context stays small.

The price is that the subagent reads things the main session never sees, and a summary is
not proof. Subagents pay off for broad searches and independent work, not for a one-line
edit. [Chapter 7](07-extending.md) uses one on the solar system.

:::{tip} Try it
```text
If you can launch subagents (helper agents with their own context), use one to find out where Python's own standard library, as installed on this computer, implements the square root function and which of its modules use it, and return a ten-line summary. Afterwards tell me how much of that work ended up in your own context. If you cannot launch subagents, say so and explain how you would do the task instead.
```
**Look at:** whether your harness has subagents at all, and how the main session's context
counter moved compared with doing the search directly.
:::

## 3.7 The four facts, again

The mechanics explain the four facts from [Setting the stage](01-setting-the-stage.md):

- **Context is expensive and dilutes attention.** Small, focused sessions give better
  answers and cost less. → [Context](05-context.md)
- **Probable, not true.** The output needs checking, and the agent needs a way to check
  itself. → [Verification](06-verification.md)
- **Your context leaves home.** Everything it reads goes to the provider; its tools run
  with your rights. → [Setup](02-setup.md)
- **You pay per token**, in money, energy and rate limits. Keep the cache warm; match the
  model to the task. → [Habits](../sources/habits.md)

:::{warning} TODO (organisers)
Decide how much of 3.2–3.3 to keep: the 6 October meeting agreed on "basic history and
architecture in, advanced material out". The figures for tokens, attention and the
turn-by-turn cache are in.
:::
