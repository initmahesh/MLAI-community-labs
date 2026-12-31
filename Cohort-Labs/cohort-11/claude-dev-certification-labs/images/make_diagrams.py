"""Build the still (PNG) diagrams used by the certification labs.

Run from anywhere with a Python that has Pillow:  python make_diagrams.py
"""
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent
W, H, S = 1200, 540, 2  # logical size, and the supersampling factor

INK, GREY, LINE = "#1f2937", "#6b7280", "#6b7280"
COLORS = {  # fill, border
    "blue": ("#dbeafe", "#3b82f6"),
    "purple": ("#ede9fe", "#8b5cf6"),
    "green": ("#dcfce7", "#22c55e"),
    "red": ("#fee2e2", "#ef4444"),
    "amber": ("#fef3c7", "#f59e0b"),
    "grey": ("#f3f4f6", "#9ca3af"),
}
FONTS = [
    ("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
    ("DejaVuSans.ttf", "DejaVuSans-Bold.ttf"),
]

FOOTERS = {
    "m2-1-flow": 'Find what is missing, add that one technique, then test again.',
    "m2-2-flow": 'Think only when it helps, and send thinking blocks back unchanged.',
    "m2-3-flow": 'Claude asks for a tool. Your code runs it and returns the result.',
    "m2-4-flow": 'Use a block after it stops, and save the message after message_stop.',
    "m2-5-flow": 'Manage the context on purpose, before the symptoms start.',
    "m2-6-flow": 'Start with a workflow, and gate anything that cannot be undone.',
    "m2-7-flow": 'Only external storage gives cross-session memory that you control.',
    "m2-8-flow": 'Price images by size, and batch bulk work that can wait.',
    "m3-1-flow": 'A deny rule beats every mode. The mode decides the rest.',
    "m3-2-flow": 'CLAUDE.md is a request. A hook is enforced.',
    "m3-3-flow": 'Package once, install in one step.',
    "m3-4-flow": 'Build the integration once, then choose transport and scope.',
    "m3-5-flow": 'The server holds the secret. Claude sees only the result.',
    "m4-1-flow": 'Write the eval before the prompt, and rerun it on every model change.',
    "m4-2-flow": 'A trace turns "it failed" into "step 4 failed".',
    "m4-3-flow": 'Retry what can recover, and stop on what cannot.',
    "m4-4-flow": 'Cache stable content, fan out only when needed, batch what can wait.',
    "m4-5-flow": 'No single layer is complete. Code enforces the boundary.',
    "m5-1-flow": 'Keep the core, and turn customer specifics into settings.',
    "m5-2-flow": 'A maintainer accepts what they can verify.',
    "m5-3-flow": 'Each gate is a go or no-go decision between phases.',
    "m5-4-flow": 'Pin what ships, and keep the previous version for rollback.',
    "m5-5-flow": 'Treat whatever crosses a boundary as data, never as instructions.',
}


@lru_cache(None)
def font(size, bold=False):
    for pair in FONTS:
        try:
            return ImageFont.truetype(pair[bold], size * S)
        except OSError:
            pass
    raise SystemExit("No usable font found: add one to FONTS")


class N:
    """A rounded box. The first line of text is bold."""

    def __init__(self, key, x, y, w, h, color, text):
        self.key, self.x, self.y, self.w, self.h = key, x, y, w, h
        self.color, self.lines = color, text.split("\n")

    @property
    def centre(self):
        return self.x + self.w / 2, self.y + self.h / 2

    def edge_point(self, towards, gap=4):
        cx, cy = self.centre
        dx, dy = towards[0] - cx, towards[1] - cy
        if not dx and not dy:
            return cx, cy
        t = min((self.w / 2 + gap) / abs(dx) if dx else 1e9, (self.h / 2 + gap) / abs(dy) if dy else 1e9)
        return cx + dx * t, cy + dy * t


def p(*values):
    return [v * S for v in values]


def text_centre(d, x, y, text, size, fill, bold=False, max_w=None):
    while max_w and size > 10 and d.textlength(text, font=font(size, bold)) > max_w * S:
        size -= 1
    d.text(p(x, y), text, font=font(size, bold), fill=fill, anchor="mm")


def box(d, n):
    fill, border = COLORS[n.color]
    d.rounded_rectangle(p(n.x, n.y, n.x + n.w, n.y + n.h), radius=14 * S, fill=fill, outline=border,
                        width=2 * S)
    cx, cy = n.centre
    size = 19
    step = min(27, (n.h - 12) / max(len(n.lines), 1))
    size = min(size, int(step * 0.78))
    top = cy - step * (len(n.lines) - 1) / 2
    for i, line in enumerate(n.lines):
        text_centre(d, cx, top + i * step, line, size, INK, bold=i == 0, max_w=n.w - 18)


def arrow(d, a, b, label=""):
    start, end = a.edge_point(b.centre), b.edge_point(a.centre)
    d.line(p(*start, *end), fill=LINE, width=3 * S)
    dx, dy = end[0] - start[0], end[1] - start[1]
    length = max((dx * dx + dy * dy) ** 0.5, 1)
    ux, uy = dx / length, dy / length
    d.polygon(p(*end, end[0] - 13 * ux + 7 * uy, end[1] - 13 * uy - 7 * ux,
                end[0] - 13 * ux - 7 * uy, end[1] - 13 * uy + 7 * ux), fill=LINE)
    if label:
        mx, my = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
        width = d.textlength(label, font=font(14)) / S + 10
        d.rectangle(p(mx - width / 2, my - 11, mx + width / 2, my + 11), fill="white")
        text_centre(d, mx, my, label, 14, GREY)


def canvas(title):
    im = Image.new("RGB", (W * S, H * S), "white")
    d = ImageDraw.Draw(im)
    text_centre(d, W / 2, 40, title, 29, INK, bold=True, max_w=W - 60)
    return im, d


def finish(im):
    return im.resize((W, H), Image.LANCZOS)


def diagram(name, title, steps):
    """A still flow diagram. steps: (footer, [nodes], [edges]). An edge is (from_key, to_key[, label])."""
    im, d = canvas(title)
    nodes = {n.key: n for _, new_nodes, _ in steps for n in new_nodes}
    for _, _, edges in steps:
        for a, b, *label in edges:
            arrow(d, nodes[a], nodes[b], label=label[0] if label else "")
    for n in nodes.values():
        box(d, n)
    text_centre(d, W / 2, 498, FOOTERS[name], 20, GREY, max_w=W - 60)
    finish(im).save(OUT / f"{name}.png", optimize=True)


def card(name, title, columns, footer):
    """A still comparison card. columns: (color, heading, [points])."""
    im, d = canvas(title)
    gap, margin = 24, 40
    width = (W - 2 * margin - gap * (len(columns) - 1)) / len(columns)
    for i, (color, heading, points) in enumerate(columns):
        x = margin + i * (width + gap)
        box(d, N("h", x, 95, width, 70, color, heading))
        d.rounded_rectangle(p(x, 180, x + width, 450), radius=14 * S, outline=COLORS[color][1], width=2 * S)
        row = 270 / len(points)
        for j, point in enumerate(points):
            lines = point.split("\n")
            for k, line in enumerate(lines):
                y = 180 + row * (j + 0.5) + (k - (len(lines) - 1) / 2) * 23
                text_centre(d, x + width / 2, y, line, 18, INK, max_w=width - 24)
    text_centre(d, W / 2, 498, footer, 20, GREY, max_w=W - 60)
    finish(im).save(OUT / f"{name}.png", optimize=True)


def chain(items, y=220, h=110, gap=46, margin=40, prefix="n"):
    """Equal boxes in a row. items: (color, text)."""
    w = (W - 2 * margin - gap * (len(items) - 1)) / len(items)
    return [N(f"{prefix}{i}", margin + i * (w + gap), y, w, h, c, t) for i, (c, t) in enumerate(items)]


def row_steps(items, captions, **kw):
    nodes = chain(items, **kw)
    return [(cap, [n], [(nodes[i - 1].key, n.key)] if i else []) for i, (n, cap) in enumerate(zip(nodes, captions))]


# ---------------------------------------------------------------- Module 2
def module2():
    diagram("m2-1-flow", "Fix the symptom with the missing technique", [
        (cap, [N(f"a{i}", 90, y, 400, 66, "red", sym), N(f"b{i}", 710, y, 400, 66, "green", fix)], [(f"a{i}", f"b{i}")])
        for i, (cap, y, sym, fix) in enumerate([
            ("Wrong tone or off topic? Set the role and rules", 90, "Wrong persona or tone", "System prompt"),
            ("Data read as commands? Separate them with tags", 172, "Data confused with instructions", "XML tags"),
            ("Unclear what good looks like? Show examples", 254, "Format keeps drifting", "Few-shot examples"),
            ("A program reads it? Enforce a schema", 336, "Prose when you need JSON", "Output constraints"),
        ])])
    card("m2-1-card", "Four independent levers", [
        ("blue", "System prompt", ["Role", "Constraints", "Output format", "Guardrails"]),
        ("purple", "XML tags", ["<document> is data", "<instructions> is\nthe task", "A first defence,\nnot a complete one"]),
        ("amber", "Few-shot", ["Variety over volume", "Cover hard cases", "Include every class"]),
        ("green", "Output constraints", ["Tool + tool_choice", "enum lists the\nallowed values", "Check stop_reason"]),
    ], "A system prompt is not a security boundary. Enforce permissions in code.")

    diagram("m2-2-flow", "Extended thinking: reason first, then answer", [
        ("A hard, multi-part question arrives",
         [N("q", 40, 220, 220, 100, "blue", "Question\ncompare clauses")], []),
        ("Claude writes a thinking block, billed as output tokens",
         [N("t", 350, 220, 250, 100, "purple", "thinking block\nprivate scratchpad")], [("q", "t")]),
        ("Then the final answer in a text block",
         [N("a", 690, 220, 220, 100, "green", "text block\nfinal answer")], [("t", "a")]),
        ("Next turn: send the thinking blocks back exactly as received",
         [N("h", 960, 220, 200, 100, "amber", "History\nblocks unchanged")], [("a", "h")]),
        ("Editing or dropping a signed thinking block gets the request rejected",
         [N("x", 960, 370, 200, 70, "red", "Edited?\nRejected")], [("h", "x")]),
    ])
    card("m2-2-card", "When is thinking worth paying for?", [
        ("green", "Turn it on", ["Multi-step reasoning", "Comparing clauses", "Planning"]),
        ("grey", "Keep it off", ["Classification", "Extraction", "Format conversion"]),
        ("amber", "Agent loops", ["Keep it on", "Pass thinking blocks\nback unchanged"]),
    ], "budget_tokens is a ceiling, not a target. Thinking tokens are billed as output.")

    diagram("m2-3-flow", "The tool-use loop", [
        ("Your app sends the messages and the tool menu",
         [N("app", 60, 110, 300, 90, "blue", "1. Your app\nmessages + tools")], []),
        ("Claude asks for a tool. It never runs it itself",
         [N("cl", 450, 110, 300, 90, "purple", "2. Claude\ntool_use block")], [("app", "cl")]),
        ("stop_reason = tool_use: Claude pauses",
         [N("st", 840, 110, 300, 90, "amber", "3. stop_reason\ntool_use")], [("cl", "st")]),
        ("Your app picks out the block and runs the tool",
         [N("run", 840, 340, 300, 90, "blue", "4-5. Your code\nruns the tool")], [("st", "run")]),
        ("Send back tool_result with the same tool_use_id",
         [N("res", 450, 340, 300, 90, "blue", "6. tool_result\nsame tool_use_id")], [("run", "res")]),
        ("Claude reads it and either asks again or gives the final answer",
         [N("end", 60, 340, 300, 90, "green", "Final answer\nstop_reason end_turn")], [("res", "cl"), ("res", "end")]),
    ])
    card("m2-3-card", "Anatomy of a good tool", [
        ("blue", "name", ["Short snake_case", "Example:\nsearch_contract"]),
        ("green", "description", ["The routing signal", "When to use it,\nand when not to", "What it returns"]),
        ("purple", "input_schema", ["Arguments as\nJSON schema", "Require only what\nis essential"]),
        ("red", "Errors", ["Raise ToolError", "Returned with\nis_error: true", "No crash"]),
    ], "Start with the fewest tools you need. Every extra tool makes picking harder.")

    diagram("m2-4-flow", "A stream arrives as events", row_steps(
        [("grey", "message_start\nusage"), ("blue", "block_start\ntext or tool_use"), ("purple", "block_delta\nsmall pieces"),
         ("amber", "block_stop\nblock complete"), ("amber", "message_delta\nstop_reason"), ("green", "message_stop\nall done")],
        ["The message opens with metadata", "A new content block begins",
         "Text or tool JSON arrives in fragments. Keep adding them up",
         "Only now is it safe to parse a tool's JSON", "Read stop_reason: why did it end?",
         "Only now add the message to your history"], gap=30, margin=25))
    card("m2-4-card", "Check stop_reason every time", [
        ("green", "end_turn", ["Finished naturally", "Use the answer"]),
        ("blue", "tool_use", ["Waiting for a tool", "Run it and send\ntool_result"]),
        ("red", "max_tokens", ["Cut off at your limit", "Truncated,\nnot finished"]),
        ("purple", "stop_sequence", ["Hit your custom\nstop text"]),
    ], "Connection dropped mid-stream? Discard the partial message and retry.")

    full = [("blue", "System\n+ tools"), ("grey", "History"), ("red", "Tool results\nbiggest share"), ("green", "Answer\nroom left")]
    parts = chain(full, y=105, h=90, gap=8, margin=120)
    diagram("m2-5-flow", "Keeping a long task inside the window", [
        ("Everything shares one context window", parts, []),
        ("Tool results pile up turn after turn. Quality drops before any error shows",
         [N("w", 420, 245, 360, 75, "red", "Window nearly full\nwrong tool, partial answers")], [("n2", "w")]),
        ("Prune old tool results, or compact old turns into a summary",
         [N("a", 40, 375, 270, 75, "amber", "Prune"), N("b", 325, 375, 270, 75, "amber", "Compact")], [("w", "a"), ("w", "b")]),
        ("Or clear for an unrelated task, or hand a summary to a subagent",
         [N("c", 610, 375, 270, 75, "amber", "Clear"), N("d", 895, 375, 265, 75, "amber", "Subagent handoff")],
         [("w", "c"), ("w", "d")]),
    ])
    card("m2-5-card", "Four strategies, and what each loses", [
        ("blue", "Pruning", ["Trim old tool results", "Loses: detail in\nthe middle"]),
        ("purple", "Compaction", ["Summarize older turns", "Loses: what the\nsummary leaves out"]),
        ("red", "Clearing", ["Start fresh", "Loses: anything\nnot saved"]),
        ("green", "Subagent handoff", ["Pass a structured\nsummary", "Loses: view of\nearlier steps"]),
    ], "Stable knowledge: retrieve it (RAG). Live state: call a tool.")

    diagram("m2-6-flow", "Workflow first, agent when you must", [
        ("Workflow: your code fixes every step",
         [N("w1", 60, 100, 240, 80, "blue", "Search"), N("w2", 390, 100, 240, 80, "purple", "Summarize"),
          N("w3", 720, 100, 240, 80, "green", "Done")], [("w1", "w2"), ("w2", "w3")]),
        ("Agent: Claude picks the next step in a loop",
         [N("c", 90, 290, 260, 90, "purple", "Claude\ndecides"), N("t", 470, 290, 260, 90, "blue", "Tools")], [("c", "t", "loop")]),
        ("An action that cannot be undone needs a human gate",
         [N("g", 470, 400, 260, 60, "amber", "Human: yes or no?")], [("t", "g")]),
        ("Yes runs it. No returns an error and Claude adjusts",
         [N("s", 850, 325, 260, 60, "green", "yes: send report"), N("n", 850, 400, 260, 60, "red", "no: ToolError")],
         [("g", "s"), ("g", "n")]),
    ])
    card("m2-6-card", "Workflow or agent?", [
        ("blue", "Workflow", ["Steps known ahead", "Predictable", "Lower cost and\nlatency"]),
        ("purple", "Agent", ["Steps cannot be listed", "Next step depends\non findings", "Harder to observe"]),
        ("amber", "Human gate", ["Cannot be undone", "Spends money", "Low confidence"]),
    ], "Single call, then workflow, then agent. Move up only when the simpler one cannot cope.")

    diagram("m2-7-flow", "Memory lives where you put it", [
        ("Session 1: you and Claude work through a case",
         [N("s1", 60, 190, 280, 110, "blue", "Session 1\ncase notes in context")], []),
        ("Save a summary outside the model",
         [N("db", 460, 190, 280, 110, "amber", "External storage\nfile or database")], [("s1", "db", "save")]),
        ("Session 1 ends and its context is gone",
         [N("gone", 60, 370, 280, 70, "red", "Context cleared")], [("s1", "gone")]),
        ("Session 2 starts empty, so you load the notes into the prompt",
         [N("s2", 860, 190, 280, 110, "green", "Session 2\nrecalls the case")], [("db", "s2", "load")]),
    ])
    card("m2-7-card", "The four memory scopes", [
        ("blue", "In-context", ["One conversation", "It is in the prompt"]),
        ("amber", "External storage", ["Across sessions", "You save and\nreload it"]),
        ("purple", "In-weights", ["From training", "Cannot change\nwithout retraining"]),
        ("green", "KV cache", ["One session", "Repeated prompt\nprefix"]),
    ], "Skills load on demand: only name and description sit in context until a request matches.")

    diagram("m2-8-flow", "Images in, and bulk work in batches", [
        ("A page image goes in as a content block next to your question",
         [N("i", 60, 110, 260, 90, "blue", "Page image\n1000 x 1000"), N("t", 450, 110, 300, 90, "amber", "28 x 28 patches\nabout 1,296 tokens"),
          N("a", 880, 110, 260, 90, "green", "Claude reads it")], [("i", "t"), ("t", "a")]),
        ("Bulk work: submit many requests as one batch",
         [N("r", 60, 320, 260, 100, "blue", "Many requests\neach with custom_id")], []),
        ("It runs in the background, within 24 hours, at a lower price",
         [N("b", 450, 320, 300, 100, "purple", "Message Batches API\nprocessing")], [("r", "b")]),
        ("Results come back in any order. Match them by custom_id",
         [N("o", 880, 320, 260, 100, "green", "Results\nmatched by id")], [("b", "o")]),
    ])
    card("m2-8-card", "Ways to send a file", [
        ("blue", "Inline base64", ["Whole file on\nevery request", "Good for a one-off"]),
        ("purple", "URL", ["No upload overhead", "Link must be public\nand stable"]),
        ("green", "Files API (beta)", ["Upload once", "Reuse the file_id"]),
    ], "Image cost is about ceil(width / 28) x ceil(height / 28) tokens. Price your largest image.")


# ---------------------------------------------------------------- Module 3
def module3():
    diagram("m3-1-flow", "Every action passes your rules first", [
        ("Claude wants to do something", [N("a", 40, 220, 220, 100, "blue", "Tool call\nedit, run, fetch")], []),
        ("A deny rule always wins, in every mode",
         [N("d", 350, 220, 220, 100, "purple", "Deny rule?"), N("x", 350, 380, 220, 70, "red", "Blocked")],
         [("a", "d"), ("d", "x", "yes")]),
        ("Otherwise the permission mode decides how much freedom Claude has",
         [N("m", 660, 220, 220, 100, "amber", "Mode allows it?\nplan, acceptEdits...")], [("d", "m", "no")]),
        ("Allowed: it runs without asking",
         [N("r", 940, 110, 220, 80, "green", "Runs")], [("m", "r", "yes")]),
        ("Not allowed: a person is asked, or dontAsk denies it",
         [N("h", 940, 340, 220, 100, "red", "Ask a person\nor deny")], [("m", "h", "no")]),
    ])

    diagram("m3-2-flow", "Requests vs guarantees", [
        ("Session starts: CLAUDE.md loads the project rules",
         [N("c", 50, 100, 300, 80, "blue", "CLAUDE.md\nevery session"), N("cl", 450, 210, 300, 110, "purple", "Claude\nmain session")],
         [("c", "cl")]),
        ("Rules files add guidance only for matching paths",
         [N("r", 50, 240, 300, 80, "blue", "Rules files\nmatching paths")], [("r", "cl")]),
        ("A hook runs on every matching tool call. Exit 2 blocks it",
         [N("h", 850, 100, 300, 100, "red", "PreToolUse hook\nexit 2 blocks")], [("cl", "h", "tool call")]),
        ("A subagent does noisy searching in its own context",
         [N("s", 850, 340, 300, 90, "amber", "Subagent\nread and search only")], [("cl", "s", "task")]),
        ("Only the findings come back to the main session",
         [N("f", 450, 375, 300, 70, "green", "Short findings")], [("s", "f"), ("f", "cl")]),
    ])

    diagram("m3-3-flow", "From one folder to the whole team", row_steps(
        [("blue", ".claude/ setup\non your machine"), ("purple", "Skill\nSKILL.md"),
         ("amber", "Plugin\nskills, hooks,\nsubagents, MCP"), ("amber", "Marketplace\nversioned"),
         ("green", "Teammate\none install")],
        ["You built a setup that works for you", "Save a procedure as a skill. It loads only when needed",
         "Bundle the parts into one plugin with relative paths", "Publish it so others can find a specific version",
         "A teammate installs it in one step"]))

    diagram("m3-4-flow", "One MCP server, many clients", [
        ("The client starts or connects to your server (stdio or HTTP)",
         [N("c", 50, 220, 260, 110, "blue", "MCP client\nClaude Code"), N("s", 450, 220, 300, 110, "purple", "MCP server\nyour integration")],
         [("c", "s", "transport")]),
        ("It discovers tools (actions), resources (data) and prompts (templates)",
         [N("p1", 430, 90, 110, 60, "amber", "Tools"), N("p2", 545, 90, 110, 60, "amber", "Resources"),
          N("p3", 660, 90, 110, 60, "amber", "Prompts")], []),
        ("Only the server calls the protected system",
         [N("api", 880, 220, 270, 110, "grey", "Protected API\nor contract file")], [("s", "api")]),
        ("Scope decides who gets it: local, project or user",
         [N("sc", 450, 380, 300, 75, "green", "Scope\nlocal, project, user")], [("s", "sc")]),
    ])

    diagram("m3-5-flow", "Claude never sees the credential", row_steps(
        [("blue", "Claude Code\nasks for data"), ("purple", "MCP server\nholds the token"),
         ("amber", "Internal API\nchecks identity"), ("green", "Result only\nback to Claude"),
         ("grey", "PostToolUse hook\nlogs the call")],
        ["Claude requests a tool call", "The server, not Claude, holds the OAuth token or API key",
         "The protected system sees a real identity", "Claude receives data, never the secret",
         "Every call leaves an audit record"]))
    card("m3-5-card", "Answer the security review before rollout", [
        ("blue", "Identity", ["Who is acting?", "OAuth"]),
        ("purple", "Credentials", ["Where are secrets?", "Environment\nvariables"]),
        ("amber", "Data residency", ["Where does data go?", "Deny rules and\nregional hosting"]),
        ("green", "Access logging", ["What did it do?", "PostToolUse\nhooks"]),
        ("red", "Config control", ["Can users loosen it?", "Enterprise managed\nsettings"]),
    ], "None of these is hard to build. All of them are hard to retrofit.")


# ---------------------------------------------------------------- Module 4
def module4():
    diagram("m4-1-flow", "Eval first, then improve the prompt", [
        ("Define success, failure modes and cases before the prompt",
         [N("c", 50, 100, 270, 80, "blue", "Cases\nwith correct answers")], []),
        ("Run the prompt on every case", [N("r", 460, 100, 270, 80, "purple", "Run the prompt")], [("c", "r")]),
        ("Grade: exact match, code check, or a calibrated judge",
         [N("g", 870, 100, 270, 80, "amber", "Grade\nexact, code, judge")], [("r", "g")]),
        ("Compare the pass rate with your bar", [N("s", 870, 250, 270, 80, "amber", "Pass rate 90%+ ?")], [("g", "s")]),
        ("Below the bar: change the prompt and run the same cases again",
         [N("f", 460, 250, 270, 80, "red", "Fix the prompt")], [("s", "f", "no"), ("f", "r")]),
        ("At or above the bar: ship it, and rerun on every model change",
         [N("y", 870, 385, 270, 65, "green", "Ship")], [("s", "y", "yes")]),
    ])

    diagram("m4-2-flow", "A trace shows which step broke", row_steps(
        [("green", "retrieve\nok, 42 ms"), ("green", "build_prompt\nok, 1 ms"), ("green", "model.call\nok, 980 ms"),
         ("red", "parse\nFAIL: KeyError"), ("grey", "score 0\nlocated at step 4")],
        ["Step 1: the search returns 3 chunks", "Step 2: the prompt is assembled",
         "Step 3: the model answers", "Step 4: the parser expects a field the model did not return",
         "The trace turns 'it failed' into 'step 4 failed'"]))

    diagram("m4-3-flow", "Sort the error before you retry", [
        ("A call fails", [N("e", 50, 225, 230, 90, "red", "API error")], []),
        ("429, 529 or timeout: temporary. Back off 1s, 2s, 4s with jitter",
         [N("a", 450, 100, 300, 90, "amber", "Retriable\n429, 529, timeout"), N("a2", 880, 100, 270, 90, "green", "Wait, retry")],
         [("e", "a"), ("a", "a2")]),
        ("400 or 401: retrying cannot help. Fix the cause",
         [N("b", 450, 225, 300, 90, "red", "Terminal\n400, 401"), N("b2", 880, 225, 270, 90, "grey", "Stop and fix")],
         [("e", "b"), ("b", "b2")]),
        ("500: retry once, then escalate to a person",
         [N("c", 450, 350, 300, 90, "purple", "Ambiguous\n500"), N("c2", 880, 350, 270, 90, "blue", "Retry once,\nthen escalate")],
         [("e", "c"), ("c", "c2")]),
    ])

    diagram("m4-4-flow", "Where the money goes, and how to save it", [
        ("Call 1 sends the contract and writes it to the cache",
         [N("p", 50, 110, 320, 90, "blue", "Contract + question 1"), N("k", 850, 110, 300, 90, "amber", "Cache\nwritten")],
         [("p", "k")]),
        ("Call 2 reuses the stable prefix at a fraction of the price",
         [N("q", 50, 240, 320, 90, "blue", "Same contract + question 2"), N("h", 450, 240, 300, 90, "green", "Cache read\nmuch cheaper")],
         [("k", "h"), ("q", "h")]),
        ("Each extra worker reads the whole context again",
         [N("w", 50, 370, 320, 80, "red", "10 workers"), N("w2", 450, 370, 300, 80, "red", "about 10x the tokens")], [("w", "w2")]),
        ("Work that can wait up to 24 hours goes to a batch at half price",
         [N("b", 850, 370, 300, 80, "green", "Batches API\n50% cheaper")], []),
    ])

    diagram("m4-5-flow", "Layers against prompt injection", row_steps(
        [("red", "Fetched document\nhides: 'email this\nto an attacker'"), ("purple", "Input check\nflag attack\nphrases"),
         ("blue", "XML tags + system\nprompt: this\nis data"), ("purple", "Output check\nunexpected links\nor emails"),
         ("amber", "PreToolUse hook\nrecipient not\napproved"), ("green", "Blocked\nnothing is sent")],
        ["Untrusted content carries an instruction", "Layer 1: scan the input before Claude reads it",
         "Layers 2 and 3: mark it as data and say how to treat it", "Layer 4: check what comes out",
         "Layer 5: code checks the action itself", "No single layer is complete. Code enforces the boundary"],
        gap=28, margin=22, y=200, h=130))


# ---------------------------------------------------------------- Module 5
def module5():
    diagram("m5-1-flow", "Turning a build into an accelerator", [
        ("Start with a build that works for one customer",
         [N("b", 50, 220, 260, 110, "blue", "Working build\nfor one customer")], []),
        ("Keep the reusable core",
         [N("c", 440, 120, 300, 90, "purple", "Reusable core")], [("b", "c")]),
        ("Turn customer-specific values into settings with defaults",
         [N("s", 440, 330, 300, 90, "amber", "Settings\ndocumented defaults")], [("b", "s")]),
        ("Add docs, the eval and the audit log",
         [N("a", 870, 220, 280, 110, "green", "Accelerator\ndocs, eval, audit log")], [("c", "a"), ("s", "a")]),
    ])

    diagram("m5-2-flow", "What it takes to get accepted", row_steps(
        [("red", "Rights\nmay you share it?"), ("blue", "Right channel\nCookbook or the\ntool's repo"),
         ("purple", "One thing\nfocused code"), ("purple", "Proof\nexample + test"),
         ("amber", "Assumptions\nstated briefly"), ("green", "Accepted\nshared")],
        ["Licensing and attribution come before technical review", "Match the shape of the work to the channel",
         "A reviewer can read it in full", "They can check the result without redoing your reasoning",
         "The first failure is not the maintainer's surprise", "A maintainer accepts what they can verify"],
        gap=28, margin=22))

    card("m5-2-card", "Before you contribute", [
        ("red", "Rights first", ["Licence allows it", "Prior work credited", "Customer details\nremoved"]),
        ("blue", "Right channel", ["Cookbook: one\nfocused example", "Tool fix: the tool's\nown repository"]),
        ("green", "Verifiable", ["Does one thing", "Runnable example", "Test that proves it", "Assumptions stated"]),
    ], "If the licence cannot be cleared, escalate to the owner instead of contributing.")

    top = chain([("blue", "1 Requirements"), ("blue", "2 Design"), ("purple", "3 Build"), ("purple", "4 Test")], y=130, h=85, gap=80)
    diagram("m5-3-flow", "Seven phases, with gates", [
        ("Turn the goal into checkable functional and infrastructure needs", [top[0]], []),
        ("Design: platform, model and trust boundaries", [top[1]], [("n0", "n1")]),
        ("Gate: build only if the platform meets residency", [top[2]], [("n1", "n2", "gate")]),
        ("Test with evals, unit, integration and end-to-end checks", [top[3]], [("n2", "n3")]),
        ("Gate: deploy a pinned version only if the eval passes",
         [N("d", 915, 330, 245, 85, "amber", "5 Deploy")], [("n3", "d", "gate")]),
        ("Operate: track cost, speed and errors", [N("o", 480, 330, 245, 85, "green", "6 Operate")], [("d", "o")]),
        ("Iterate: production findings feed back into requirements",
         [N("i", 40, 330, 245, 85, "green", "7 Iterate")], [("o", "i"), ("i", "n0")]),
    ])

    diagram("m5-4-flow", "Pin the version, promote through the eval", [
        ("Production runs a pinned model ID", [N("a", 50, 110, 300, 90, "blue", "Production\npinned version")], []),
        ("A new version appears. It does not switch by itself",
         [N("n", 50, 340, 300, 90, "purple", "New version")], []),
        ("Send it a small share of traffic and compare with the baseline",
         [N("e", 450, 225, 300, 90, "amber", "Eval gate\nvs pinned baseline")], [("n", "e"), ("a", "e")]),
        ("Matches the baseline: promote",
         [N("y", 860, 110, 290, 90, "green", "Pass: promote")], [("e", "y")]),
        ("Falls short: roll back to the previous version",
         [N("x", 860, 340, 290, 90, "red", "Fail: roll back\nkeep previous")], [("e", "x")]),
    ])

    diagram("m5-5-flow", "Every connection is a trust boundary", [
        ("A request arrives from outside: check the input and identity",
         [N("u", 30, 160, 230, 100, "grey", "Outside request"), N("a", 340, 160, 230, 100, "blue", "API\nchecks input + identity")],
         [("u", "a")]),
        ("Claude Code fetches content: treat it as data, never instructions",
         [N("c", 650, 160, 230, 100, "purple", "Claude Code task\nfetched text = data")], [("a", "c", "boundary")]),
        ("The MCP server holds system access: least privilege and logging",
         [N("m", 945, 160, 225, 100, "amber", "MCP server\nleast privilege")], [("c", "m", "boundary")]),
        ("Only then reach the customer system",
         [N("s", 945, 340, 225, 90, "green", "Customer system")], [("m", "s", "boundary")]),
        ("A boundary you cannot secure goes to a human owner",
         [N("h", 500, 340, 300, 90, "red", "Cannot secure it?\nHuman owner")], [("c", "h")]),
    ])


if __name__ == "__main__":
    for build in (module2, module3, module4, module5):
        build()
    print(len(list(OUT.glob("*-flow.png"))), "diagrams,", len(list(OUT.glob("*-card.png"))), "cards")
