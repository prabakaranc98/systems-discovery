"""SVG figures in the pracha.me house style, with no plotting dependency.

House rules (prabakaranc98.github.io/figures/FIGURES.md; colours and type from pracha.me/design/):
  marks in the order of making: pencil for construction and notes, ink for what is true (data,
  the lines of a diagram), at most one wash (the block you design), at most one accent point
  (the single result). One pigment per element. Nothing overlaps: free labels carry a paper halo.
  Labels are upright sans, placed beside what they name; values and ticks in mono. Corners square.
Every figure follows night: day colours are written as attributes (any renderer shows them) and
CSS classes switch to the night values under prefers-color-scheme: dark.
Every mark has a <title> for hover; RESULTS.md carries the same numbers as tables.
"""
from __future__ import annotations

import math
from html import escape

from .motifs import Motif

DAY = {"paper": "#ffffff", "ink": "#1d211f", "ink2": "#43473c", "pencil": "#6c7062", "rule": "#e1e6dc",
       "rule2": "#c7cfbf", "title": "#1d4a32", "label": "#666c3a", "accent": "#2e6b27", "wash": "#1e4620",
       "rest": "#a7b8a0"}
NIGHT = {"paper": "#131a15", "ink": "#eef1ec", "ink2": "#c8cfc3", "pencil": "#959c8f", "rule": "#243028",
         "rule2": "#36443a", "title": "#b4cba6", "label": "#bcbf8a", "accent": "#8fa588", "wash": "#a7b8a0",
         "rest": "#6f8068"}
SERIES = ["ink", "pencil", "rest", "ink2"]  # bars: one pigment family, separated by lightness, with a legend
TEXT = "'Avenir Next', 'Nunito Sans', Figtree, system-ui, sans-serif"
LABEL = "'Avenir Next Condensed', 'Barlow Semi Condensed', 'Avenir Next', sans-serif"
MONO = "'JetBrains Mono', ui-monospace, Menlo, monospace"
_night = " ".join(f".f-{k}{{fill:{v}}} .k-{k}{{stroke:{v}}}" for k, v in NIGHT.items())
STYLE = f"""<style>
.viz text {{ font-family:{TEXT}; font-size:12px; fill:{DAY['ink']}; }}
.viz text.title {{ font-size:15px; font-weight:600; fill:{DAY['title']}; }}
.viz text.h3 {{ font-size:13px; font-weight:600; }}
.viz text.body2 {{ font-size:11px; fill:{DAY['ink2']}; }}
.viz text.t2 {{ font-size:11px; fill:{DAY['pencil']}; }}
.viz text.lab {{ font-family:{LABEL}; font-size:12px; font-weight:600; fill:{DAY['label']}; }}
.viz text.mono {{ font-family:{MONO}; font-size:10px; fill:{DAY['pencil']}; }}
.viz text.acc {{ font-weight:600; fill:{DAY['accent']}; }}
.viz text.free {{ paint-order:stroke fill; stroke:{DAY['paper']}; stroke-width:3.5px; stroke-linejoin:round; }}
@media (prefers-color-scheme: dark) {{ {_night}
  .viz text {{ fill:{NIGHT['ink']}; }} .viz text.title {{ fill:{NIGHT['title']}; }} .viz text.body2 {{ fill:{NIGHT['ink2']}; }}
  .viz text.t2, .viz text.mono {{ fill:{NIGHT['pencil']}; }} .viz text.lab {{ fill:{NIGHT['label']}; }}
  .viz text.acc {{ fill:{NIGHT['accent']}; }} .viz text.free {{ stroke:{NIGHT['paper']}; }} }}
</style>"""


def paint(fill: str | None = None, stroke: str | None = None, width: float = 0, dash: str = "", opacity: float | None = None) -> str:
    """Day colours as attributes; classes switch them at night."""
    attrs, classes = [], []
    if fill:
        attrs.append(f'fill="{DAY[fill]}"')
        classes.append(f"f-{fill}")
        if opacity is not None:
            attrs.append(f'fill-opacity="{opacity}"')
    else:
        attrs.append('fill="none"')
    if stroke:
        attrs.append(f'stroke="{DAY[stroke]}" stroke-width="{width}" stroke-linecap="round"')
        classes.append(f"k-{stroke}")
    if dash:
        attrs.append(f'stroke-dasharray="{dash}"')
    return " ".join(attrs) + f' class="{" ".join(classes)}"'


def _svg(w: int, h: int, body: list[str], label: str) -> str:
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" class="viz" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{escape(label)}">', f"<title>{escape(label)}</title>",
        STYLE, f'<rect width="{w}" height="{h}" {paint("paper")}/>', *body, "</svg>",
    ])


def _text(x, y, s, cls="", anchor="start") -> str:
    c = f' class="{cls}"' if cls else ""
    return f'<text x="{x:.1f}" y="{y:.1f}"{c} text-anchor="{anchor}">{escape(str(s))}</text>'


def _line(x1, y1, x2, y2, stroke="rule", width=1.0, dash="", extra="") -> str:
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {paint(None, stroke, width, dash)} {extra}/>'


def _markers(*roles: str) -> str:
    out = ["<defs>"]
    for r in roles:
        out.append(f'<marker id="m-{r}" viewBox="0 0 8 8" refX="8" refY="4" markerWidth="7" markerHeight="7" '
                   f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L8,4 L0,8 z" {paint(r)}/></marker>')
        out.append(f'<marker id="m-{r}-start" viewBox="0 0 8 8" refX="0" refY="4" markerWidth="7" markerHeight="7" '
                   f'markerUnits="userSpaceOnUse" orient="auto"><path d="M8,0 L0,4 L8,8 z" {paint(r)}/></marker>')
    return "".join(out) + "</defs>"


def _wrap(s: str, width: int) -> list[str]:
    lines, cur = [], ""
    for word in s.split():
        if len(cur) + len(word) + 1 > width and cur:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    return lines + ([cur] if cur else [])


def _accent_point(x: float, y: float, r: float = 4.5, tip: str = "") -> str:
    """The one accent point: solid, with a paper ring."""
    t = f"<title>{escape(tip)}</title>" if tip else ""
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" {paint("accent", "paper", 2)}>{t}</circle>'


# ---------------------------------------------------------------- motif diagrams

def _layout(nodes, cx: float, cy: float, scale: float = 1.0) -> dict[str, tuple[float, float]]:
    if len(nodes) == 3:  # triangle: first bottom-left, second top, third bottom-right
        off = [(-75, 40), (0, -40), (75, 40)]
    elif len(nodes) == 4:  # diamond: first top, then left, bottom, right
        off = [(0, -55), (-80, 5), (0, 55), (80, 5)]
    else:
        off = [(75 * math.cos(2 * math.pi * k / len(nodes) - math.pi / 2),
                55 * math.sin(2 * math.pi * k / len(nodes) - math.pi / 2)) for k in range(len(nodes))]
    return {v: (cx + dx * scale, cy + dy * scale) for v, (dx, dy) in zip(nodes, off)}


def _arrow(p, q, role: str, width: float = 1.3, dash: str = "", both: bool = False, r: float = 17,
           label: str = "", tip: str = "") -> str:
    (x1, y1), (x2, y2) = p, q
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    a = (x1 + ux * (r + (2 if both else 0)), y1 + uy * (r + (2 if both else 0)))
    b = (x2 - ux * (r + 2), y2 - uy * (r + 2))
    start = f' marker-start="url(#m-{role}-start)"' if both else ""
    out = [_line(*a, *b, role, width, dash, f'marker-end="url(#m-{role})"{start}').replace(
        "/>", f"><title>{escape(tip)}</title></line>")]
    if label:
        out.append(_text((x1 + x2) / 2 - uy * 12, (y1 + y2) / 2 + ux * 12 + 4, label, "mono free", "middle"))
    return "".join(out)


def motifs_svg(motifs: tuple[Motif, ...], cols: int = 3, title: str = "Tier-0 systems: textbook causal motifs") -> str:
    pw, ph, top = 270, 250, 70
    rows = math.ceil(len(motifs) / cols)
    w, h = pw * cols + 20, top + ph * rows
    body = [_markers("ink", "pencil"), _text(20, 28, title, "title"),
            _line(20, 50, 44, 50, "ink", 1.3, extra='marker-end="url(#m-ink)"'), _text(52, 54, "causal edge (number = lag)", "t2"),
            _line(214, 50, 238, 50, "pencil", 1.2, "4 3", 'marker-end="url(#m-pencil)"'), _text(246, 54, "trap: a tempting non-edge", "t2"),
            f'<circle cx="418" cy="50" r="7" {paint(None, "pencil", 1.2, "3 2")}/>', _text(430, 54, "hidden node, never observed", "t2")]
    for k, m in enumerate(motifs):
        ox, oy = 10 + (k % cols) * pw, top + (k // cols) * ph
        pos = {v: (ox + px, oy + py) for v, (px, py) in _layout(m.nodes, pw / 2, 105).items()}
        body.append(_text(ox + 14, oy + 22, m.name, "lab"))
        traps = set(m.traps)
        for a, b in sorted(traps):
            both = (b, a) in traps
            if both and a > b:
                continue
            body.append(_arrow(pos[a], pos[b], "pencil", 1.2, "4 3", both, tip=f"trap: {a}{'↔' if both else '→'}{b} is not an edge"))
        for e in m.edges:
            body.append(_arrow(pos[e.src], pos[e.dst], "ink", 1.3, "5 3" if e.src in m.hidden else "",
                               label=str(e.lag), tip=f"{e.src} → {e.dst} at lag {e.lag}"))
        for v, (x, y) in pos.items():
            hidden = v in m.hidden
            style = paint("paper", "pencil", 1.2, "3 2") if hidden else paint("paper", "ink", 1.2)
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" {style}><title>{v}{" (hidden)" if hidden else ""}</title></circle>')
            body.append(_text(x, y + 4, v, "t2" if hidden else "", "middle"))
        for i, line in enumerate(_wrap(m.note, 42)[:2]):
            body.append(_text(ox + 14, oy + 205 + 15 * i, line, "body2"))
    return _svg(w, h, body, title)


# ---------------------------------------------------------------- charts

def _best_on_line(trace: list[dict]):
    gated = any("status" in t for t in trace)
    score = (lambda t: t.get("val")) if gated else (lambda t: t["score"])
    ok = (lambda t: t.get("status") in ("seed", "accepted")) if gated else (lambda t: t["valid"])
    return gated, score, ok


def progress_svg(trace: list[dict], title: str, subtitle: str, heldout_best: float | None = None) -> str:
    """Per submission: its search score as an ink dot (rest colour if the gate rejected it, x if invalid).
    The ink step line is the best accepted program's validation score; the accent point is where it ends."""
    w, h, L, R, T, B = 720, 360, 60, 170, 66, 64
    gated, line_score, eligible = _best_on_line(trace)
    n = max(len(trace) - 1, 1)
    values = [t["score"] for t in trace if t["valid"]] + [line_score(t) for t in trace if eligible(t) and line_score(t) is not None]
    lo, hi = max(0.0, math.floor((min(values) - 0.05) * 20) / 20), 1.0
    X = lambda i: L + i / n * (w - L - R)  # noqa: E731
    Y = lambda v: (h - B - 22) - (v - lo) / (hi - lo) * (h - B - 22 - T)  # noqa: E731
    band = h - B - 4
    body = [_text(20, 26, title, "title"), _text(20, 44, subtitle, "t2")]
    step = 0.05 if hi - lo <= 0.3 else 0.1
    for k in range(int(round((hi - lo) / step)) + 1):
        v = lo + step * k
        body += [_line(L, Y(v), w - R, Y(v), "rule"), _text(L - 8, Y(v) + 3.5, f"{v:.2f}", "mono", "end")]
    body.append(_text(L - 8, band + 4, "invalid", "lab", "end"))
    for i in range(0, n + 1, max(1, n // 10)):
        body.append(_text(X(i), h - B + 18, i, "mono", "middle"))
    body.append(_text((L + w - R) / 2, h - 20, "submission", "lab", "middle"))
    seed = line_score(trace[0])
    body += [_line(L, Y(seed), w - R, Y(seed), "pencil", 1, "4 4"), _text(w - R + 10, Y(seed) + 4, f"seed {seed:.3f}", "t2")]
    best, pts, best_id = -1.0, [], trace[0]["id"]
    for t in trace:
        v = line_score(t)
        if eligible(t) and v is not None and v > best:
            if pts:
                pts.append((X(t["id"]), pts[-1][1]))
            best, best_id = v, t["id"]
            pts.append((X(t["id"]), Y(best)))
    pts.append((X(n), pts[-1][1]))
    body.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" {paint(None, "ink", 1.3)}/>')
    for t in trace:
        x = X(t["id"])
        tip = (f"#{t['id']} from #{t['parent']}: search " + (f"{t['score']:.3f}" if t["valid"] else "invalid")
               + (f", {t.get('status')}" if gated else "") + (f", validation {t['val']:.3f}" if t.get("val") is not None else ""))
        if t["valid"]:
            role = "ink" if (not gated or eligible(t)) else "rest"
            body.append(f'<circle cx="{x:.1f}" cy="{Y(t["score"]):.1f}" r="3.5" {paint(role)}><title>{escape(tip)}</title></circle>')
        else:
            body.append(f'<g {paint(None, "pencil", 1.3)}><title>{escape(tip)}</title>'
                        f'<line x1="{x-4:.1f}" y1="{band-4:.1f}" x2="{x+4:.1f}" y2="{band+4:.1f}"/>'
                        f'<line x1="{x-4:.1f}" y1="{band+4:.1f}" x2="{x+4:.1f}" y2="{band-4:.1f}"/></g>')
    ex, ey = pts[-1]
    body.append(_accent_point(ex, ey, tip=f"best accepted program #{best_id}"))
    body.append(_text(w - R + 10, ey - 6, f"best #{best_id}: {best:.3f}" + (" (validation)" if gated else ""), "acc free"))
    if heldout_best is not None:
        body.append(_text(w - R + 10, ey + 10, f"held-out {heldout_best:.3f}", "t2 free"))
    if gated:
        body += [f'<circle cx="{w - R + 14}" cy="{h - 44}" r="3.5" {paint("ink")}/>', _text(w - R + 24, h - 40, "accepted by the gate", "t2"),
                 f'<circle cx="{w - R + 14}" cy="{h - 28}" r="3.5" {paint("rest")}/>', _text(w - R + 24, h - 24, "rejected", "t2")]
    return _svg(w, h, body, title)


def _bar(x0: float, x1: float, y: float, hgt: float, role: str, tip: str) -> str:
    return (f'<rect x="{x0:.1f}" y="{y:.1f}" width="{max(x1 - x0, 0):.1f}" height="{hgt:.1f}" {paint(role)}>'
            f"<title>{escape(tip)}</title></rect>")


def compare_svg(series: dict[str, dict[str, float]], categories: list[str], title: str, subtitle: str) -> str:
    """Horizontal grouped bars: AUROC per system type for up to 4 programs; chance at 0.5 in pencil."""
    names = list(series)[:4]
    bh, gap, group_gap = 9, 2, 14
    gh = len(names) * (bh + gap) - gap
    w, L, R, T = 720, 110, 40, 92
    h = T + len(categories) * (gh + group_gap) + 44
    X = lambda v: L + v * (w - L - R)  # noqa: E731
    body = [_text(20, 26, title, "title"), _text(20, 44, subtitle, "t2")]
    lx = 20
    for k, name in enumerate(names):
        body += [f'<rect x="{lx}" y="58" width="11" height="11" {paint(SERIES[k])}/>', _text(lx + 17, 68, name, "t2")]
        lx += 32 + 6.6 * len(name)
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        body.append(_line(X(v), T - 6, X(v), h - 36, "pencil", 1, "4 4") if v == 0.5 else _line(X(v), T - 6, X(v), h - 36, "rule"))
        body.append(_text(X(v), h - 20, f"{v:.2f}", "mono", "middle"))
    body.append(_text(X(0.5) + 4, T - 10, "chance", "t2"))
    body.append(_text((L + w - R) / 2, h - 4, "AUROC on held-out systems", "lab", "middle"))
    for c, cat in enumerate(categories):
        y0 = T + c * (gh + group_gap)
        body.append(_text(L - 10, y0 + gh / 2 + 4, cat, "lab", "end"))
        for k, name in enumerate(names):
            v = series[name].get(cat, float("nan"))
            if not math.isnan(v):
                body.append(_bar(X(0), X(v), y0 + k * (bh + gap), bh, SERIES[k], f"{name}, {cat}: {v:.3f}"))
    return _svg(w, h, body, title)


# ---------------------------------------------------------------- the loop

def _box(x, y, w, h, title, lines, wash: bool = False) -> list[str]:
    fill = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {paint("wash", opacity=0.10)}/>' if wash else ""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {paint("paper")}/>', fill,
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {paint(None, "rule2", 1.2)}/>',
           _text(x + 12, y + 22, title, "h3")]
    out += [_text(x + 12, y + 41 + 15 * i, s, "body2") for i, s in enumerate(lines)]
    return out


def _path(points, label="", lx=0, ly=0, anchor="middle", role="ink", dash="") -> list[str]:
    d = " ".join(f"{x},{y}" for x, y in points)
    out = [f'<polyline points="{d}" {paint(None, role, 1.3, dash)} marker-end="url(#m-{role})"/>']
    return out + ([_text(lx, ly, label, "lab free", anchor)] if label else [])


def loop_svg(greedy: float = 0.7, top_k: int = 4) -> str:
    w, h = 940, 540
    body = [_markers("ink", "pencil"),
            _text(24, 30, "One episode of the discovery loop (program-edit 0.2, agent-bash 0.3)", "title"),
            _text(24, 48, "The proposer only writes programs. The screen and the gate, which use no LLM, decide what counts.", "t2")]
    body += _box(24, 205, 200, 118, "Archive", ["every attempt, with its verdict;", "only accepted programs", "and the seed are parents;",
                                                 "best = highest validation score"])
    body += _box(300, 70, 320, 150, "Proposer (LLM)", ["program-edit: one call, no tools; sees the", "parent's code, its scores, recent verdicts",
                                                        "agent: bash in the sandbox, notes.md, a meter;", "submit(program, parent, hypothesis,",
                                                        "prediction); reflects into notes at the end"])
    body += _box(700, 82, 210, 74, "Candidate program", ["discover(X, max_lag) → S", "S[i, j]: does i cause j?"], wash=True)
    body.append(f'<rect x="652" y="196" width="276" height="270" {paint(None, "pencil", 1, "5 4")}/>')
    body.append(_text(664, 214, "sandbox: no network, no files, no keys", "t2"))
    body += _box(668, 224, 244, 96, "Screen: search systems", ["hard checks: static, finite, deterministic,", "order-invariant, control at chance",
                                                                "passes if it beats its parent"])
    body += _box(668, 352, 244, 96, "Gate: validation systems", ["paired gain over the parent;", "accepted if the one-sided",
                                                                  "lower bound is above 0"])
    body += _box(300, 380, 300, 80, "Tasks (data/)", ["search, validation, held-out (end only);", "series go in, true graphs stay outside"])
    body += _path([(224, 236), (298, 160)], "1 select", 150, 190, "start")
    body += _path([(620, 118), (698, 118)], "2 propose", 659, 108)
    body += _path([(880, 156), (880, 222)], "3 screen", 872, 180, "end")
    body += _path([(790, 320), (790, 350)], "4 gate", 800, 340, "start")
    body += _path([(700, 448), (700, 492), (124, 492), (124, 325)], "5 record the verdict", 410, 484)
    body += _path([(600, 420), (666, 420)], "series X", 633, 410)
    body.append(_accent_point(700, 480, tip="an accepted program: the result of an episode"))
    body.append(_text(712, 484, "accepted: becomes a parent", "acc free"))
    body += _path([(668, 272), (640, 272), (640, 232), (600, 232), (600, 222)], role="pencil", dash="4 3")
    body.append(_text(588, 262, "feedback: scores, verdict,", "t2 free", "end"))
    body.append(_text(588, 276, "predictions true or not", "t2 free", "end"))
    body.append(_text(24, 524, "After the last episode the seed and the best accepted program are scored once on held-out systems "
                               "and assessed on accuracy, theory, verifiability and explainability.", "t2"))
    return _svg(w, h, body, "Diagram of one discovery-loop episode")


# ---------------------------------------------------------------- discovered graphs over the run

def graphs_svg(snaps: list[dict], motifs: list[str], title: str, subtitle: str) -> str:
    """Rows: system types. Columns: programs on the improvement path (seed, then each new best).
    Ink: true edge found (width = share of held-out systems where it is in the top k). Pencil dashed:
    a false edge in the top k. Ink dotted: a true edge missed (under 20%)."""
    pw, ph, left, top, r = 160, 118, 96, 132, 11
    w, h = left + pw * len(snaps) + 16, top + ph * len(motifs) + 12
    body = [_markers("ink", "pencil"), _text(20, 26, title, "title"), _text(20, 44, subtitle, "t2"),
            _line(20, 66, 46, 66, "ink", 2.5, extra='marker-end="url(#m-ink)"'), _text(54, 70, "true edge found", "t2"),
            _line(170, 66, 196, 66, "pencil", 2, "4 3", 'marker-end="url(#m-pencil)"'), _text(204, 70, "false edge in the top k", "t2"),
            _line(360, 66, 386, 66, "ink", 1, "1.5 3", 'marker-end="url(#m-ink)"'), _text(394, 70, "true edge missed (under 20%)", "t2")]
    for c, snap in enumerate(snaps):
        x0 = left + c * pw
        head = "seed" if c == 0 else f"step {c}: #{snap['id']}"
        body += [_text(x0 + pw / 2, 100, head, "lab", "middle"),
                 _text(x0 + pw / 2, 116, f"search {snap['search']:.3f}, held-out {snap['heldout']:.3f}", "mono", "middle")]
    for row, m in enumerate(motifs):
        y0 = top + row * ph
        body.append(_text(left - 12, y0 + ph / 2 + 4, m, "lab", "end"))
        for c, snap in enumerate(snaps):
            g = snap["graphs"].get(m)
            if not g:
                continue
            pos = _layout(g["names"], left + c * pw + pw / 2, y0 + ph / 2 + 2, 0.72)
            names, freq, truth = g["names"], g["freq"], g["truth"]
            n = len(names)
            drawn = {(i, j) for i in range(n) for j in range(n) if i != j and (truth[i][j] or freq[i][j] >= 0.2)}
            for i, j in sorted(drawn):
                (x1, y1), (x2, y2) = pos[names[i]], pos[names[j]]
                d = math.hypot(x2 - x1, y2 - y1)
                ux, uy = (x2 - x1) / d, (y2 - y1) / d
                shift = 3.5 if (j, i) in drawn else 0.0
                ox, oy = -uy * shift, ux * shift
                a = (x1 + ux * r + ox, y1 + uy * r + oy)
                b = (x2 - ux * (r + 1) + ox, y2 - uy * (r + 1) + oy)
                f = freq[i][j]
                if truth[i][j] and f >= 0.2:
                    role, width, dash, kind = "ink", 0.8 + 2.4 * f, "", "true edge"
                elif truth[i][j]:
                    role, width, dash, kind = "ink", 1, "1.5 3", "true edge, missed"
                else:
                    role, width, dash, kind = "pencil", 0.8 + 2.0 * f, "4 3", "false edge"
                tip = f"{m}: {names[i]}→{names[j]} ({kind}), in the top k for {f:.0%} of held-out systems"
                body.append(_line(*a, *b, role, width, dash, f'marker-end="url(#m-{role})"').replace(
                    "/>", f"><title>{escape(tip)}</title></line>"))
            for v, (x, y) in pos.items():
                body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" {paint("paper", "ink", 1)}/>')
                body.append(_text(x, y + 4, v, "t2", "middle"))
    return _svg(w, h, body, title)


# ---------------------------------------------------------------- the hypothesis tree of a run

def tree_svg(rows: list[dict], title: str, subtitle: str) -> str:
    """Each program is a node under its parent. Ink: better than its parent; rest colour: worse;
    pencil x: invalid. An ink ring marks a program accepted by the gate (older runs: a new best).
    The accent point is the run's best program. Tooltips carry each node's hypothesis."""
    by_id = {r["id"]: r for r in rows}
    kids: dict[int, list[int]] = {}
    for r in rows:
        if r["parent"] is not None:
            kids.setdefault(r["parent"], []).append(r["id"])
    pos, slot = {}, [0]

    def place(i: int, depth: int) -> float:
        ys = [place(c, depth + 1) for c in sorted(kids.get(i, []))]
        y = sum(ys) / len(ys) if ys else slot[0]
        if not ys:
            slot[0] += 1
        pos[i] = (depth, y)
        return y

    root = next(r["id"] for r in rows if r["parent"] is None)
    place(root, 0)
    depth = max(d for d, _ in pos.values())
    dx, dy, L, T = 265, 36, 40, 100
    w, h = L + dx * depth + 280, T + dy * max(slot[0], 1) + 20
    X = lambda i: L + pos[i][0] * dx  # noqa: E731
    Y = lambda i: T + pos[i][1] * dy  # noqa: E731
    gated = any("status" in r for r in rows)
    eligible = [r for r in rows if (r.get("status") in ("seed", "accepted") if gated else r["valid"])]
    best_id = max(eligible, key=lambda r: (r.get("val_score") if gated and r.get("val_score") is not None else r["score"]))["id"]
    body = [_text(20, 26, title, "title"), _text(20, 44, subtitle, "t2"),
            f'<circle cx="26" cy="66" r="5" {paint("ink")}/>', _text(38, 70, "better than its parent", "t2"),
            f'<circle cx="190" cy="66" r="5" {paint("rest")}/>', _text(202, 70, "worse", "t2"),
            _text(262, 70, "×", "t2", "middle"), _text(272, 70, "invalid", "t2"),
            f'<circle cx="336" cy="66" r="8" {paint(None, "ink", 1.3)}/>', _text(350, 70, "ring: accepted by the gate", "t2"),
            _accent_point(536, 66), _text(548, 70, "the run's best program", "t2")]
    for r in rows:
        if r["parent"] is not None:
            p = r["parent"]
            mx = (X(p) + X(r["id"])) / 2
            body.append(f'<path d="M{X(p):.1f},{Y(p):.1f} C{mx:.1f},{Y(p):.1f} {mx:.1f},{Y(r["id"]):.1f} {X(r["id"]):.1f},{Y(r["id"]):.1f}" '
                        f'{paint(None, "rule2", 1.2)}/>')
    for r in sorted(rows, key=lambda r: r["id"]):
        i, x, y = r["id"], X(r["id"]), Y(r["id"])
        p = by_id.get(r["parent"])
        delta = r["score"] - p["score"] if p and r["valid"] else None
        if delta is not None and abs(delta) < 5e-4:
            delta = 0.0
        tip = escape(f"#{i} from #{r['parent']}: " + (f"{r['score']:.3f} ({delta:+.3f})" if delta is not None else
                     ("seed" if p is None else "invalid")) + (f", {r['status']}" if gated else "") + f". {r.get('rationale', '')[:300]}")
        if not r["valid"]:
            body.append(f'<g {paint(None, "pencil", 1.3)}><title>{tip}</title><line x1="{x-5:.1f}" y1="{y-5:.1f}" x2="{x+5:.1f}" y2="{y+5:.1f}"/>'
                        f'<line x1="{x-5:.1f}" y1="{y+5:.1f}" x2="{x+5:.1f}" y2="{y-5:.1f}"/></g>')
        elif i == best_id:
            body.append(_accent_point(x, y, 5.5, tip=f"best program #{i}"))
        else:
            role = "ink" if p is None or delta > 0 else "rest"
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" {paint(role)}><title>{tip}</title></circle>')
        accepted = (gated and r.get("status") == "accepted")
        if accepted and i != best_id:
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" {paint(None, "ink", 1.3)}/>')
        label = f"#{i} " + (f"{r['score']:.3f}" if r["valid"] else "invalid") + (f" ({delta:+.3f})" if delta is not None else "")
        idea = r.get("rationale", "").split(".")[0]
        for prefix in ("I’d ", "I'd ", "I "):
            idea = idea[len(prefix):] if idea.startswith(prefix) else idea
        body.append(_text(x + 14, y - 1, label, "acc free" if i == best_id else "free"))
        if idea and p is not None:
            body.append(_text(x + 14, y + 12, idea[:38] + ("…" if len(idea) > 38 else ""), "t2 free"))
    return _svg(w, h, body, title)


def meta_svg() -> str:
    """The two loops of agent-study 0.4 and the meta-loop: who runs what, and who can see which data."""
    w, h = 1000, 700
    body = [_markers("ink", "pencil"),
            _text(24, 30, "CD²: the discovery loop inside the meta-loop", "title"),
            _text(24, 48, "The agent sees only its workspace. The evaluator holds the truth. The analyst sees training systems "
                          "only; held-out systems judge each generation.", "t2")]
    # discovery loop (one study)
    body.append(_text(24, 84, "Discovery loop: one study, episodes of 20 turns (gpt-6-luna)", "h3"))
    body += _box(24, 96, 210, 104, "Workspace data", ["train + validation (CSV, or the raw", "files for real data); refs/,",
                                                      "playbook (none / strategy);", "never: held-out, truth"])
    body += _box(262, 96, 220, 104, "Discovery agent", ["system prompt of generation g;", "episode brief; from episode 2 the",
                                                         "state of the study + agenda (0.4)", "rendered from its own record"], wash=True)
    body.append(f'<rect x="250" y="232" width="244" height="160" {paint(None, "pencil", 1, "5 4")}/>')
    body.append(_text(262, 386, "sandbox: no network, no keys, workspace only", "t2"))
    body += _box(262, 248, 220, 116, "Tools", ["bash: scripts on the data", "record: notebook, with guards", "check: rollout, pushes (train data)",
                                               "submit: validation R² only", "(the only score it ever sees)"])
    body += _box(24, 248, 210, 116, "Record of the study", ["lab.jsonl + script snapshots", "trace.jsonl: every turn, cost",
                                                            "sessions/, submissions/", "summary.json, refusals"])
    body += _box(24, 404, 458, 108, "Evaluator (no LLM; holds the truth and the held-out data)",
                 ["after the run: graph AUROC, equation terms, held-out R²;",
                  "implications: interventions, knockouts, forecasts; audit: scripts re-run,",
                  "reasoning (supported and refuted claims against the truth). Selection stays",
                  "truth-free: the chosen submission is the best on validation R²"])
    body += _path([(234, 148), (260, 148)], "reads", 247, 140)
    body += _path([(372, 200), (372, 246)], "calls", 384, 226, "start")
    body += _path([(262, 306), (236, 306)], "writes", 249, 298)
    body += _path([(129, 248), (129, 222), (300, 222), (300, 202)], "next episode: state + agenda", 186, 216, "middle", "pencil", "4 3")
    body += _path([(129, 364), (129, 402)], "", 0, 0)
    # meta-loop (one generation)
    body.append(_text(526, 84, "Meta-loop: one generation (analyst: gpt-6-sol)", "h3"))
    body += _box(526, 96, 210, 104, "Campaign, generation g", ["5 systems × 2 replicates,", "in parallel; budget and model",
                                                               "ledger checked before start;", "every study audited"])
    body += _box(764, 96, 212, 104, "Evidence pack", ["training systems only: each", "hypothesis (type, criterion, value,",
                                                      "verdict, truth check), outcomes,", "tree shape; raw, not conclusions"])
    body += _box(764, 228, 212, 116, "Analyst", ["reads the pack and the agent's", "prompt; told what to chase;",
                                                 "returns a diagnosis with cited", "evidence and changes with", "predicted, measurable effects"], wash=True)
    body += _box(764, 372, 212, 104, "Guards", ["no added line may name a", "system's variables or domain;",
                                                "placeholders kept; rule, tool and", "budget changes need your approval"])
    body += _box(526, 372, 210, 104, "Generation g+1", ["prompt.md, prompt.diff,", "feedback.md, analysis.json,",
                                                        "evidence.md, analyst_raw.txt:", "a checkpoint, resumable from files"])
    body += _box(526, 228, 210, 116, "Held-out judge", ["EV and climate: never in the", "evidence pack; with the training",
                                                        "systems they score each generation", "→ results/GENERATIONS.md", "(lineage, scores, cost)"])
    body += _path([(736, 148), (762, 148)], "records", 749, 140)
    body += _path([(870, 200), (870, 226)], "", 0, 0)
    body += _path([(870, 344), (870, 370)], "", 0, 0)
    body += _path([(764, 424), (738, 424)], "", 0, 0)
    body += _path([(526, 424), (506, 424), (506, 148), (524, 148)], "runs", 498, 300, "end")
    body += _path([(631, 200), (631, 226)], "", 0, 0)
    body.append(_accent_point(631, 476, tip="the analyst's prompt, applied: the next generation"))
    body.append(_text(643, 494, "the next generation's setup", "acc free"))
    body += _path([(482, 452), (506, 452)], "", 0, 0)
    # data access table
    body.append(_text(24, 530, "Who can see what", "h3"))
    rows = [("", "train + validation", "held-out data", "truth", "validation R²", "other studies"),
            ("discovery agent", "yes (workspace)", "no", "no", "on submit", "playbook strategy only"),
            ("evaluator, audit", "yes", "yes", "yes", "yes", "per study"),
            ("analyst (meta-loop)", "via records", "no", "training systems", "yes", "the whole generation"),
            ("you", "yes", "yes", "yes", "yes", "everything")]
    xs = [24, 200, 360, 490, 610, 730]
    for r, row in enumerate(rows):
        for c, cell in enumerate(row):
            body.append(_text(xs[c], 556 + 22 * r, cell, "h3" if r == 0 or c == 0 else "body2"))
    body.append(_line(24, 562, 976, 562, "rule2", 1))
    return _svg(w, h, body, "CD² architecture: discovery loop and meta-loop")


def journey_svg() -> str:
    """From a simple discovery loop to a meta-loop: what each stage changed and what it taught."""
    w, h = 1000, 560
    body = [_markers("ink", "pencil"),
            _text(24, 30, "How CD² got here: each stage changed one thing, and an experiment said what it was worth", "title"),
            _text(24, 48, "Read left to right, top then bottom. Green: where we are now.", "t2")]
    stages = [
        ("1 · Program evolution", "E001–E003, tier 0", ["an LLM edits a causal-discovery", "program; a gate on validation", "stops over-fitting; one idea found", "in 5 of 6 runs, ties the tuned bar"]),
        ("2 · Agent studies", "E004–E005, 4 systems", ["an agent with bash studies a", "system: graph + equations;", "matches baselines; prediction", "picks padded equations"]),
        ("3 · Lab notebook (0.2)", "E006", ["hypotheses, tests, verdicts", "recorded; traceable, but not", "better: recording is not", "reasoning"]),
        ("4 · Reasoning checks (0.3)", "E007, 5 systems", ["pre-registered criteria, scripts", "re-run: supported claims 93%", "true, but refutations 82% wrong;", "rigor up, reach down"]),
        ("5 · Self-reference (0.4)", "E008, E009", ["the record fed back each episode;", "a truth-free check tool; episodes", "now build on each other; Sol", "keeps rigor and recovers reach"]),
        ("6 · Meta-loop v1", "E010, 3 generations", ["an analyst (Sol) rewrites the", "agent's setup from its traces;", "real fixes, but no selection:", "gains found, then lost"]),
        ("7 · Meta-search v2", "E012", ["archive, noise-aware Pareto", "selection, single changes,", "training / selection / test", "systems; goals, not recipes"]),
    ]
    xs = [24, 270, 516, 762]
    for k, (title, sub, lines) in enumerate(stages):
        row, col = divmod(k, 4)
        x, y = xs[col] if row == 0 else xs[col] + 123, 78 + row * 230
        body += _box(x, y, 214, 150, title, [sub, ""] + lines, wash=(k == len(stages) - 1))
        if k < len(stages) - 1:
            if col < 3 and not (row == 1 and col == 2):
                body += _path([(x + 214, y + 75), (x + 244, y + 75)])
    body += _path([(869, 228), (869, 262), (230, 262), (230, 306)], "", 0, 0)
    body.append(_accent_point(840, 458, tip="where we are now"))
    body.append(_text(24, 488, "What stayed constant: truth-free feedback for the agent; truth only in the evaluator; held-out data never in", "t2"))
    body.append(_text(24, 506, "the workspace; every run versioned, audited and recorded; one experiment card per change, prediction first.", "t2"))
    body.append(_text(24, 530, "Next: harder selection systems, approved code changes (turns, tools), selection as an experiment (E011).", "t2"))
    return _svg(w, h, body, "How CD² got here")
