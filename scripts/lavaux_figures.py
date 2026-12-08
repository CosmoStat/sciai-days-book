# /// script
# dependencies = []
# ///
"""Draw the book's figures after Guilhem Lavaux's lecture (and, where his slide says so,
after Guillaume Tcherniatinsky), in the pencil-and-wash style of the talk figures.

    uv run scripts/lavaux_figures.py

Writes docs/figures/after-lavaux-*.svg.
"""
from pathlib import Path

from deck_svg import MEDIA, STYLE

OUT = Path(__file__).resolve().parent.parent / "docs" / "figures"

# wash colour and line colour for each kind of box
KIND = {"sky": ("sky", "cobalt"), "sage": ("sage", "teal"), "butter": ("butter", "ochre"),
        "rose": ("rose", "accent"), "lilac": ("lilac", "cobalt"), "plain": ("panel", "muted")}

ARROWS = "".join(
    f'<marker id="arr-{c}" viewBox="0 0 12 10" refX="10" refY="5" markerWidth="9" markerHeight="8" orient="auto">'
    f'<path d="M1 1 Q6 3.5 11 5 Q6 6.5 1 9" class="fill-none stroke-{c}" stroke-width="1.8" stroke-linecap="round"/></marker>'
    for c in ("ink", "muted", "teal", "cobalt", "accent", "ochre"))


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, t, size=32, colour="ink", anchor="middle", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
            f'class="fill-{colour}" {extra}>{esc(t)}</text>')


def mono(x, y, t, size=28, colour="ink", anchor="middle"):
    return text(x, y, t, size, colour, anchor, 'style="font-family:Menlo,Consolas,monospace"')


def box(x, y, w, h, kind="sky", lines=(), size=32, bold_first=False, rx=12, wash=0.45, dashed=False):
    fill, line = KIND[kind]
    dash = ' stroke-dasharray="10 7"' if dashed else ""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="fill-{fill} glaze" opacity="{wash}"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="fill-none stroke-{line} pen" stroke-width="2.6"{dash}/>']
    n = len(lines)
    for i, ln in enumerate(lines):
        yy = y + h / 2 + (i - (n - 1) / 2) * size * 1.2 + size * 0.35
        colour = line if (i == 0 or not bold_first) else "muted"
        weight = 'font-weight="600"' if (bold_first and i == 0) else ""
        out.append(text(x + w / 2, f"{yy:.0f}", ln, size if i == 0 or not bold_first else size - 4, colour,
                        extra=weight))
    return "\n".join(out)


def arrow(d, colour="ink", width=2.6, dashed=False, cls="pencil"):
    dash = ' stroke-dasharray="9 6"' if dashed else ""
    return (f'<path d="{d}" class="fill-none stroke-{colour} {cls}" stroke-width="{width}" '
            f'stroke-linecap="round"{dash} marker-end="url(#arr-{colour})"/>')


def write(name, w, h, label, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" '
           f'aria-label="{esc(label)}">\n<defs>\n<style>\n{STYLE}\n</style>\n{MEDIA}\n{ARROWS}\n</defs>\n'
           + "\n".join(body) + "\n</svg>\n")
    (OUT / f"after-lavaux-{name}.svg").write_text(svg)
    print("wrote", name)


# ── 1. Predict one token, append it, repeat (ch. 3.2), after Tcherniatinsky ───────────────
b = []
b.append(text(40, 56, "1  Text becomes tokens", 34, "cobalt", "start", 'font-weight="600"'))
x = 40
for t, w in [("Time", 130), ("flies", 130)]:
    b.append(box(x, 90, w, 80, "sky", [t], 34, rx=8))
    x += w + 16
b.append(box(x, 90, 130, 80, "butter", ["fast"], 34, rx=8, dashed=True))
b.append(text(x + 65, 214, "appended", 28, "ochre"))
b.append(text(760, 56, "2  The model scores every possible next token", 34, "teal", "start", 'font-weight="600"'))
b.append(box(760, 86, 560, 92, "sage", ["a fixed function", "the same text always gives the same scores"], 32, bold_first=True))
b.append(arrow("M 498 130 H 748"))
b.append(arrow("M 1040 190 V 262", "muted"))
b.append(text(760, 300, "3  The scores become probabilities", 34, "accent", "start", 'font-weight="600"'))
for i, (tok, pr) in enumerate([("fast", 0.62), ("by", 0.25), ("like", 0.13)]):
    y = 330 + i * 50
    b.append(text(840, y + 29, tok, 32, "ink", "end"))
    b.append(f'<rect x="860" y="{y}" width="{pr * 600:.0f}" height="36" rx="3" class="fill-rose glaze" opacity="0.8"/>')
    b.append(f'<rect x="860" y="{y}" width="{pr * 600:.0f}" height="36" rx="3" class="fill-none stroke-accent pen" stroke-width="2"/>')
    b.append(text(860 + pr * 600 + 14, y + 28, f"{pr:.2f}", 30, "muted", "start"))
b.append(text(40, 330, "4  Draw one token at random, weighted", 34, "ochre", "start", 'font-weight="600"'))
b.append(text(40, 375, "by the probabilities: here “fast”.", 32, "muted", "start"))
b.append(text(40, 415, "Append it, and call the model again.", 32, "muted", "start"))
b.append(arrow("M 420 292 C 420 262 405 250 400 228", "ochre", 3, dashed=True, cls="pen"))
write("next-token", 1480, 480,
      "Text is cut into tokens; the model, a fixed function, scores every possible next token; "
      "the scores become probabilities; one token is drawn at random, appended to the text, and "
      "the model is called again.", b)

# ── 2. Attention only looks back (ch. 3.3), after Raschka via Lavaux ──────────────────────
b = []
names = ["Time", "flies", "fast"]
W_ = [[1.00, None, None], [0.40, 0.60, None], [0.20, 0.30, 0.50]]
cx0, cy0, cw, ch = 300, 130, 190, 96
b.append(text(cx0 + 1.5 * cw, 60, "answers (keys and values) from", 30, "muted"))
for j, nm in enumerate(names):
    b.append(text(cx0 + j * cw + cw / 2, 108, nm, 34, "cobalt", extra='font-weight="600"'))
b.append(text(120, cy0 - 22, "asks (query)", 30, "muted"))
for i, nm in enumerate(names):
    y = cy0 + i * (ch + 14)
    b.append(text(cx0 - 30, y + ch / 2 + 12, nm, 34, "teal" if i < 2 else "accent", "end", 'font-weight="600"'))
    for j in range(3):
        x = cx0 + j * cw + 8
        v = W_[i][j]
        if v is None:
            b.append(f'<rect x="{x}" y="{y}" width="{cw - 16}" height="{ch}" rx="8" class="fill-rule glaze" opacity="0.35"/>')
            b.append(text(x + (cw - 16) / 2, y + ch / 2 + 10, "masked", 28, "muted", extra='font-style="italic"'))
        else:
            kind = "rose" if i == 2 else "sage"
            b.append(box(x, y, cw - 16, ch, kind, [f"{v:.2f}"], 34, rx=8, wash=0.25 + 0.5 * v))
    note = ["unchanged", "unchanged", "new row"][i]
    b.append(text(cx0 + 3 * cw + 24, y + ch / 2 + 11, note, 30, "accent" if i == 2 else "muted", "start"))
b.append(text(cx0 + 1.5 * cw, cy0 + 3 * (ch + 14) + 44,
              "Each row sums to 1. Appending “fast” adds a row; no earlier row changes.", 30, "ink"))
write("attention", 1100, 520,
      "Attention weights for the tokens Time, flies, fast. Each row is a token asking; each column a "
      "token answering. Cells above the diagonal are masked: a token only looks at itself and earlier "
      "tokens. Appending fast adds a new row and leaves the earlier rows unchanged.", b)

# ── 3. The agentic loop (ch. 3.4), after Tcherniatinsky ───────────────────────────────────
b = []
X = 200  # left column
b.append(box(X, 40, 420, 100, "rose", ["You"], 38))
b.append(box(X, 300, 420, 130, "sage", ["Coding agent", "the harness"], 36, bold_first=True))
b.append(box(X, 590, 420, 100, "sky", ["Model"], 38))
b.append(box(1060, 290, 400, 150, "butter", ["Tools, if allowed", "read · edit · bash · web"], 34, bold_first=True))
b.append(arrow(f"M {X + 150} 150 V 288", "accent"))
b.append(text(X + 130, 228, "prompt", 30, "accent", "end"))
b.append(arrow(f"M {X + 270} 290 V 152", "teal"))
b.append(text(X + 290, 212, "answer, when the model", 28, "teal", "start"))
b.append(text(X + 290, 246, "asks for no more tools", 28, "teal", "start"))
b.append(arrow(f"M {X + 150} 442 V 578", "teal"))
b.append(text(X + 130, 502, "the whole context,", 28, "teal", "end"))
b.append(text(X + 130, 536, "every turn", 28, "teal", "end"))
b.append(arrow(f"M {X + 270} 580 V 444", "cobalt"))
b.append(text(X + 290, 520, "text, or tool calls", 28, "cobalt", "start"))
b.append(arrow("M 632 335 H 1048", "ochre"))
b.append(text(840, 318, "runs the tool call", 28, "ochre"))
b.append(arrow("M 1048 400 H 632", "ochre"))
b.append(text(840, 440, "appends its output to the context", 28, "ochre"))
b.append(text(1260, 560, "Three words from you can become", 30, "muted"))
b.append(text(1260, 600, "dozens of tool calls and", 30, "muted"))
b.append(text(1260, 640, "tens of thousands of tokens.", 30, "muted"))
write("agentic-loop", 1500, 720,
      "The agentic loop. You prompt the coding agent; it sends the whole context to the model every "
      "turn; the model replies with text or tool calls; the harness runs allowed tool calls and appends "
      "their output; when the model asks for no more tools, the answer comes back to you.", b)

# ── 4. The prompt cache matches a prefix (ch. 3.5), after Lavaux ──────────────────────────
b = []
segs = [("system prompt", 230), ("tool schemas", 220), ("AGENTS.md", 190), ("turns 1 … 28", 420),
        ("turn 29", 150), ("turn 30", 150)]
rows = [("Turn 29", ["reused"] * 4 + ["new"]),
        ("Turn 30", ["reused"] * 5 + ["new"]),
        ("Turn 30, after editing AGENTS.md", ["reused", "reused", "edited", "recomputed", "recomputed", "new"])]
y = 70
for label, states in rows:
    b.append(text(40, y - 16, label, 30, "ink", "start", 'font-weight="600"'))
    x = 40
    for (nm, w), st in zip(segs, states):
        kind = {"reused": "sage", "new": "butter", "edited": "rose", "recomputed": "rose"}[st]
        b.append(box(x, y, w - 8, 70, kind, [nm], 29, rx=6, wash=0.18 if st == "recomputed" else 0.55,
                     dashed=st == "recomputed"))
        x += w
    y += 150
for i, (kind, lbl, dashed) in enumerate([("sage", "read from the cache: about ten times cheaper", False),
                                          ("butter", "new: processed, and written to the cache", False),
                                          ("rose", "recomputed at full price", True)]):
    yy = y - 30 + i * 48
    b.append(box(40, yy, 44, 32, kind, [], wash=0.18 if dashed else 0.55, rx=4, dashed=dashed))
    b.append(text(100, yy + 26, lbl, 28, "muted", "start"))
write("prefix-cache", 1440, y + 120,
      "Three requests as segmented bars. Turn 29 reuses everything up to turn 28 from the cache. Turn 30 "
      "reuses everything up to turn 29 and only turn 30 is new. If AGENTS.md is edited before turn 30, the "
      "cache matches only up to the tool schemas and everything after is recomputed at full price.", b)

# ── 5. Tests close the agent's loop (ch. 6.2), after Lavaux ───────────────────────────────
b = []
b.append(box(40, 60, 420, 140, "rose", ["1  Write the test first", "it says what done means"], 34, bold_first=True))
b.append(box(560, 60, 420, 140, "sky", ["2  The agent implements", "edit, run, edit, run"], 34, bold_first=True))
b.append(box(1080, 60, 420, 140, "sage", ["3  Read the output", "green, or the reason why"], 34, bold_first=True))
b.append(mono(250, 250, "pytest: 1 failed", 28, "accent"))
b.append(mono(1290, 250, "pytest: 8 passed", 28, "teal"))
b.append(arrow("M 470 130 H 548"))
b.append(arrow("M 990 130 H 1068"))
b.append(arrow("M 1290 270 C 1290 360 770 360 770 212", "accent", 3, dashed=True, cls="pen"))
b.append(text(1030, 380, "a failure goes back to the agent, not to you", 30, "accent"))
write("tests-loop", 1540, 410,
      "Tests close the agent's loop: write the test first, which fails; the agent edits and runs "
      "until the tests pass; a failing test sends it back to work without you in the loop.", b)

# ── 6. MCP: one protocol between clients and servers (ch. 7.2), after Lavaux ──────────────
b = []
for i, nm in enumerate(["Claude Code", "Codex", "OpenCode"]):
    b.append(box(140 + i * 420, 40, 340, 110, "sky", [nm, "MCP client"], 34, bold_first=True))
b.append(f'<rect x="60" y="215" width="1340" height="70" rx="35" class="fill-butter glaze" opacity="0.45"/>')
b.append(text(730, 261, "one protocol: a local process (stdio) or HTTP", 32, "ochre", extra='font-weight="600"'))
for i in range(3):
    xc = 310 + i * 420
    b.append(arrow(f"M {xc} 160 V 205", "muted"))
    b.append(arrow(f"M {xc} 295 V 340", "muted"))
for i, nm in enumerate(["Ephemeris", "Lab database", "LibreOffice"]):
    b.append(box(140 + i * 420, 350, 340, 110, "sage", [nm, "MCP server"], 34, bold_first=True))
b.append(text(730, 520, "A server offers tools (actions), resources (data to read) and prompts (templates).", 30, "muted"))
write("mcp", 1460, 550,
      "Three MCP clients (Claude Code, Codex, OpenCode) talk to three MCP servers (an ephemeris, a lab "
      "database, LibreOffice) over one protocol, a local process or HTTP. Write a server once and every "
      "client can use it.", b)

# ── 7. Anatomy of a skill (ch. 7.1), after Lavaux ─────────────────────────────────────────
b = []
b.append(text(40, 50, "1  A folder", 32, "cobalt", "start", 'font-weight="600"'))
tree = [("nbody-check/", 0, "ink"), ("SKILL.md", 1, "teal"), ("check.py", 1, "ink")]
for i, (nm, ind, col) in enumerate(tree):
    b.append(mono(70 + 40 * ind, 110 + 46 * i, ("└ " if ind and i == 2 else "├ " if ind else "") + nm, 30, col, "start"))
b.append(text(70, 270, "the script does the", 28, "muted", "start"))
b.append(text(70, 304, "deterministic part", 28, "muted", "start"))
b.append(box(470, 60, 520, 120, "sage", ["2  name + description", "“Check the simulation: run the tests,", "plot the energy error, report pass/fail.”"],
             28, bold_first=True))
b.append(box(470, 220, 520, 110, "plain", ["3  body: the instructions", "loaded only when the request matches"], 28,
             bold_first=True, dashed=True))
b.append(arrow("M 300 120 C 380 120 400 120 458 120", "teal"))
b.append(arrow("M 300 120 C 380 140 400 275 458 275", "muted", dashed=True))
# the context window
b.append(text(1080, 50, "The context, every turn", 32, "ink", "start", 'font-weight="600"'))
for i, (nm, kind, h) in enumerate([("system prompt", "plain", 60), ("tools", "plain", 60),
                                   ("skill descriptions", "sage", 60), ("your conversation", "sky", 120)]):
    yy = 80 + sum([60, 60, 60, 120][:i]) + 10 * i
    b.append(box(1080, yy, 380, h, kind, [nm], 28, rx=6))
b.append(arrow("M 1000 120 C 1040 120 1040 230 1072 230", "teal"))
b.append(arrow("M 1000 275 C 1040 275 1040 350 1072 350", "muted", dashed=True))
b.append(text(1270, 470, "the body joins it only when needed", 26, "muted"))
write("skill", 1500, 500,
      "Anatomy of a skill. A folder nbody-check holds SKILL.md and a script. The name and description in "
      "SKILL.md sit in the context on every turn; the body of instructions is loaded only when a request "
      "matches the description.", b)
