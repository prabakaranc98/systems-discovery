"""The five systems, for understanding: definitions, true or labeled graphs, and a first look at the data.

  systems_graphs.svg     the graph each system is scored against (true, or labels for EV and climate)
  climate_indices.svg    the four ENSO indices from 1980, with the train / validation / held-out years
  climate_leadlag.svg    lagged correlation of each index with Niño 3.4 on the training years
  biology_series.svg     DREAM4 time series, one panel per gene
  biology_knockouts.svg  measured knockout effects: what models are tested against

Writes results/SYSTEMS.md with a definition table per system. Particles, grid and EV data figures come from
the three-systems notebook (results/systems/). Evaluator-side: nothing here is shown to the agent.
"""
from __future__ import annotations

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

from . import plotstyle as ps  # noqa: E402

NEG = "#9a5b3c"  # the warm pole for signed effects; the cool pole is the house accent
ROW = 2.7  # inches per row of small graphs: its heading (0.8 in) over a 1.9 in graph with its node labels


def heading(fig, text: str, sub: str | None = None, sub_size: float = 11) -> float:
    """The figure's title (and a one-line subtitle), placed in inches from the top so it holds at any figure height.
    Returns the top of the panel area, as a figure fraction, for tight_layout(rect=...)."""
    h = fig.get_figheight()  # fig.text, not suptitle: tight_layout would reserve a suptitle's room a second time
    fig.text(0.01, 1 - 0.06 / h, text, ha="left", va="top", color=ps.TITLE, fontsize=14, fontweight="semibold")
    if sub:
        fig.text(0.01, 1 - 0.36 / h, sub, ha="left", va="top", color=ps.PENCIL, fontsize=sub_size)
    return 1 - (0.62 if sub else 0.38) / h


def panel_head(ax, name: str, lines: list[str], size: float = 12, color: str = ps.PENCIL) -> None:
    """A panel's name (13 pt) over one or two short lines of detail, left-aligned above the panel."""
    ax.set_title(name, loc="left", fontsize=13, pad=8 + 1.5 * size * len(lines))
    ax.annotate("\n".join(lines), (0, 1), xycoords="axes fraction", xytext=(0, 3), textcoords="offset points",
                ha="left", va="bottom", fontsize=size, color=color, linespacing=1.15, annotation_clip=False)


def pack(spans: list[int], cols: int = 3) -> list[list[int]]:
    """Panels into rows of `cols` slots, in order, a later one-slot panel filling a gap a wide one leaves."""
    rows, left = [], list(range(len(spans)))
    while left:
        row, free = [], cols
        for i in list(left):
            if spans[i] <= free:
                row.append(i)
                left.remove(i)
                free -= spans[i]
            if not free:
                break
        rows.append(row)
    return rows


def span(names) -> int:
    """Two slots for a graph whose node names are long (EV), so its labels fit beside the circle at 12 pt."""
    return 2 if max(len(v) for v in names) >= 8 else 1


def grid_axes(fig, spans: list[int], top: float, cols: int = 3, head: float = 0.8):
    """One axes per panel, packed into rows (see pack), `head` inches above each for its heading; returns them in the
    input order."""
    rows = pack(spans, cols)
    h = fig.get_figheight()
    box = (top * h - 0.12 - head * len(rows)) / len(rows)  # inches of graph per row
    gs = fig.add_gridspec(len(rows), cols, top=top - head / h, bottom=0.12 / h, left=0.005, right=0.995,
                          hspace=head / box, wspace=0.12)
    axes = {}
    for r, row in enumerate(rows):
        c = 0
        for i in row:
            axes[i] = fig.add_subplot(gs[r, c:c + spans[i]])
            c += spans[i]
    return [axes[i] for i in range(len(spans))], len(rows)


def ring(ax, names, r: float = 0.86) -> np.ndarray:
    """Nodes on a circle with their names outside it at 12 pt; returns the node positions."""
    n = len(names)
    ang = np.linspace(np.pi / 2, np.pi / 2 - 2 * np.pi, n, endpoint=False)
    u = np.c_[np.cos(ang), np.sin(ang)]
    for (ux, uy), name in zip(u, names):
        ax.plot([ux * r], [uy * r], "o", ms=6.5, mfc="white", mec=ps.INK, mew=1.0, zorder=3)
        ax.text(ux * (r + 0.14), uy * (r + 0.14), name, ha="center" if abs(ux) < 0.3 else ("left" if ux > 0 else "right"),
                va="center" if abs(uy) < 0.8 else ("bottom" if uy > 0 else "top"), fontsize=12, color=ps.INK, zorder=4)
    ax.update_datalim([(-1.5, -1.2), (1.5, 1.2)])  # the circle and its labels; the wider side grows to fill the slot
    ax.margins(0)
    ax.autoscale_view()
    ax.set_aspect("equal", adjustable="datalim")
    ax.axis("off")
    return u * r


def arrow(ax, a, b, **style) -> None:
    ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", shrinkA=6, shrinkB=6, mutation_scale=10,
                                          connectionstyle="arc3,rad=0.12", **style))


def _graph(ax, names, truth, labeled, title):
    n = len(names)
    pos = ring(ax, names)
    for i in range(n):
        for j in range(n):
            if i != j and truth[i, j]:
                arrow(ax, pos[i], pos[j], color=ps.INK, lw=1.0)
    n_lab = int((labeled if labeled is not None else ~np.eye(n, dtype=bool)).sum())
    name, _, kind = title.partition(" (")
    n_edges = int(truth.sum() - np.trace(truth))
    panel_head(ax, name, [f"({kind}" if kind else "", f"{n_edges} edge{'s' * (n_edges != 1)} · {n_lab} pairs scored"])


def build(root):
    from pathlib import Path

    from .study import build as study
    from .systems import biology, climate
    ps.use()
    out = Path(root) / "results" / "systems"
    out.mkdir(parents=True, exist_ok=True)
    from .study import BUILTIN
    from . import taskspec
    sts = {s: study(s, Path(root)) for s in ("particles", "grid", "ev", "biology", "climate")}
    every = {s: study(s, Path(root)) for s in BUILTIN + taskspec.all_ids(Path(root))}

    # three small graphs across (EV's long names take two slots), more systems in more rows: readable in a README column
    titles = {"particles": "particles (true)", "grid": "grid (true)", "ev": "EV (physics labels)",
              "biology": "biology (gold standard)", "climate": "climate (theory labels)", "chain3": "chain3 (true, recall-free)",
              "fhn2": "fhn2 (true, recall-free)", "lorenz3": "lorenz3 (true, recall-free)",
              "chain4-hidden": "chain4-hidden (task file; h hidden)", "common-cause": "common-cause (task file; h hidden)",
              "fhn3-weak": "fhn3-weak (task file)"}
    items = list(every.items())
    spans = [span(st.names) for _, st in items]
    n_rows = len(pack(spans))
    fig = plt.figure(figsize=(ps.WIDTH, 0.74 + ROW * n_rows))
    top = heading(fig, "What each system is scored against", "an arrow means the source drives the target")
    axes, _ = grid_axes(fig, spans, top)
    for ax, (k, st) in zip(axes, items):
        _graph(ax, st.names, st.truth, st.labeled, titles.get(k, k))
    fig.savefig(out / "systems_graphs.svg")
    plt.close(fig)

    X, months = climate.load(Path(root))
    years = np.array([y + (m - 0.5) / 12 for y, m in months])
    fig, axes = ps.figure(4, 1, panel_height=1.55, sharex=True)
    fig.set_figheight(fig.get_figheight() + 0.75)
    for ax, j, name in zip(axes, range(4), climate.NAMES):
        ax.axvspan(2010, 2016, color=ps.RULE, lw=0)
        ax.axvspan(2016, years[-1] + 0.1, color="#f1f4ee", lw=0)
        ax.plot(years, X[:, j], color=ps.INK, lw=1.0)
        ax.axhline(0, color=ps.PENCIL, lw=0.5)
        ax.set_title(f"{name} ({climate.UNITS[name]})", fontsize=12)
        ax.yaxis.set_major_locator(plt.MaxNLocator(3))
    for x, label, ha in ((2009.5, "train", "right"), (2013, "validation", "center"), ((2016 + years[-1]) / 2, "held out", "center")):
        axes[0].annotate(label, (x, 1), xycoords=("data", "axes fraction"), xytext=(0, 4), textcoords="offset points",
                         ha=ha, va="bottom", fontsize=12, color=ps.PENCIL)
    top = heading(fig, "ENSO, four NOAA monthly indices, 1980 to 2026", "the held-out years include 2023–24 and 2026", 12)
    fig.tight_layout(rect=(0, 0, 1, top), h_pad=0.8)
    fig.savefig(out / "climate_indices.svg")
    plt.close(fig)

    T = climate.split(X, months, "search")
    lags = np.arange(-18, 19)
    fig, ax = ps.figure(1, 1, panel_height=4.0)
    best, ends = {}, []
    for j, name in enumerate(climate.NAMES[1:], start=1):
        cc = [np.corrcoef(T[max(0, -L):len(T) - max(0, L), j], T[max(0, L):len(T) - max(0, -L), 0])[0, 1] for L in lags]
        ax.plot(lags, cc, lw=1.5, color={1: ps.INK, 2: ps.PENCIL, 3: ps.REST}[j], label=name)
        k = int(np.argmax(np.abs(cc)))
        best[name] = (int(lags[k]), float(cc[k]))
        if name == "wwv":  # the two halves of the recharge oscillator
            cc_ = np.array(cc)
            kp = int(np.argmax(np.where(lags > 0, cc_, -9)))
            kn = int(np.argmin(np.where(lags < 0, cc_, 9)))
            best["recharge"], best["discharge"] = (int(lags[kp]), float(cc_[kp])), (int(lags[kn]), float(cc_[kn]))
        ends.append([cc[-1], name])
    ends.sort()
    at = [y for y, _ in ends]
    for k in range(1, len(at)):  # direct labels at the line ends, one 12 pt line apart, centred on the ends
        at[k] = max(at[k], at[k - 1] + 0.2)
    at = np.array(at) + np.mean([y for y, _ in ends]) - np.mean(at)
    for y, (_, name) in zip(at, ends):
        ax.annotate(name, (lags[-1], y), xytext=(5, 0), textcoords="offset points", fontsize=12, va="center",
                    color=ps.INK, annotation_clip=False)
    L, c = best["recharge"]
    ps.accent(ax, L, c)
    ax.annotate(f"recharge: wwv leads\nby {L} months, r = {c:.2f}", (L, c), xytext=(-8, 8), textcoords="offset points",
                ha="right", va="bottom", fontsize=12, color=ps.ACCENT, fontweight="semibold")
    Ld, cd = best["discharge"]
    ax.annotate(f"discharge: Niño 3.4 leads a WWV drop\nby {-Ld} months, r = {cd:.2f}", (Ld, cd), xytext=(-18, -1.25),
                textcoords="data", va="bottom", fontsize=12, color=ps.PENCIL,
                arrowprops=dict(arrowstyle="-", color=ps.PENCIL, lw=0.7, shrinkB=3))
    ax.set_ylim(-1.3, 0.95)
    ax.axhline(0, color=ps.PENCIL, lw=0.4)
    ax.axvline(0, color=ps.RULE, lw=0.8)
    ax.set_xlabel("lag in months (positive: the index leads Niño 3.4)")
    ax.set_ylabel("correlation with Niño 3.4")
    top = heading(fig, "The recharge signal in the raw data", "lead and lag on the training years (1980–2009)")
    fig.tight_layout(rect=(0, 0, 1, top))
    fig.savefig(out / "climate_leadlag.svg")
    plt.close(fig)

    ts = biology.time_series(Path(root))
    n_genes = ts[0].shape[1]
    n_rows = -(-(n_genes + 1) // 3)
    fig, axes = ps.figure(n_rows, 3, panel_height=1.6, sharex=True, sharey=True, squeeze=False)
    fig.set_figheight(fig.get_figheight() + 0.5)
    colours = [ps.INK, ps.INK, ps.INK, ps.PENCIL, ps.REST]
    for g, ax in enumerate(axes.ravel()[:n_genes]):
        for r, rec in enumerate(ts):
            ax.plot(np.arange(len(rec)) * biology.DT, rec[:, g], lw=1.2, color=colours[r], alpha=0.85)
        ax.set_title(f"G{g + 1}")
    key = axes.ravel()[n_genes]
    for k, (colour, label) in enumerate(((ps.INK, "train (3 series)"), (ps.PENCIL, "validation"), (ps.REST, "held out"))):
        key.plot([0.02, 0.22], [0.8 - 0.28 * k] * 2, color=colour, lw=2, transform=key.transAxes)
        key.text(0.28, 0.8 - 0.28 * k, label, va="center", fontsize=12, transform=key.transAxes)
    for ax in axes.ravel()[n_genes:]:
        ax.axis("off")
    for ax in axes.ravel()[n_genes - 3:n_genes]:
        ax.set_xlabel("time")
        ax.xaxis.set_tick_params(labelbottom=True)
    for ax in axes[:, 0]:
        ax.set_ylabel("expression")
    top = heading(fig, "DREAM4 network 1: five perturbation time series of 21 points")
    fig.tight_layout(rect=(0, 0, 1, top), h_pad=0.6)
    fig.savefig(out / "biology_series.svg")
    plt.close(fig)

    iv = biology.interventions(Path(root))
    eff = iv["knockouts"] - iv["wildtype"][0]
    np.fill_diagonal(eff, np.nan)
    cmap = LinearSegmentedColormap.from_list("div", [NEG, "#f3f3ef", ps.ACCENT])
    fig, ax = plt.subplots(figsize=(6.4, 5.4))
    m = np.nanmax(np.abs(eff))
    im = ax.imshow(eff, cmap=cmap, vmin=-m, vmax=m)
    ax.set_xticks(range(10), [f"G{i + 1}" for i in range(10)])
    ax.set_yticks(range(10), [f"KO G{i + 1}" for i in range(10)])
    ax.set_xlabel("gene whose steady state changes")
    cb = fig.colorbar(im, ax=ax, shrink=0.8)
    cb.set_label("change from wildtype")
    ax.set_title("Measured knockout effects: the test for causal models", loc="right")
    fig.tight_layout()
    fig.savefig(out / "biology_knockouts.svg")
    plt.close(fig)

    rows = [
        ("particles", "simulated: 4 particles in double wells, nearest-neighbour springs, Langevin noise",
         "x1..x4, v1..v4", "full: graph and every coefficient", "Granger, SINDy and VAR(1) all have something to find; the nonlinearity (x³) is the test"),
        ("grid", "simulated: 5-bus swing equation on 6 lines", "w1..w5, phi2..phi5", "full: lines and sine coupling",
         "the line graph is easy; sin φ ≈ φ for small swings, so the nonlinearity is practically unidentifiable"),
        ("ev", "real: VED, 3 EVs, 404 drives, 1 s", "speed, current, voltage, SoC, outside temp., heater, AC",
         "partial: physics labels (8 expected edges, nothing drives outside temperature)", "hidden drivers: grade, wind, the driver"),
        ("biology", "DREAM4 in-silico, 10 genes, 5 series × 21 points", "G1..G10",
         "gold-standard graph; knockout and knockdown steady states", "very little data; knockouts are the causal test"),
        ("climate", "real: NOAA monthly indices, 1980 to 2026; the agent gets the original files to 2015",
         "nino34, wwv, wind850, soi", "partial, from theory: 6 expected edges, 3 non-edges",
         "monthly means hide the same-month wind–SST direction; few events; the model may recall ENSO theory"),
    ]
    md = ["# The five systems", "", "Generated by `uv run csd systems`. What each system is, what it is scored against, "
          "and a first look at the data. Nothing here is shown to the agent.", "",
          "| system | what | variables | truth | what makes it hard |", "|---|---|---|---|---|"]
    md += [f"| {a} | {b} | {c} | {d} | {e} |" for a, b, c, d, e in rows]
    md += ["", "| system | time step | train | validation | held out |", "|---|---|---|---|---|"]
    for k, st in sts.items():
        md.append(f"| {k} | {st.dt} {st.time_unit} | {len(st.train)} × {sum(len(x) for x in st.train)} rows | "
                  f"{len(st.validation)} × {sum(len(x) for x in st.validation)} | {len(st.heldout)} × {sum(len(x) for x in st.heldout)} |")
    md += ["", "![graphs](systems/systems_graphs.svg)", "",
           "**The graphs.** Self-effects are not drawn. EV and climate are scored only on labeled pairs.", "",
           "## Particles and grid", "", "![particles](systems/particles_positions.svg)", "", "![grid](systems/grid_traces.svg)", "",
           "## EV", "", "![ev drive](systems/ev_drive.svg)", "", "![ev physics](systems/ev_physics.svg)", "",
           "## Biology", "", "![biology series](systems/biology_series.svg)", "", "![knockouts](systems/biology_knockouts.svg)", "",
           "**Knockouts.** Each row: one gene knocked out; each cell: how another gene's steady state moved. "
           "`csd implications` asks each model to predict this table.", "",
           "## Climate", "", "![indices](systems/climate_indices.svg)", "", "![lead-lag](systems/climate_leadlag.svg)", "",
           f"**Lead and lag.** On the training years both halves of the recharge oscillator are visible before any model: "
           f"warm water volume leads Niño 3.4 by {best['recharge'][0]} months (r = {best['recharge'][1]:.2f}, recharge), and "
           f"Niño 3.4 leads a fall in warm water volume by {-best['discharge'][0]} months (r = {best['discharge'][1]:.2f}, discharge). "
           f"wind850 peaks at lag {best['wind850'][0]} (r = {best['wind850'][1]:.2f}) and SOI at {best['soi'][0]} "
           f"(r = {best['soi'][1]:.2f}): same-month coupling, whose direction monthly data cannot settle.", ""]
    path = Path(root) / "results" / "SYSTEMS.md"
    path.write_text("\n".join(md))
    return path
