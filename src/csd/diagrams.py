"""Diagrams for the README: filled blocks with rounded corners, tinted by role, sized to be read on a phone
(docs/FIGURES.md). 720 px wide, 16 px body text, at most three short lines per block; details live in the text.

  journey.svg            how CD² got here, one stage per experiment family
  meta_loop.svg          the discovery loop inside the meta-loop, and who sees what
  hypothesis_checks.svg  how a hypothesis is checked, from generation to the final graph
  loop.svg               the tier-0 loop (program evolution with a gate)

Day colours are attributes (any renderer); classes switch them to night under prefers-color-scheme: dark.
`csd diagrams` writes them to docs/figures/.
"""
from __future__ import annotations

from html import escape
from pathlib import Path

from .figures import DAY, NIGHT, TEXT, _wrap

W = 720
TINT = {"agent": "#e3eedd", "evaluator": "#f4ead8", "data": "#e4eaee", "meta": "#ebe6f2", "check": "#edf0e8",
        "focus": "#cde2c3"}
TINT_NIGHT = {"agent": "#1f3323", "evaluator": "#3a3121", "data": "#222b31", "meta": "#2c2737", "check": "#232924",
              "focus": "#2b4a2e"}
CH = 0.50  # average glyph width per px of font size, for wrapping
_cls = lambda pairs: " ".join(f".d .{c} {{ {p}:{v}; }}" for c, p, v in pairs)  # noqa: E731
STYLE = f"""<style>
.d text {{ font-family:{TEXT}; font-size:16px; fill:{DAY['ink2']}; }}
.d .dtitle {{ font-size:21px; font-weight:600; fill:{DAY['title']}; }}
.d .dsub {{ font-size:15px; fill:{DAY['pencil']}; }}
.d .dh {{ font-size:17px; font-weight:600; fill:{DAY['ink']}; }}
.d .db {{ font-size:16px; fill:{DAY['ink2']}; }}
.d .ds {{ font-size:14px; fill:{DAY['pencil']}; }}
.d .dsec {{ font-size:13px; font-weight:700; letter-spacing:1.2px; fill:{DAY['label']}; }}
.d .dnum {{ font-size:14px; font-weight:700; fill:{DAY['paper']}; }}
.d .dacc {{ font-weight:600; fill:{DAY['accent']}; }}
{_cls([("bg", "fill", DAY['paper']), ("ink", "stroke", DAY['ink']), ("pen", "stroke", DAY['pencil']),
       ("inkf", "fill", DAY['ink']), ("penf", "fill", DAY['pencil']), ("accf", "fill", DAY['accent']),
       ("rule", "stroke", DAY['rule2'])])}
@media (prefers-color-scheme: dark) {{
  {" ".join(f".d .t-{k} {{ fill:{v}; }}" for k, v in TINT_NIGHT.items())}
  .d text, .d .db {{ fill:{NIGHT['ink2']}; }} .d .dh {{ fill:{NIGHT['ink']}; }} .d .dtitle {{ fill:{NIGHT['title']}; }}
  .d .dsub, .d .ds {{ fill:{NIGHT['pencil']}; }} .d .dsec {{ fill:{NIGHT['label']}; }} .d .dacc {{ fill:{NIGHT['accent']}; }}
  .d .dnum {{ fill:{NIGHT['paper']}; }}
  {_cls([("bg", "fill", NIGHT['paper']), ("ink", "stroke", NIGHT['ink']), ("pen", "stroke", NIGHT['pencil']),
         ("inkf", "fill", NIGHT['ink']), ("penf", "fill", NIGHT['pencil']), ("accf", "fill", NIGHT['accent']),
         ("rule", "stroke", NIGHT['rule2'])])}
}}
</style>"""
DEFS = ("<defs>" + "".join(
    f'<marker id="d-{r}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" '
    f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{DAY[c]}" class="{r}f"/></marker>'
    for r, c in (("ink", "ink"), ("pen", "pencil"), ("acc", "accent"))) + "</defs>")


def t(x, y, s, cls="db", anchor="start") -> str:
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{escape(str(s))}</text>'


def wrap(s: str, width_px: float, size: int = 16) -> list[str]:
    return _wrap(s, max(8, int(width_px / (CH * size))))


def tint(role: str) -> str:
    return f'fill="{TINT[role]}" class="t-{role}"'


def block(x, y, w, role, title=None, lines=(), note=None, min_h=0, pad=16) -> tuple[list[str], float]:
    """A filled, rounded block: a title (17 px), wrapped body lines (16 px), an optional small note on the title line."""
    body = [ln for s in lines for ln in wrap(s, w - 2 * pad)]
    h = max(min_h, pad + (27 if title else 0) + 22 * len(body) + pad - 2)
    out = [f'<rect x="{x}" y="{y:.1f}" width="{w}" height="{h:.1f}" rx="14" {tint(role)}/>']
    ty = y + pad + 14
    if title:
        out.append(t(x + pad, ty, title, "dh"))
        if note:
            out.append(t(x + w - pad, ty, note, "ds", "end"))
        ty += 27
    for s in body:
        out.append(t(x + pad, ty, s, "db"))
        ty += 22
    return out, h


def arrow(points, role: str = "ink", dashed: bool = False, label: str | None = None, at=None, anchor="middle") -> list[str]:
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    col = {"ink": DAY["ink"], "pen": DAY["pencil"], "acc": DAY["accent"]}[role]
    dash = ' stroke-dasharray="6 5"' if dashed else ""
    out = [f'<polyline points="{d}" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round" '
           f'stroke-linejoin="round" class="{role}"{dash} marker-end="url(#d-{role})"/>']
    if label:
        x, y = at or ((points[0][0] + points[-1][0]) / 2, (points[0][1] + points[-1][1]) / 2)
        out.append(t(x, y, label, "ds", anchor))
    return out


def header(title: str, sub: str) -> tuple[list[str], float]:
    out = [t(28, 42, title, "dtitle")]
    y = 70
    for s in wrap(sub, W - 56, 15):
        out.append(t(28, y, s, "dsub"))
        y += 21
    return out, y + 8


def section(y, label) -> list[str]:
    return [t(28, y, label.upper(), "dsec"), f'<line x1="28" y1="{y + 9}" x2="{W - 28}" y2="{y + 9}" stroke="{DAY["rule2"]}" '
                                              f'stroke-width="1" class="rule"/>']


def svg(h: float, body: list[str], label: str) -> str:
    h = int(h)
    return "\n".join([f'<svg xmlns="http://www.w3.org/2000/svg" class="d" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
                      f'role="img" aria-label="{escape(label)}">', f"<title>{escape(label)}</title>", STYLE, DEFS,
                      f'<rect width="{W}" height="{h}" fill="{DAY["paper"]}" class="bg"/>', *body, "</svg>"])


# ---------------------------------------------------------------- the journey

STAGES = [
    ("Program evolution", "E001–E003", "An LLM edits a discovery program; a gate on held-out data stops over-fitting. Ties the tuned baseline."),
    ("Agent studies", "E004–E005", "An agent with bash finds graphs and equations; prediction alone picks padded equations."),
    ("Lab notebook (0.2)", "E006", "Hypotheses and verdicts recorded: traceable, but recording is not reasoning."),
    ("Reasoning checks (0.3)", "E007", "Supported claims 93% true, refutations 82% wrong: rigor up, reach down."),
    ("Self-reference (0.4)", "E008–E009", "Its own record fed back each episode; a larger model keeps rigor and reach, at 16× the cost."),
    ("Meta-loop", "E010", "An analyst rewrites the setup from the traces: real fixes, but without selection the gains are lost."),
    ("Meta-search", "E012–E013", "An archive, noise-aware selection, single changes, held-out systems: behaves as specified."),
    ("Hidden variables", "E014–E015", "In 31 of 33 studies the agent supports a link that only a hidden cause explains."),
    ("Hypothesis quality", "now", "Claims are mostly right before testing; the tests pass most wrong ones, chiefly indirect links."),
]


def journey_svg(stages=STAGES) -> str:
    body, y = header("How CD² got here", "Each stage changed one thing, and an experiment said what it was worth. "
                                         "The green block is where we are now.")
    x0, xs, w = 72, 44, W - 72 - 28
    tops = []
    for k, (title, ids, lesson) in enumerate(stages):
        last = k == len(stages) - 1
        b, h = block(x0, y, w, "focus" if last else ("meta" if title.startswith("Meta") else "agent"), title, [lesson], note=ids)
        body += b
        tops.append((y, h))
        y += h + 12
    body.append(f'<line x1="{xs}" y1="{tops[0][0] + 20}" x2="{xs}" y2="{tops[-1][0] + 20}" '
                                                  f'stroke="{DAY["rule2"]}" stroke-width="3" class="rule"/>')
    for k, (yy, h) in enumerate(tops):
        last = k == len(tops) - 1
        body.append(f'<circle cx="{xs}" cy="{yy + 20}" r="14" fill="{DAY["accent" if last else "pencil"]}" '
                    f'class="{"accf" if last else "penf"}"/>')
        body.append(t(xs, yy + 25, k + 1, "dnum", "middle"))
    body.append(t(28, y + 18, "Constant throughout: the agent never sees the truth or the held-out data; every run is versioned,", "ds"))
    body.append(t(28, y + 38, "audited and recorded; one experiment card per change, with its prediction written first.", "ds"))
    return svg(y + 58, body, "How CD² got here")


# ---------------------------------------------------------------- the two loops

def _cycle(y, specs, labels) -> tuple[list[str], float]:
    """Four blocks in a 2 x 2 cycle: top-left → top-right → bottom-right → bottom-left → top-left."""
    cw, x1, x2 = 316, 28, 28 + 316 + 32
    rows = []
    out = []
    for r in range(2):
        hs = []
        for c in range(2):
            role, title, lines = specs[r * 2 + c]
            hs.append(block(0, 0, cw, role, title, lines)[1])
        rows.append(max(hs))
    yy = [y, y + rows[0] + 44]
    for r in range(2):
        for c in range(2):
            role, title, lines = specs[r * 2 + c]
            b, _ = block((x1, x2)[c], yy[r], cw, role, title, lines, min_h=rows[r])
            out += b
    mid0, mid1 = yy[0] + rows[0] / 2, yy[1] + rows[1] / 2
    out += arrow([(x1 + cw + 4, mid0), (x2 - 6, mid0)])                                           # TL → TR
    out += arrow([(x2 + cw / 2, yy[0] + rows[0] + 4), (x2 + cw / 2, yy[1] - 6)], label=labels[1],
                 at=(x2 + cw / 2 + 10, yy[0] + rows[0] + 27), anchor="start")                     # TR → BR
    out += arrow([(x2 - 4, mid1), (x1 + cw + 6, mid1)])                                           # BR → BL
    out += arrow([(x1 + cw / 2, yy[1] - 4), (x1 + cw / 2, yy[0] + rows[0] + 6)], label=labels[3],
                 at=(x1 + cw / 2 + 10, yy[0] + rows[0] + 27), anchor="start")                     # BL → TL
    return out, yy[1] + rows[1]


def meta_svg() -> str:
    body, y = header("The discovery loop inside the meta-loop",
                     "An agent studies one system and sees only its workspace. The evaluator holds the truth. An analyst "
                     "improves the agent's setup from the records, and systems it never saw judge each change.")
    body += section(y + 6, "Discovery loop · one study")
    b, y = _cycle(y + 30, [  # order: top-left, top-right, bottom-left, bottom-right
        ("focus", "Discovery agent", ["Two episodes of 20 turns; its prompt plus the state of its own study."]),
        ("check", "Tools, in a sandbox", ["bash on training and validation data; record; check; submit."]),
        ("agent", "State and agenda", ["Rendered from the record at the start of each episode."]),
        ("data", "Lab record", ["Hypotheses, tests, verdicts, scripts; every turn and its cost."]),
    ], ["", "writes", "", "reads"])
    body += b
    eb, eh = block(28, y + 36, W - 56, "evaluator", "Evaluator (holds the truth)",
                   ["After the run: scores the graph, the equations and interventions, and checks every claim the agent made. "
                    "The agent only ever sees validation R²."])
    body += arrow([(28 + 32 + 316 + 316 / 2, y + 4), (28 + 32 + 316 + 316 / 2, y + 30)], label="after the run",
                  at=(28 + 32 + 316 + 316 / 2 + 10, y + 22), anchor="start")
    body += eb
    y += 36 + eh + 40
    body += section(y, "Meta-loop · one generation")
    b, y = _cycle(y + 24, [
        ("data", "Campaign", ["Many studies in parallel, with a budget checked before the start."]),
        ("data", "Evidence pack", ["Training systems only: the raw records, not conclusions."]),
        ("focus", "Next setup", ["Kept only if no guard fails: no system names, no method recipes, no longer than its parent."]),
        ("meta", "Analyst", ["A diagnosis with cited evidence, and one change with a predicted effect."]),
    ], ["", "reads", "", "runs"])
    body += b
    jb, jh = block(28, y + 36, W - 56, "evaluator", "Selection and the final judge",
                   ["Selection systems choose which setups become parents (noise-aware). Test systems are used once, at the end."])
    body += arrow([(28 + 316 / 2, y + 4), (28 + 316 / 2, y + 30)], label="scored on", at=(28 + 316 / 2 + 10, y + 22), anchor="start")
    body += jb
    y += 36 + jh + 40
    body += section(y, "Who sees what")
    cols = ["training data", "held-out data", "truth", "validation R²"]
    rows = [("Discovery agent", ["yes", "no", "no", "on submit"]), ("Analyst", ["its records", "no", "training systems", "yes"]),
            ("Evaluator", ["yes", "yes", "yes", "yes"])]
    cx = [200, 330, 460, 590]
    y += 40
    for c, name in zip(cx, cols):
        body.append(t(c + 50, y, name, "ds", "middle"))
    y += 14
    for name, cells in rows:
        body.append(f'<rect x="28" y="{y}" width="{W - 56}" height="40" rx="12" {tint("check")}/>')
        body.append(t(44, y + 26, name, "dh"))
        for c, v in zip(cx, cells):
            if v in ("yes", "no"):
                body.append(f'<circle cx="{c + 50}" cy="{y + 20}" r="7" '
                            + (f'fill="{DAY["accent"]}" class="accf"/>' if v == "yes" else
                               f'fill="none" stroke="{DAY["pencil"]}" stroke-width="2" class="pen"/>'))
            else:
                body.append(t(c + 50, y + 25, v, "ds", "middle"))
        y += 48
    body.append(t(28, y + 14, "Filled: sees it. Open: never sees it.", "ds"))
    return svg(y + 34, body, "CD² architecture: the discovery loop and the meta-loop")


# ---------------------------------------------------------------- how a hypothesis is checked

CHECKS = [
    ("1 · Generate", "A claim about links, with a criterion set before the test.",
     ["names its links and a criterion", "new: not a repeat, not already settled", "has a rival: absence as well as presence"],
     ["right before any test, against chance", "true links ever proposed"]),
    ("2 · Test", "A script, run on the data, judged by the criterion.",
     ["tested at all, and decided", "replicated; checked on other data"],
     ["supports right claims, refutes wrong ones"]),
    ("3 · Decide", "Supported or refuted puts a link in or out.",
     ["revised after a failure"],
     ["share of decisions right", "right minus wrong, test by test"]),
    ("4 · Final graph", "The submission the agent chooses.",
     ["agrees with its own verdicts (coherence)"],
     ["graph AUROC against the true graph"]),
]


def checks_svg(checks=CHECKS) -> str:
    body, y = header("How each hypothesis is checked",
                     "Every hypothesis the agent records is replayed in order. Checks without truth work on any task and can be "
                     "given to the agent and the meta-loop; checks with truth say which of them to trust.")
    lx, lw, rx, rw = 28, 236, 28 + 236 + 28, W - 28 - (28 + 236 + 28)
    body.append(f'<rect x="{rx}" y="{y + 2}" width="14" height="14" rx="4" {tint("check")}/>')
    body.append(t(rx + 22, y + 14, "without truth", "ds"))
    body.append(f'<rect x="{rx + 150}" y="{y + 2}" width="14" height="14" rx="4" {tint("evaluator")}/>')
    body.append(t(rx + 172, y + 14, "with truth (evaluator only)", "ds"))
    y += 32
    prev = None
    for stage, desc, free, truth in checks:
        fb, fh = block(rx, y, rw, "check", None, ["· " + s for s in free])
        tb, th = block(rx, y + fh + 8, rw, "evaluator", None, ["· " + s for s in truth])
        h = fh + 8 + th
        sb, _ = block(lx, y, lw, "agent", stage, [desc], min_h=h)
        body += sb + fb + tb
        body += arrow([(lx + lw + 4, y + h / 2), (rx - 6, y + h / 2)], role="pen")
        if prev is not None:
            body += arrow([(lx + lw / 2, prev + 2), (lx + lw / 2, y - 4)])
        prev = y + h
        y += h + 26
    y -= 10
    b, h = block(28, y, W - 56, "focus", "Which checks can be trusted",
                 ["A check without truth counts only if it tracks the truth across studies, within each system. "
                  "Coherence does; most others do not on their own."])
    body += b
    return svg(y + h + 24, body, "How each hypothesis is checked")


# ---------------------------------------------------------------- tier 0: program evolution with a gate

def loop_svg() -> str:
    body, y = header("Tier 0: one episode of program evolution",
                     "The LLM only writes programs. A screen and a gate, with no LLM, decide what counts.")
    cw = 200
    xs = [28, 28 + cw + 32, 28 + 2 * (cw + 32)]
    top = [("data", "Archive", ["Every attempt and its verdict; accepted programs are parents."]),
           ("agent", "Proposer (LLM)", ["Sees the parent's code and scores; writes a new program."]),
           ("focus", "Candidate", ["discover(X) → which series drive which."])]
    bot = [("data", "Record", ["The verdict goes back to the archive."]),
           ("evaluator", "Gate", ["Validation systems: a gain over the parent, beyond noise."]),
           ("evaluator", "Screen", ["Search systems: hard checks, then beat the parent."])]
    h1 = max(block(0, 0, cw, *s)[1] for s in top)
    h2 = max(block(0, 0, cw, *s)[1] for s in bot)
    y2 = y + h1 + 48
    for x, s in zip(xs, top):
        body += block(x, y, cw, *s, min_h=h1)[0]
    for x, s in zip(xs, bot):
        body += block(x, y2, cw, *s, min_h=h2)[0]
    body += arrow([(xs[0] + cw + 4, y + h1 / 2), (xs[1] - 6, y + h1 / 2)])
    body += arrow([(xs[1] + cw + 4, y + h1 / 2), (xs[2] - 6, y + h1 / 2)])
    body += arrow([(xs[2] + cw / 2, y + h1 + 4), (xs[2] + cw / 2, y2 - 6)])
    body += arrow([(xs[2] - 4, y2 + h2 / 2), (xs[1] + cw + 6, y2 + h2 / 2)])
    body += arrow([(xs[1] - 4, y2 + h2 / 2), (xs[0] + cw + 6, y2 + h2 / 2)])
    body += arrow([(xs[0] + cw / 2, y2 - 4), (xs[0] + cw / 2, y + h1 + 6)], role="acc", label="accepted: a parent",
                  at=(xs[0] + cw / 2 + 10, y + h1 + 30), anchor="start")
    y = y2 + h2 + 30
    body.append(t(28, y, "After the last episode, the best accepted program is scored once on held-out systems.", "ds"))
    return svg(y + 22, body, "Tier 0: one episode of program evolution")


def build(root: Path) -> list[Path]:
    out = root / "docs" / "figures"
    out.mkdir(parents=True, exist_ok=True)
    paths = []
    for name, fn in (("journey.svg", journey_svg), ("meta_loop.svg", meta_svg), ("hypothesis_checks.svg", checks_svg),
                     ("loop.svg", loop_svg)):
        (out / name).write_text(fn())
        paths.append(out / name)
    return paths
