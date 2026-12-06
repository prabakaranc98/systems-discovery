"""The study dashboard: how well discovery works, from the run records only (no LLM, no new runs).

  outcomes       held-out R², graph AUROC, equation-term precision; per system and protocol; against VAR(1) and Granger
  implications   validation R² (what the agent sees) against interventional correctness (what it should get right)
  reasoning      reproducibility, pre-registration, alternatives named, supported claims that are true
  evolution      graph AUROC and validation R² across each run's submissions, in order

Figures are SVG in the house style (plotstyle). `results/DASHBOARD.md` embeds them with what each shows.
These are diagnostics, not targets: a number here becomes a goal only through an experiment card.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import MaxNLocator  # noqa: E402

from . import plotstyle as ps  # noqa: E402


# Layout helpers shared by the dashboard, evaluate_conditions and generations (docs/FIGURES.md): a title block measured and
# placed in inches from the top, so it never collides with the panels whatever the figure height, and direct labels that
# never overlap.
def _fit(fig, y_in: float, text: str, size: float, color: str, weight: str = "normal") -> float:
    """`text` at the left, `y_in` inches from the top, wrapped by measurement to the figure width; returns its height in inches."""
    w, h = fig.get_size_inches()
    r = fig.canvas.get_renderer()
    t = fig.text(0.01, 1 - y_in / h, "", ha="left", va="top", fontsize=size, color=color, fontweight=weight, linespacing=1.1)
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            t.set_text(f"{cur} {word}".strip())
            if cur and t.get_window_extent(r).width > 0.98 * w * fig.dpi:
                lines.append(cur)
                cur = word
            else:
                cur = f"{cur} {word}".strip()
        lines.append(cur)
    t.set_text("\n".join(lines))
    return t.get_window_extent(r).height / fig.dpi


def _head(fig, title: str, sub: str | None) -> float:
    y = 0.03 + _fit(fig, 0.03, title, 14, ps.TITLE, "semibold")
    return y + 0.06 + _fit(fig, y + 0.06, sub, 12, ps.PENCIL) if sub else y


def head_height(title: str, sub: str | None = None, width: float = ps.WIDTH) -> float:
    """Inches the title block takes at this width (title 14 pt, subtitle 12 pt), measured on a scratch figure."""
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.figure import Figure
    f = Figure(figsize=(width, 10))
    FigureCanvasAgg(f)
    return _head(f, title, sub)


def head(fig, title: str, sub: str | None = None, below: float = 0.0) -> float:
    """The title (the finding) and an optional subtitle, left-aligned at the top. Returns the top of the plotting area as a
    figure fraction, leaving `below` inches under the subtitle (for a key)."""
    return 1 - (_head(fig, title, sub) + below + 0.08) / fig.get_figheight()


def key(fig, handles, top: float, ncol: int = 2) -> None:
    """A compact key under the title block (used only where direct labels cannot reach every mark)."""
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.0, top), ncol=ncol, fontsize=12, handletextpad=0.3,
               columnspacing=1.4, borderaxespad=0.0, frameon=False)


def end_labels(ax, items, size: float = 12) -> None:
    """Direct labels right of each line's last point, pushed apart vertically so they never overlap.
    `items`: (x, y, text, colour). Call once the layout and the limits are final."""
    pts = sorted((ax.transData.transform((x, y))[1] * 72 / ax.figure.dpi, x, y, t, c) for x, y, t, c in items if y is not None)
    sep, placed = size * 1.2, []
    for yp, x, y, t, c in pts:
        placed.append([max(yp, placed[-1][0] + sep) if placed else yp, yp, x, y, t, c])
    top = ax.bbox.y1 * 72 / ax.figure.dpi - size * 0.6
    for i in range(len(placed) - 1, -1, -1):  # then pull down any that left the axes at the top
        lim = top if i == len(placed) - 1 else placed[i + 1][0] - sep
        placed[i][0] = min(placed[i][0], lim)
    for yp, y0, x, y, t, c in placed:
        ax.annotate(t, (x, y), xytext=(7, yp - y0), textcoords="offset points", va="center", ha="left", fontsize=size,
                    color=ps.PENCIL if c == ps.REST else c, annotation_clip=False)


def label_room(ax, labels, x_first: float, x_last: float, size: float = 12) -> None:
    """Extend the x-axis to the right so direct labels after `x_last` fit inside the axes; the axis line stops at the data."""
    x0, _ = ax.get_xlim()
    fig, r = ax.figure, ax.figure.canvas.get_renderer()
    probe = fig.text(0, 0, "", fontsize=size)
    widths = []
    for t in labels:
        probe.set_text(t)
        widths.append(probe.get_window_extent(r).width / fig.dpi)
    probe.remove()
    need = max(widths) + 0.15  # inches: the label and its offset from the last point
    w = ax.bbox.width / fig.dpi
    ax.set_xlim(x0, x_last + need * (x_last - x0) / max(w - need, 0.5))
    ax.spines["bottom"].set_bounds(x_first, x_last)


def row_label(ax, text: str) -> None:
    """The row's name (a system) as the left panel's y label."""
    ax.set_ylabel(text, fontsize=13, color=ps.TITLE, fontweight="semibold")


def panel_title(ax, text: str) -> None:
    ax.set_title(text, loc="left", fontsize=12, color=ps.LABEL, fontweight="normal", pad=5)

SYSTEMS = ["particles", "grid", "ev", "biology", "climate"]
PROTOCOLS = ["free", "structured-0.2", "structured", "structured-0.4"]
LABEL = {"free": "free (0.1)", "structured-0.2": "lab notebook (0.2)", "structured": "reasoning checks (0.3)",
         "structured-0.4": "self-referential (0.4)"}
STYLE = {"free": dict(marker="o", mfc="white", mec=ps.REST, color=ps.REST),
         "structured-0.2": dict(marker="o", mfc="white", mec=ps.PENCIL, color=ps.PENCIL),
         "structured": dict(marker="o", mfc=ps.INK, mec=ps.INK, color=ps.INK),
         "structured-0.4": dict(marker="s", mfc=ps.ACCENT, mec=ps.ACCENT, color=ps.ACCENT)}


def load(root: Path) -> tuple[list[dict], dict, dict]:
    runs = []
    for d in sorted((root / "runs").glob("*-study-*")):
        f = d / "summary.json"
        if not f.exists():
            continue
        s = json.loads(f.read_text())
        a = root / "results" / "studies" / f"{s['run_id']}.audit.json"
        s["audit"] = json.loads(a.read_text()) if a.exists() else {}
        s["protocol"] = s.get("protocol", "free")
        if s["protocol"] == "structured" and str(s.get("harness_version", "")).startswith("0.2"):
            s["protocol"] = "structured-0.2"  # E006 ran 0.2 when it was still called "structured"
        runs.append(s)
    imp_f = root / "results" / "studies" / "implications.json"
    imp = {r["run_id"]: r for r in json.loads(imp_f.read_text())} if imp_f.exists() else {}
    base = {}
    for c in sorted((root / "results" / "campaigns").glob("*.json")):
        base.update(json.loads(c.read_text()).get("baselines", {}))
    return runs, imp, base


def _span(ax, width: float = 0.1) -> None:
    """At least `width` of y-range, so differences in the fourth decimal do not look like effects."""
    lo, hi = ax.get_ylim()
    if hi - lo < width:
        mid = (lo + hi) / 2
        ax.set_ylim(mid - width / 2, mid + width / 2)


def _auroc_axis(ax) -> None:
    ax.set_ylim(0.3, 1.03)
    ax.axhline(0.5, color=ps.RULE, lw=0.8, zorder=0)
    ax.annotate("chance", (0, 0.5), xycoords=("axes fraction", "data"), xytext=(2, -2), textcoords="offset points",
                va="top", fontsize=11, color=ps.REST)


def _chosen(s):
    return next((x for x in s["submissions"] if x["id"] == s.get("chosen")), None)


def _jitter(k: float, n: int, step: float, width: float = 0.7) -> list[float]:
    """x positions for n dots side by side in column k, kept inside the column however many runs there are."""
    step = min(step, width / (n - 1)) if n > 1 else step
    return [k + (j - (n - 1) / 2) * step for j in range(n)]


def _strip(ax, runs, value, ref=None):
    """Dots per protocol (x), one per run, for the three harness versions on the axis; an optional reference line (dashed)."""
    for k, p in enumerate(PROTOCOLS[:3]):
        ys = [v for s in runs if s["protocol"] == p and (v := value(s)) is not None]
        ax.plot(_jitter(k, len(ys), 0.08), ys, ls="none", ms=5, **STYLE[p])
    if ref is not None:
        ax.axhline(ref, color=ps.PENCIL, lw=0.7, ls=(0, (3, 2)))
    ax.set_xlim(-0.5, 2.5)
    ax.set_xticks(range(3), ["0.1", "0.2", "0.3"])


def outcomes(runs, base, out: Path) -> Path:
    rows = [("held-out R²", lambda s: (_chosen(s) or {}).get("truth", {}).get("heldout_r2"), "var1_heldout_r2", "VAR(1)"),
            ("graph AUROC", lambda s: (_chosen(s) or {}).get("truth", {}).get("graph_auroc"), "granger_auroc", "Granger"),
            ("term precision", lambda s: ((_chosen(s) or {}).get("truth", {}).get("terms") or {}).get("precision"), None, None)]
    title = "What the chosen submission recovers, per run"
    sub = ("Dashed: the baseline on the same held-out data, VAR(1) for held-out R² and Granger for graph AUROC. "
           "The axis stops at 0.3: 0.4 and 0.5 runs are not drawn.")
    hh = head_height(title, sub) + 0.3
    fig, axes = plt.subplots(len(SYSTEMS), 3, figsize=(ps.WIDTH, 1.6 * len(SYSTEMS) + 0.6 + hh), sharex=True)
    for r, sysname in enumerate(SYSTEMS):
        for c, (name, fn, bkey, _) in enumerate(rows):
            ax = axes[r, c]
            rs = [s for s in runs if s["system"] == sysname]
            ref = base.get(sysname, {}).get(bkey) if bkey else None
            if name == "term precision" and sysname not in ("particles", "grid"):
                ax.axis("off")
                ax.text(0.5, 0.5, "no true\nequations", ha="center", va="center", color=ps.REST, fontsize=11, transform=ax.transAxes)
                continue
            _strip(ax, rs, fn, ref if ref is None or ref > -1 else None)
            if name == "graph AUROC":
                _auroc_axis(ax)
            elif name == "term precision":
                ax.set_ylim(0, 1.03)
            else:
                _span(ax, 0.1)
            ax.yaxis.set_major_locator(MaxNLocator(3, steps=[1, 2, 2.5, 5, 10]))
            panel_title(ax, name)
        row_label(axes[r, 0], sysname)
    for c in range(3):  # tick labels under the lowest panel drawn in each column
        low = max(r for r in range(len(SYSTEMS)) if axes[r, c].axison)
        axes[low, c].tick_params(labelbottom=True)
        axes[low, c].set_xlabel("harness version")
    top = head(fig, title, sub, below=0.3)
    key(fig, [plt.Line2D([], [], ls="none", ms=6, **STYLE[p], label=LABEL[p]) for p in PROTOCOLS[:3]], top + 0.28 / fig.get_figheight(), 3)
    fig.tight_layout(rect=(0, 0, 1, top), h_pad=0.6)
    p = out / "dash_outcomes.svg"
    fig.savefig(p)
    plt.close(fig)
    return p


def implications(imp, out: Path) -> Path | None:
    if not imp:
        return None
    spec = [("particles", "h10_push3sd", "interventional R²\n(3 SD push, 10 steps)"),
            ("grid", "h10_push3sd", "interventional R²\n(3 SD push, 10 steps)"),
            ("biology", "ko_corr", "knockout correlation\n(DREAM4)")]
    title, sub = "Prediction against intervention", "Each line is one run's submissions."
    fig, axes = plt.subplots(2, 2, figsize=(ps.WIDTH, 2 * 3.1 + head_height(title, sub)))
    for ax, (sysname, key_, ylab) in zip(axes.flat, spec):
        rs = [r for r in imp.values() if r["system"] == sysname and r["protocol"] in STYLE]  # protocols the dashboard styles
        for r in rs:
            xs = [x["val_r2"] for x in r["submissions"] if x.get(key_) is not None]
            ys = [x[key_] for x in r["submissions"] if x.get(key_) is not None]
            ax.plot(xs, ys, ls="-", lw=0.6, alpha=0.6, **{k: v for k, v in STYLE[r["protocol"]].items() if k != "marker"}, marker="o", ms=3.5)
            ch = next((x for x in r["submissions"] if x["id"] == r["chosen"]), None)
            if ch and ch.get(key_) is not None:
                ax.plot([ch["val_r2"]], [ch[key_]], "o", ms=7, mfc="none", mec=ps.ACCENT, mew=1.2)
        v = [r["var1"].get(key_) for r in rs if r["var1"].get(key_) is not None]
        if v:
            ax.axhline(v[0], color=ps.PENCIL, lw=0.7, ls=(0, (3, 2)))
        ax.set_ylim((-1.1, 1.05) if sysname != "biology" else (-0.1, 1.0))
        ax.set_title(sysname)
        ax.set_xlabel("validation R²\n(the agent's only feedback)")
        ax.set_ylabel(ylab)
    handles = [plt.Line2D([], [], ls="none", ms=6, **STYLE[p], label=LABEL[p]) for p in PROTOCOLS]
    handles.append(plt.Line2D([], [], ls="none", marker="o", ms=8, mfc="none", mec=ps.ACCENT, mew=1.2, label="chosen by\nvalidation R²"))
    handles.append(plt.Line2D([], [], color=ps.PENCIL, lw=0.9, ls=(0, (3, 2)), label="VAR(1)"))
    axes[1, 1].axis("off")
    axes[1, 1].legend(handles=handles, loc="center left", fontsize=12, handletextpad=0.4, labelspacing=0.7)
    top = head(fig, title, sub)
    fig.tight_layout(rect=(0, 0, 1, top), h_pad=1.2, w_pad=1.5)
    p = out / "dash_implications.svg"
    fig.savefig(p)
    plt.close(fig)
    return p


def _reasoning_measures(s):
    rs, rp = (s["audit"].get("reasoning") or {}), s["audit"].get("reproducibility") or {}
    sup = rs.get("supported_tests") or 0
    hyp = rs.get("hypotheses") or 0
    claims = rs.get("supported_claims") or 0
    return {"scripts reproduce": (rp.get("reproduced", 0) / rp["tests"]) if rp.get("tests") else None,
            "criteria pre-registered": (rs.get("preregistered", 0) / hyp) if hyp else None,
            "supported, alternatives named": (rs.get("supported_with_alternatives", 0) / sup) if sup else None,
            "supported edge claims true": (rs.get("supported_claims_correct", 0) / claims) if claims else None}


def reasoning(runs, out: Path) -> Path:
    names = ["scripts reproduce", "criteria pre-registered", "supported, alternatives named", "supported edge claims true"]
    titles = {"criteria pre-registered": "criteria pre-registered\n(enforced in 0.3)",
              "supported, alternatives named": "supported, alternatives named\n(enforced in 0.3)",
              "scripts reproduce": "scripts reproduce\n(audit re-run)", "supported edge claims true": "supported edge claims true\n(against the truth)"}
    structured = [s for s in runs if s["protocol"] != "free" and s["audit"]]
    title = "How the agent reasons: lab-notebook audits"
    sub = "One dot per run; bar: mean. Harness version on the x-axis; it stops at 0.3: 0.4 and 0.5 runs are not drawn."
    fig, axes = plt.subplots(2, 2, figsize=(ps.WIDTH, 2 * 2.9 + head_height(title, sub)), sharey=True)
    for ax, name in zip(axes.flat, names):
        for k, p in enumerate(PROTOCOLS[1:3]):  # the harness versions on the axis
            ys = [v for s in structured if s["protocol"] == p and (v := _reasoning_measures(s)[name]) is not None]
            ax.plot(_jitter(k, len(ys), 0.06), ys, ls="none", ms=5, **STYLE[p])
            if ys:
                ax.plot([k - 0.25, k + 0.25], [sum(ys) / len(ys)] * 2, color=STYLE[p]["mec"], lw=1.6)
        ax.set_title(titles[name], fontsize=12)
        if name == "supported edge claims true":
            br = [b for s in structured if (b := (s["audit"].get("reasoning") or {}).get("edge_base_rate")) is not None
                  and (s["audit"].get("reasoning") or {}).get("supported_claims")]
            if br:
                ax.axhline(sum(br) / len(br), color=ps.PENCIL, lw=0.7, ls=(0, (3, 2)))
                ax.annotate("share of true edges\n(guessing)", (1.6, sum(br) / len(br)), xytext=(-2, 3), textcoords="offset points",
                            fontsize=11, color=ps.PENCIL, ha="right")
        ax.set_xlim(-0.6, 1.6)
        ax.set_xticks([0, 1], ["0.2", "0.3"])
        ax.tick_params(axis="x", labelsize=12)
        ax.set_ylim(-0.05, 1.05)
        ax.set_yticks([0, 0.5, 1])
    for ax in axes[:, 0]:
        ax.set_ylabel("share, per run")
    top = head(fig, title, sub)
    fig.tight_layout(rect=(0, 0, 1, top), h_pad=1.2)
    p = out / "dash_reasoning.svg"
    fig.savefig(p)
    plt.close(fig)
    return p


def evolution(runs, out: Path) -> Path:
    title, sub = "How each run's graph and score move across its submissions", "Rows: systems. One line per run."
    hh = head_height(title, sub) + 0.55
    fig, axes = plt.subplots(len(SYSTEMS), 2, figsize=(ps.WIDTH, 1.75 * len(SYSTEMS) + hh), sharex=True)
    for r, sysname in enumerate(SYSTEMS):
        for s in [s for s in runs if s["system"] == sysname and s["protocol"] in STYLE]:  # protocols the dashboard styles
            subs = [x for x in s["submissions"] if x.get("val_r2") is not None]
            if len(subs) < 1:
                continue
            st = {k: v for k, v in STYLE[s["protocol"]].items() if k != "marker"}
            idx = list(range(1, len(subs) + 1))
            g = [(x.get("truth") or {}).get("graph_auroc") for x in subs]
            axes[r, 0].plot(idx, g, marker="o", ms=3, lw=0.8, alpha=0.75, **st)
            axes[r, 1].plot(idx, [max(x["val_r2"], -0.5) for x in subs], marker="o", ms=3, lw=0.8, alpha=0.75, **st)
        _auroc_axis(axes[r, 0])
        _span(axes[r, 1], 0.1)
        axes[r, 1].yaxis.set_major_locator(MaxNLocator(4, steps=[1, 2, 2.5, 5, 10]))
        panel_title(axes[r, 0], "graph AUROC (unseen truth)")
        panel_title(axes[r, 1], "validation R² (seen; floor −0.5)")
        row_label(axes[r, 0], sysname)
    for ax in axes[-1]:
        ax.set_xlabel("submission, in order")
    top = head(fig, title, sub, below=0.55)
    key(fig, [plt.Line2D([], [], marker="o", ms=5, **{k: v for k, v in STYLE[p].items() if k != "marker"}, label=LABEL[p])
              for p in PROTOCOLS], top + 0.5 / fig.get_figheight())
    fig.tight_layout(rect=(0, 0, 1, top), h_pad=0.6)
    p = out / "dash_evolution.svg"
    fig.savefig(p)
    plt.close(fig)
    return p


CONDITIONS = [("E005", "E005\nfree"), ("E006", "E006\nnotebook"), ("c001", "C001\npilot"),
              ("c002", "C002\ninherited"), ("c003", "C003\nfresh"), ("c004", "C004\nSol"), ("c005", "C005\n0.4"),
              ("c006", "C006\nSol 0.4"), ("c007", "C007\ngen-1"), ("c008", "C008\ngen-2"), ("c009", "C009\ngen-3")]


def _condition(s) -> str | None:
    tag = s.get("tag") or ""
    for key, _ in CONDITIONS:
        if key.startswith("c") and key in tag:
            return key
    return s.get("experiment") if s.get("experiment") in ("E005", "E006") and not tag else None


def _causal(s, imp):
    """The system's causal check for the chosen submission: interventions, knockouts or the lead-6 forecast."""
    if s["system"] == "climate":
        return (_chosen(s) or {}).get("truth", {}).get("nino34_lead6_corr")
    m = imp.get(s["run_id"])
    if not m:
        return None
    ch = next((x for x in m["submissions"] if x["id"] == m["chosen"]), None)
    return None if ch is None else ch.get("ko_corr" if s["system"] == "biology" else "h10_push3sd")


def progress(runs, imp, out: Path) -> Path:
    """Every condition in time order, per system: does discovery improve as the method changes?"""
    rows = [("graph AUROC", lambda s: (_chosen(s) or {}).get("truth", {}).get("graph_auroc")),
            ("held-out R²", lambda s: (_chosen(s) or {}).get("truth", {}).get("heldout_r2")),
            ("causal check", lambda s: _causal(s, imp))]
    ylab = {"particles": "intervention R² (3 SD)", "grid": "intervention R² (3 SD)", "biology": "knockout corr.",
            "climate": "Niño 3.4 lead-6 corr.", "ev": "–"}
    title = "Progress across conditions, in the order they ran"
    sub = "One dot per run; floored at −1. Rows: systems. Right: the system's causal check."
    hh = head_height(title, sub) + 0.55
    fig, axes = plt.subplots(len(SYSTEMS), 3, figsize=(ps.WIDTH, 1.55 * len(SYSTEMS) + 1.2 + hh), sharex=True)
    for r, sysname in enumerate(SYSTEMS):
        for c, (name, fn) in enumerate(rows):
            ax = axes[r, c]
            panel_title(ax, (ylab[sysname] if sysname != "ev" else name) if name == "causal check" else name)
            if name == "causal check" and sysname == "ev":
                ax.axis("off")
                ax.text(0.5, 0.45, "no causal check yet\n(invariance across\nvehicles: planned)", ha="center", va="center",
                        color=ps.REST, fontsize=11, transform=ax.transAxes)
                continue
            for k, (key_, _) in enumerate(CONDITIONS):
                for p in PROTOCOLS:
                    ys = [v for s in runs if s["system"] == sysname and _condition(s) == key_ and s["protocol"] == p
                          and (v := fn(s)) is not None]
                    off = {"free": 0, "structured-0.2": -0.2, "structured": 0.0, "structured-0.4": 0.2}[p]
                    ax.plot([k + off] * len(ys), [max(y, -1.0) for y in ys], ls="none", ms=4.5, **STYLE[p])
            if name == "graph AUROC":
                _auroc_axis(ax)
            elif name == "causal check" and sysname != "climate":
                ax.set_ylim(-1.1, 1.05)
            else:
                _span(ax, 0.1)
            ax.yaxis.set_major_locator(MaxNLocator(3, steps=[1, 2, 2.5, 5, 10]))
        row_label(axes[r, 0], sysname)
    for ax in axes[-1]:
        ax.set_xticks(range(len(CONDITIONS)), [lab.replace("\n", " ") for _, lab in CONDITIONS], fontsize=11.5, rotation=90)
    ax.set_xlim(-0.5, len(CONDITIONS) - 0.5)
    top = head(fig, title, sub, below=0.55)
    key(fig, [plt.Line2D([], [], ls="none", ms=6, **STYLE[p], label=LABEL[p]) for p in PROTOCOLS], top + 0.5 / fig.get_figheight())
    fig.tight_layout(rect=(0, 0, 1, top), h_pad=0.5, w_pad=0.6)
    path = out / "dash_progress.svg"
    fig.savefig(path)
    plt.close(fig)
    return path


def timeline(root: Path, out: Path) -> Path | None:
    """The loop step by step for the latest run with a structured trace: what it did, what was refused, what it cost."""
    runs = sorted(d for d in (root / "runs").glob("*-study-*") if (d / "trace.jsonl").exists() and (d / "summary.json").exists())
    if not runs:
        return None
    d = runs[-1]
    ev = [json.loads(x) for x in (d / "trace.jsonl").read_text().splitlines()]
    lanes = ["bash", "observation", "hypothesis", "test", "decision", "submit"]
    steps = [e for e in ev if e["type"] == "step"]
    xs = {(e["episode"], e["step"]): i for i, e in enumerate(steps)}
    s = json.loads((d / "summary.json").read_text())
    title = f"One study, turn by turn: {s['system']}, protocol {s['protocol']}"
    sub = f"Run {s['run_id']}. One dot per tool call; below: cumulative cost."
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(ps.WIDTH, 4.6 + head_height(title, sub) + 0.35), sharex=True,
                                  gridspec_kw={"height_ratios": [3, 1.2]})
    for e in ev:
        if e["type"] != "call":
            continue
        lane = e["kind"] if e["tool"] == "record" and e.get("kind") in lanes else e["tool"]
        if lane not in lanes:
            continue
        x, y = xs[(e["episode"], e["step"])], lanes.index(lane)
        ax.plot([x], [y], "o", ms=5.5, mfc=(ps.INK if e["ok"] else "white"), mec=(ps.INK if e["ok"] else ps.ACCENT), mew=1.1)
    for i, e in enumerate(steps):
        if i and e["episode"] != steps[i - 1]["episode"]:
            ax.axvline(i - 0.5, color=ps.RULE, lw=0.8)
            ax2.axvline(i - 0.5, color=ps.RULE, lw=0.8)
    ax.set_yticks(range(len(lanes)), lanes)
    ax.tick_params(axis="y", labelsize=12)
    ax.invert_yaxis()
    ax2.plot(range(len(steps)), [e["spent"] for e in steps], color=ps.INK, lw=1.1)
    ax2.yaxis.set_major_locator(MaxNLocator(3))
    ax2.set_ylabel("spent, $")
    ax2.set_xlabel("model turn (episodes separated by rules)")
    top = head(fig, title, sub, below=0.35)
    key(fig, [plt.Line2D([], [], ls="none", marker="o", ms=6, mfc=ps.INK, mec=ps.INK, label="ok"),
              plt.Line2D([], [], ls="none", marker="o", ms=6, mfc="white", mec=ps.ACCENT, mew=1.1, label="refused or failed")],
        top + 0.3 / fig.get_figheight())
    fig.tight_layout(rect=(0, 0, 1, top), h_pad=0.4)
    path = out / "dash_timeline.svg"
    fig.savefig(path)
    plt.close(fig)
    return path


def build(root: Path) -> Path:
    ps.use()
    out = root / "results" / "figures"
    out.mkdir(parents=True, exist_ok=True)
    runs, imp, base = load(root)
    figs = {"progress": progress(runs, imp, out), "outcomes": outcomes(runs, base, out), "implications": implications(imp, out),
            "reasoning": reasoning(runs, out), "evolution": evolution(runs, out), "timeline": timeline(root, out)}
    from .results_figures import episodes
    figs["episodes"] = episodes(root, sorted(p.stem for p in (root / "results" / "campaigns").glob("*.json")))
    n = {p: sum(s["protocol"] == p for s in runs) for p in PROTOCOLS}
    md = ["# Dashboard", "",
          f"Generated by `uv run csd dashboard` from {len(runs)} study runs ({', '.join(f'{LABEL[p]}: {n[p]}' for p in PROTOCOLS)}). "
          "Diagnostics, not targets: a number here becomes a goal only through an experiment card.", ""]
    captions = {
        "progress": "**Is it improving?** Every condition in the order it ran, per system. C002 runs inherited earlier runs' "
                    "playbooks (answers included); C003 runs started fresh, so C003 is what the agent discovers on its own. "
                    "C004 is C003's 0.3 arm with gpt-6-sol in place of gpt-6-luna (all others: gpt-6-luna). "
                    "The causal check is the strongest test available per system: interventions (particles, grid), DREAM4 "
                    "knockouts (biology), the Niño 3.4 forecast six months ahead (climate).",
        "episodes": "**Does episode 2 improve on episode 1?** Per study, the best validation R² so far and the graph AUROC of "
                    "that submission, after episode 1 and after episode 2, by campaign. Most lines are flat: the second "
                    "episode rarely changes the answer. Behaviour per arm: [studies/TRACES.md](studies/TRACES.md); what each "
                    "campaign found: [solutions/](solutions/).",
        "timeline": "**The loop, turn by turn.** Each dot is one tool call in the latest study with a structured trace "
                    "(`trace.jsonl`): shell commands, lab-notebook entries, submissions. Open green: refused by the protocol "
                    "or failed. Below: cumulative cost.",
        "outcomes": "**What gets discovered.** The chosen submission of each run (selected by validation R², scored against the truth "
                    "it never saw). Dashed: the baseline on the same held-out data. EV and climate graphs are scored on labeled pairs only.",
        "implications": "**Prediction is not causation.** Each line is one run's submissions; the ring is the one validation R² chose. "
                        "Particles and grid: how the other variables respond to a 3 SD push, against the true dynamics. "
                        "Biology: predicted against measured DREAM4 knockouts. Flat lines with spread mean selection by prediction is "
                        "blind to causal correctness.",
        "reasoning": "**How the agent reasons.** From each run's lab-notebook audit. The two marked \"enforced in 0.3\" show "
                     "compliance, not a finding. Supported edge claims true is measured only where hypotheses state their edges "
                     "(0.3) and the truth labels the pair; dashed: what guessing would get.",
        "evolution": "**Graph evolution within a run.** Does the graph improve as the agent gets validation feedback? "
                     "Left: against the truth (unseen). Right: what the agent saw.",
    }
    for k, p in figs.items():
        if p:
            md += [f"![{k}](figures/{p.name})", "", captions[k], ""]
    path = root / "results" / "DASHBOARD.md"
    path.write_text("\n".join(md))
    return path
