"""SVG figures with no plotting dependency: motif diagrams, search progress, per-motif comparison.

Colors are the validated categorical palette. Light colors are written as plain attributes so
any renderer shows them; CSS classes switch to the dark steps under prefers-color-scheme: dark.
Every mark has a <title> for hover; RESULTS.md carries the same numbers as tables.
"""
from __future__ import annotations

import math
from html import escape

from .motifs import Motif

FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
LIGHT = {"surface": "#ffffff", "text": "#191919", "text2": "#666666", "grid": "#e6e6e6",
         "s1": "#257de0", "s2": "#f47230", "s3": "#00b894", "s4": "#f2a600"}
DARK = {"surface": "#191919", "text": "#efefef", "text2": "#9c9c9c", "grid": "#383838",
        "s1": "#338ced", "s2": "#e76624", "s3": "#00a888", "s4": "#d28e05"}
SERIES = ["s1", "s2", "s3", "s4"]
_dark = " ".join(f".f-{k}{{fill:{v}}} .k-{k}{{stroke:{v}}}" for k, v in DARK.items())
STYLE = f"""<style>
.viz text {{ font-family:{FONT}; font-size:12px; fill:{LIGHT['text']}; }}
.viz text.t2 {{ font-size:11px; fill:{LIGHT['text2']}; }}
.viz text.title {{ font-size:14px; font-weight:600; }}
@media (prefers-color-scheme: dark) {{ {_dark}
  .viz text {{ fill:{DARK['text']}; }} .viz text.t2 {{ fill:{DARK['text2']}; }} }}
</style>"""


def paint(fill: str | None = None, stroke: str | None = None, width: float = 0, dash: str = "") -> str:
    """Light colors as attributes (work in any renderer); classes switch them in dark mode."""
    attrs, classes = [], []
    if fill:
        attrs.append(f'fill="{LIGHT[fill]}"')
        classes.append(f"f-{fill}")
    else:
        attrs.append('fill="none"')
    if stroke:
        attrs.append(f'stroke="{LIGHT[stroke]}" stroke-width="{width}"')
        classes.append(f"k-{stroke}")
    if dash:
        attrs.append(f'stroke-dasharray="{dash}"')
    return " ".join(attrs) + f' class="{" ".join(classes)}"'


def _svg(w: int, h: int, body: list[str], label: str) -> str:
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" class="viz" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{escape(label)}">',
        STYLE, f'<rect width="{w}" height="{h}" rx="8" {paint("surface")}/>', *body, "</svg>",
    ])


def _text(x, y, s, cls="", anchor="start") -> str:
    c = f' class="{cls}"' if cls else ""
    return f'<text x="{x:.1f}" y="{y:.1f}"{c} text-anchor="{anchor}">{escape(str(s))}</text>'


def _line(x1, y1, x2, y2, stroke="grid", width=1.0, dash="", extra="") -> str:
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {paint(None, stroke, width, dash)} {extra}/>'


def _wrap(s: str, width: int) -> list[str]:
    lines, cur = [], ""
    for word in s.split():
        if len(cur) + len(word) + 1 > width and cur:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    return lines + ([cur] if cur else [])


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


def _arrow(p, q, stroke: str, dash: str = "", marker: str = "edge", both: bool = False, label: str = "", tip: str = "") -> str:
    (x1, y1), (x2, y2) = p, q
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    r = 17
    a, b = (x1 + ux * (r + (2 if both else 0)), y1 + uy * (r + (2 if both else 0))), (x2 - ux * (r + 2), y2 - uy * (r + 2))
    start = f' marker-start="url(#{marker}-start)"' if both else ""
    out = [_line(*a, *b, stroke=stroke, width=2, dash=dash, extra=f'marker-end="url(#{marker})"{start}').replace(
        "/>", f"><title>{escape(tip)}</title></line>")]
    if label:
        out.append(_text((x1 + x2) / 2 - uy * 11, (y1 + y2) / 2 + ux * 11 + 4, label, "t2", "middle"))
    return "".join(out)


def motifs_svg(motifs: tuple[Motif, ...], cols: int = 3, title: str = "Tier-0 systems: textbook causal motifs") -> str:
    pw, ph, top = 270, 250, 64
    rows = math.ceil(len(motifs) / cols)
    w, h = pw * cols + 20, top + ph * rows
    defs = ["<defs>"]
    for name, color in (("edge", "text"), ("trap", "s2")):
        for suffix, path, ref in (("", "M0,0 L8,4 L0,8 z", 8), ("-start", "M8,0 L0,4 L8,8 z", 0)):
            defs.append(f'<marker id="{name}{suffix}" viewBox="0 0 8 8" refX="{ref}" refY="4" markerWidth="8" '
                        f'markerHeight="8" orient="auto"><path d="{path}" {paint(color)}/></marker>')
    defs.append("</defs>")
    body = defs + [
        _text(20, 28, title, "title"),
        _line(20, 46, 44, 46, "text", 2, extra='marker-end="url(#edge)"'), _text(50, 50, "causal edge (label = lag)", "t2"),
        _line(210, 46, 234, 46, "s2", 2, "2 3", 'marker-end="url(#trap)"'), _text(240, 50, "trap: tempting non-edge", "t2"),
        f'<circle cx="402" cy="46" r="7" {paint(None, "text2", 1.5, "3 2")}/>', _text(414, 50, "hidden node (never observed)", "t2"),
    ]
    for k, m in enumerate(motifs):
        ox, oy = 10 + (k % cols) * pw, top + (k // cols) * ph
        pos = {v: (ox + px, oy + py) for v, (px, py) in _layout(m.nodes, pw / 2, 105).items()}
        body.append(_text(ox + 14, oy + 22, m.name, "title"))
        traps = set(m.traps)
        for a, b in sorted(traps):
            both = (b, a) in traps
            if both and a > b:
                continue
            body.append(_arrow(pos[a], pos[b], "s2", "2 3", "trap", both, tip=f"trap: {a}{'↔' if both else '→'}{b} is not an edge"))
        for e in m.edges:
            body.append(_arrow(pos[e.src], pos[e.dst], "text", "5 3" if e.src in m.hidden else "",
                               label=f"lag {e.lag}", tip=f"{e.src} → {e.dst} at lag {e.lag}"))
        for v, (x, y) in pos.items():
            hidden = v in m.hidden
            style = paint("surface", "text2", 1.5, "3 2") if hidden else paint("surface", "text", 1.5)
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" {style}><title>{v}{" (hidden)" if hidden else ""}</title></circle>')
            body.append(_text(x, y + 4, v, "t2" if hidden else "", "middle"))
        for i, line in enumerate(_wrap(m.note, 42)[:2]):
            body.append(_text(ox + 14, oy + 205 + 15 * i, line, "t2"))
    return _svg(w, h, body, title)


# ---------------------------------------------------------------- charts

def progress_svg(trace: list[dict], title: str, subtitle: str, heldout_best: float | None = None) -> str:
    """Per episode: each attempt's search score as a dot (blue if accepted by the gate, gray if not,
    x if invalid); the line is the best accepted program's validation score (or, for runs without
    a gate, the best search score)."""
    w, h, L, R, T, B = 720, 360, 56, 170, 62, 64
    gated = any("status" in t for t in trace)
    line_score = (lambda t: t.get("val")) if gated else (lambda t: t["score"])
    eligible = (lambda t: t.get("status") in ("seed", "accepted")) if gated else (lambda t: t["valid"])
    n = max(len(trace) - 1, 1)
    values = [t["score"] for t in trace if t["valid"]] + [line_score(t) for t in trace if eligible(t) and line_score(t) is not None]
    lo, hi = max(0.0, math.floor((min(values) - 0.05) * 20) / 20), 1.0
    X = lambda i: L + i / n * (w - L - R)  # noqa: E731
    Y = lambda v: (h - B - 22) - (v - lo) / (hi - lo) * (h - B - 22 - T)  # noqa: E731
    band = h - B - 4
    body = [_text(L, 26, title, "title"), _text(L, 44, subtitle, "t2")]
    step = 0.05 if hi - lo <= 0.3 else 0.1
    for k in range(int(round((hi - lo) / step)) + 1):
        v = lo + step * k
        body += [_line(L, Y(v), w - R, Y(v)), _text(L - 8, Y(v) + 4, f"{v:.2f}", "t2", "end")]
    body.append(_text(L - 8, band + 4, "invalid", "t2", "end"))
    for i in range(0, n + 1, max(1, n // 10)):
        body.append(_text(X(i), h - B + 18, i, "t2", "middle"))
    body.append(_text((L + w - R) / 2, h - 18, "episode (submission)", "t2", "middle"))
    seed = line_score(trace[0])
    body += [_line(L, Y(seed), w - R, Y(seed), "text2", 1.5, "4 4"), _text(w - R + 8, Y(seed) + 4, f"seed {seed:.3f}", "t2")]
    best, pts = -1.0, []
    for t in trace:
        v = line_score(t)
        if eligible(t) and v is not None and v > best:
            if pts:
                pts.append((X(t["id"]), pts[-1][1]))
            best = v
            pts.append((X(t["id"]), Y(best)))
    pts.append((X(n), pts[-1][1]))
    body.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" {paint(None, "s1", 2)}/>')
    body.append(_text(w - R + 8, pts[-1][1] - 6, f"best {'accepted, validation' if gated else ''} {best:.3f}".replace("  ", " ")))
    if heldout_best is not None:
        body.append(_text(w - R + 8, pts[-1][1] + 10, f"held-out {heldout_best:.3f}", "t2"))
    for t in trace:
        x = X(t["id"])
        tip = escape(f"#{t['id']} from #{t['parent']}: search " + (f"{t['score']:.3f}" if t["valid"] else "invalid")
                     + (f" · {t.get('status')}" if gated else "") + (f" · validation {t['val']:.3f}" if t.get("val") is not None else ""))
        if t["valid"]:
            color = "s1" if (not gated or eligible(t)) else "text2"
            body.append(f'<circle cx="{x:.1f}" cy="{Y(t["score"]):.1f}" r="4.5" {paint(color, "surface", 2)}><title>{tip}</title></circle>')
        else:
            body.append(f'<g {paint(None, "text2", 2)}><title>{tip}</title>'
                        f'<line x1="{x-4:.1f}" y1="{band-4:.1f}" x2="{x+4:.1f}" y2="{band+4:.1f}"/>'
                        f'<line x1="{x-4:.1f}" y1="{band+4:.1f}" x2="{x+4:.1f}" y2="{band-4:.1f}"/></g>')
    if gated:
        body += [f'<circle cx="{w - R + 14}" cy="{h - 40}" r="4.5" {paint("s1")}/>', _text(w - R + 24, h - 36, "accepted (search score)", "t2"),
                 f'<circle cx="{w - R + 14}" cy="{h - 24}" r="4.5" {paint("text2")}/>', _text(w - R + 24, h - 20, "rejected (search score)", "t2")]
    return _svg(w, h, body, title)


def _bar(x0: float, x1: float, y: float, hgt: float, color: str, tip: str) -> str:
    r = min(4.0, hgt / 2, max(x1 - x0, 0) / 2)
    d = (f"M{x0:.1f},{y:.1f} H{x1 - r:.1f} Q{x1:.1f},{y:.1f} {x1:.1f},{y + r:.1f} V{y + hgt - r:.1f} "
         f"Q{x1:.1f},{y + hgt:.1f} {x1 - r:.1f},{y + hgt:.1f} H{x0:.1f} Z")
    return f'<path d="{d}" {paint(color)}><title>{escape(tip)}</title></path>'


def compare_svg(series: dict[str, dict[str, float]], categories: list[str], title: str, subtitle: str) -> str:
    """Horizontal grouped bars: AUROC per category (motif) for up to 4 series, chance line at 0.5."""
    names = list(series)[:4]
    bh, gap, group_gap = 10, 2, 14
    gh = len(names) * (bh + gap) - gap
    w, L, R, T = 720, 110, 40, 86
    h = T + len(categories) * (gh + group_gap) + 40
    X = lambda v: L + v * (w - L - R)  # noqa: E731
    body = [_text(20, 26, title, "title"), _text(20, 44, subtitle, "t2")]
    lx = 20
    for k, name in enumerate(names):
        body += [f'<rect x="{lx}" y="56" width="12" height="12" rx="3" {paint(SERIES[k])}/>', _text(lx + 18, 66, name)]
        lx += 34 + 7.2 * len(name)
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        body.append(_line(X(v), T - 6, X(v), h - 34, "text2", 1.5, "4 4") if v == 0.5 else _line(X(v), T - 6, X(v), h - 34))
        body.append(_text(X(v), h - 18, "chance 0.5" if v == 0.5 else f"{v:.2f}", "t2", "middle"))
    for c, cat in enumerate(categories):
        y0 = T + c * (gh + group_gap)
        body.append(_text(L - 10, y0 + gh / 2 + 4, cat, "", "end"))
        for k, name in enumerate(names):
            v = series[name].get(cat, float("nan"))
            if not math.isnan(v):
                body.append(_bar(X(0), X(v), y0 + k * (bh + gap), bh, SERIES[k], f"{name} · {cat}: {v:.3f}"))
    return _svg(w, h, body, title)


# ---------------------------------------------------------------- the loop

def _box(x, y, w, h, title, lines, stroke="text2", dash="") -> list[str]:
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" {paint("surface", stroke, 1.5, dash)}/>',
           _text(x + 12, y + 22, title, "title")]
    out += [_text(x + 12, y + 42 + 15 * i, s, "t2") for i, s in enumerate(lines)]
    return out


def _path(points, label="", lx=0, ly=0, anchor="middle") -> list[str]:
    d = " ".join(f"{x},{y}" for x, y in points)
    out = [f'<polyline points="{d}" {paint(None, "text", 1.5)} marker-end="url(#edge)"/>']
    return out + ([_text(lx, ly, label, "", anchor)] if label else [])


def loop_svg(greedy: float = 0.7, top_k: int = 4) -> str:
    w, h = 940, 540
    body = [f'<defs><marker id="edge" viewBox="0 0 8 8" refX="8" refY="4" markerWidth="8" markerHeight="8" orient="auto">'
            f'<path d="M0,0 L8,4 L0,8 z" {paint("text")}/></marker>'
            f'<marker id="fb" viewBox="0 0 8 8" refX="8" refY="4" markerWidth="8" markerHeight="8" orient="auto">'
            f'<path d="M0,0 L8,4 L0,8 z" {paint("s1")}/></marker></defs>',
            _text(24, 30, "One episode of the discovery loop (program-edit 0.2, agent-bash 0.3)", "title"),
            _text(24, 48, "The proposer only writes programs. The evaluator and the gate, which use no LLM, decide what counts.", "t2")]
    body += _box(24, 205, 200, 118, "Archive", ["every attempt, with its verdict;", "only accepted programs", "(and the seed) are parents;",
                                                 "best = highest validation score"])
    body += _box(300, 70, 320, 150, "Proposer (LLM)", ["program-edit: one call, no tools; sees the", "parent's code, its scores, recent verdicts",
                                                        "agent: bash in the sandbox, notes.md, a meter;", "submit(program, parent, hypothesis,",
                                                        "prediction); reflects into notes at the end"], "s1")
    body += _box(700, 82, 210, 74, "Candidate program", ["discover(X, max_lag) → S", "S[i, j]: does i cause j?"])
    body.append(f'<rect x="652" y="196" width="276" height="270" rx="10" {paint(None, "text2", 1.5, "6 4")}/>')
    body.append(_text(664, 214, "sandbox: no network · files · keys", "t2"))
    body += _box(668, 224, 244, 96, "Screen: search systems", ["hard checks: static, finite, deterministic,", "order-invariant, control at chance",
                                                                "pass if search AUROC beats the parent"])
    body += _box(668, 352, 244, 96, "Gate: validation systems", ["paired gain over the parent;", f"accept if the one-sided lower bound",
                                                                  "is above 0 → can be a parent"])
    body += _box(300, 380, 300, 80, "Tasks (data/)", ["search · validation · held-out (end only);", "series X go in, true graphs stay outside"])
    body += _path([(224, 236), (298, 160)], "1  select parent", 150, 190, "start")
    body += _path([(620, 118), (698, 118)], "2  propose", 659, 110)
    body += _path([(870, 156), (870, 222)], "3  screen", 862, 192, "end")
    body += _path([(790, 320), (790, 350)], "4  gate", 800, 340, "start")
    body += _path([(700, 448), (700, 492), (124, 492), (124, 325)], "5  record the verdict", 410, 486)
    body += _path([(600, 420), (650, 420)], "X only", 625, 412)
    body.append(f'<polyline points="668,272 640,272 640,232 600,232 600,222" {paint(None, "s1", 1.5, "5 4")} marker-end="url(#fb)"/>')
    body.append(_text(560, 260, "feedback: scores, verdict,", "t2", "end"))
    body.append(_text(560, 274, "predictions true or not", "t2", "end"))
    body.append(_text(24, 524, "After the last episode the seed and the best accepted program are scored once on held-out systems and assessed on "
                               "accuracy, theory, verifiability and explainability.", "t2"))
    return _svg(w, h, body, "Diagram of one discovery-loop episode")


# ---------------------------------------------------------------- discovered graphs over the run

def graphs_svg(snaps: list[dict], motifs: list[str], title: str, subtitle: str) -> str:
    """Rows: system types. Columns: programs on the improvement path (seed, then each new best).
    Edge width = share of held-out systems where the program ranks that edge in its top k."""
    pw, ph, left, top, r = 160, 118, 96, 128, 11
    w, h = left + pw * len(snaps) + 16, top + ph * len(motifs) + 12
    defs = ['<defs>'] + [f'<marker id="g-{c}" viewBox="0 0 8 8" refX="8" refY="4" markerWidth="7" markerHeight="7" '
                         f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L8,4 L0,8 z" {paint(c)}/></marker>'
                         for c in ("text", "s2", "text2")] + ["</defs>"]
    body = defs + [_text(20, 26, title, "title"), _text(20, 44, subtitle, "t2"),
                   _line(20, 64, 46, 64, "text", 3, extra='marker-end="url(#g-text)"'), _text(52, 68, "true edge found", "t2"),
                   _line(160, 64, 186, 64, "s2", 3, extra='marker-end="url(#g-s2)"'), _text(192, 68, "false edge ranked in the top k", "t2"),
                   _line(370, 64, 396, 64, "text2", 1, "3 3", 'marker-end="url(#g-text2)"'), _text(402, 68, "true edge missed (<20%)", "t2")]
    for c, snap in enumerate(snaps):
        x0 = left + c * pw
        head = "seed" if c == 0 else f"step {c}: program #{snap['id']}"
        body += [_text(x0 + pw / 2, 96, head, "", "middle"),
                 _text(x0 + pw / 2, 112, f"search {snap['search']:.3f} · held-out {snap['heldout']:.3f}", "t2", "middle")]
    for row, m in enumerate(motifs):
        y0 = top + row * ph
        body.append(_text(left - 12, y0 + ph / 2 + 4, m, "", "end"))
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
                shift = 3.5 if (j, i) in drawn else 0.0  # keep both directions visible
                ox, oy = -uy * shift, ux * shift
                a = (x1 + ux * r + ox, y1 + uy * r + oy)
                b = (x2 - ux * (r + 1) + ox, y2 - uy * (r + 1) + oy)
                f = freq[i][j]
                if truth[i][j] and f >= 0.2:
                    color, width, dash, kind = "text", 1 + 2.5 * f, "", "true edge"
                elif truth[i][j]:
                    color, width, dash, kind = "text2", 1, "3 3", "true edge, missed"
                else:
                    color, width, dash, kind = "s2", 1 + 2.5 * f, "", "false edge"
                tip = f"{m} · {names[i]}→{names[j]} ({kind}): in the top k for {f:.0%} of held-out systems"
                body.append(_line(*a, *b, color, width, dash, f'marker-end="url(#g-{color})"').replace(
                    "/>", f"><title>{escape(tip)}</title></line>"))
            for v, (x, y) in pos.items():
                body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" {paint("surface", "text", 1.2)}/>')
                body.append(_text(x, y + 4, v, "t2", "middle"))
    return _svg(w, h, body, title)


# ---------------------------------------------------------------- the hypothesis tree of a run

def tree_svg(rows: list[dict], title: str, subtitle: str) -> str:
    """Each program is a node under its parent. Fill: better than parent (blue), worse (gray), invalid (orange x).
    A ring marks each new best. The tooltip carries the LLM's stated change: the hypothesis that edit tested."""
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
    dx, dy, L, T = 265, 36, 40, 96
    w, h = L + dx * depth + 280, T + dy * max(slot[0], 1) + 20
    X = lambda i: L + pos[i][0] * dx  # noqa: E731
    Y = lambda i: T + pos[i][1] * dy  # noqa: E731
    body = [_text(20, 26, title, "title"), _text(20, 44, subtitle, "t2"),
            f'<circle cx="26" cy="64" r="6" {paint("s1")}/>', _text(38, 68, "better than its parent", "t2"),
            f'<circle cx="196" cy="64" r="6" {paint("text2")}/>', _text(208, 68, "worse", "t2"),
            _text(270, 68, "×", "", "middle"), _text(282, 68, "invalid", "t2"),
            f'<circle cx="356" cy="64" r="8" {paint(None, "text", 2)}/>', _text(372, 68, "ring: accepted by the gate (older runs: new best)", "t2")]
    for r in rows:
        if r["parent"] is not None:
            p = r["parent"]
            mx = (X(p) + X(r["id"])) / 2
            body.append(f'<path d="M{X(p):.1f},{Y(p):.1f} C{mx:.1f},{Y(p):.1f} {mx:.1f},{Y(r["id"]):.1f} {X(r["id"]):.1f},{Y(r["id"]):.1f}" '
                        f'{paint(None, "grid", 1.5)}/>')
    best = -1.0
    for r in sorted(rows, key=lambda r: r["id"]):
        i, x, y = r["id"], X(r["id"]), Y(r["id"])
        p = by_id.get(r["parent"])
        delta = r["score"] - p["score"] if p and r["valid"] else None
        tip = escape(f"#{i} from #{r['parent']}: " + (f"{r['score']:.3f} ({delta:+.3f})" if delta is not None else
                     ("seed" if p is None else "invalid")) + f" — {r.get('rationale', '')[:300]}")
        if not r["valid"]:
            body.append(f'<g {paint(None, "s2", 2)}><title>{tip}</title><line x1="{x-5:.1f}" y1="{y-5:.1f}" x2="{x+5:.1f}" y2="{y+5:.1f}"/>'
                        f'<line x1="{x-5:.1f}" y1="{y+5:.1f}" x2="{x+5:.1f}" y2="{y-5:.1f}"/></g>')
        else:
            color = "text" if p is None else ("s1" if delta > 0 else "text2")
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" {paint(color)}><title>{tip}</title></circle>')
            gated = "status" in r
            if (gated and r["status"] == "accepted") or (not gated and r["score"] > best):
                best = max(best, r["score"])
                body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" {paint(None, "text", 2)}/>')
        label = f"#{i} " + (f"{r['score']:.3f}" if r["valid"] else "invalid") + (f" ({delta:+.3f})" if delta is not None else "")
        idea = r.get("rationale", "").split(".")[0]
        for prefix in ("I’d ", "I'd ", "I "):
            idea = idea[len(prefix):] if idea.startswith(prefix) else idea
        body.append(_text(x + 14, y - 1, label))
        if idea and p is not None:
            body.append(_text(x + 14, y + 12, idea[:38] + ("…" if len(idea) > 38 else ""), "t2"))
    return _svg(w, h, body, title)
