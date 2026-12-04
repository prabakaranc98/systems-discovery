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


def _graph(ax, names, truth, labeled, title):
    n = len(names)
    ang = np.linspace(np.pi / 2, np.pi / 2 - 2 * np.pi, n, endpoint=False)
    pos = np.c_[np.cos(ang), np.sin(ang)]
    for i in range(n):
        for j in range(n):
            if i != j and truth[i, j]:
                ax.annotate("", pos[j] * 0.86, pos[i] * 0.86,
                            arrowprops=dict(arrowstyle="-|>", color=ps.INK, lw=0.8, shrinkA=7, shrinkB=7,
                                            connectionstyle="arc3,rad=0.12", mutation_scale=7))
    for (x, y), name in zip(pos, names):
        ax.plot([x * 0.86], [y * 0.86], "o", ms=5, mfc="white", mec=ps.INK, mew=0.9, zorder=3)
        ax.text(x * 1.08, y * 1.08, name, ha="center" if abs(x) < 0.3 else ("left" if x > 0 else "right"),
                va="center", fontsize=7, zorder=4, color=ps.INK)
    n_lab = int((labeled if labeled is not None else ~np.eye(n, dtype=bool)).sum())
    ax.set_title(f"{title}\n{int(truth.sum() - np.trace(truth))} edges · {n_lab} pairs scored", fontsize=9)
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.3, 1.3)
    ax.set_aspect("equal")
    ax.axis("off")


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

    fig, axes = plt.subplots(2, 5, figsize=(13, 6.4))
    titles = {"particles": "particles (true)", "grid": "grid (true)", "ev": "EV (physics labels)",
              "biology": "biology (gold standard)", "climate": "climate (theory labels)", "chain3": "chain3 (true, recall-free)",
              "fhn2": "fhn2 (true, recall-free)", "lorenz3": "lorenz3 (true, recall-free)",
              "chain4-hidden": "chain4-hidden (task file; h hidden)", "fhn3-weak": "fhn3-weak (task file)"}
    for ax, (k, st) in zip(axes.ravel(), every.items()):
        _graph(ax, st.names, st.truth, st.labeled, titles.get(k, k))
    fig.suptitle("What each system is scored against: an arrow means the source drives the target", x=0.01, ha="left",
                 y=1.0, color=ps.TITLE, fontsize=10.5, fontweight="semibold")
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    fig.savefig(out / "systems_graphs.svg")
    plt.close(fig)

    X, months = climate.load(Path(root))
    years = np.array([y + (m - 0.5) / 12 for y, m in months])
    fig, axes = plt.subplots(4, 1, figsize=(10, 5.6), sharex=True)
    for ax, j, name in zip(axes, range(4), climate.NAMES):
        ax.axvspan(2010, 2016, color=ps.RULE, lw=0)
        ax.axvspan(2016, years[-1] + 0.1, color="#f1f4ee", lw=0)
        ax.plot(years, X[:, j], color=ps.INK, lw=0.8)
        ax.axhline(0, color=ps.PENCIL, lw=0.4)
        ax.set_ylabel(f"{name}\n({climate.UNITS[name]})", fontsize=7.5, rotation=0, ha="right", va="center")
    axes[0].text(2010.2, axes[0].get_ylim()[1] * 0.85, "validation", fontsize=7, color=ps.PENCIL)
    axes[0].text(2016.2, axes[0].get_ylim()[1] * 0.85, "held out (includes 2023–24 and 2026)", fontsize=7, color=ps.PENCIL)
    axes[0].text(1980.5, axes[0].get_ylim()[1] * 0.85, "train", fontsize=7, color=ps.PENCIL)
    fig.suptitle("ENSO, four NOAA monthly indices, 1980 to 2026", x=0.01, ha="left", color=ps.TITLE, fontsize=10.5,
                 fontweight="semibold")
    fig.tight_layout()
    fig.savefig(out / "climate_indices.svg")
    plt.close(fig)

    T = climate.split(X, months, "search")
    lags = np.arange(-18, 19)
    fig, ax = plt.subplots(figsize=(7.5, 3.2))
    best = {}
    for j, name in enumerate(climate.NAMES[1:], start=1):
        cc = [np.corrcoef(T[max(0, -L):len(T) - max(0, L), j], T[max(0, L):len(T) - max(0, -L), 0])[0, 1] for L in lags]
        ax.plot(lags, cc, lw=1.1, color={1: ps.INK, 2: ps.PENCIL, 3: ps.REST}[j], label=name)
        k = int(np.argmax(np.abs(cc)))
        best[name] = (int(lags[k]), float(cc[k]))
        if name == "wwv":  # the two halves of the recharge oscillator
            cc_ = np.array(cc)
            kp = int(np.argmax(np.where(lags > 0, cc_, -9)))
            kn = int(np.argmin(np.where(lags < 0, cc_, 9)))
            best["recharge"], best["discharge"] = (int(lags[kp]), float(cc_[kp])), (int(lags[kn]), float(cc_[kn]))
        ax.annotate(name, (lags[-1], cc[-1]), xytext=(3, 0), textcoords="offset points", fontsize=7.5, va="center",
                    color=ps.INK, annotation_clip=False)
    L, c = best["recharge"]
    ps.accent(ax, L, c, f"recharge: wwv leads by {L} months, r = {c:.2f}", dx=6, dy=4)
    Ld, cd = best["discharge"]
    ax.annotate(f"discharge: Niño 3.4 leads a WWV drop\nby {-Ld} months, r = {cd:.2f}", (Ld, cd), xytext=(-18, -0.72),
                textcoords="data", fontsize=7.5, color=ps.PENCIL, arrowprops=dict(arrowstyle="-", color=ps.PENCIL, lw=0.5))
    ax.axhline(0, color=ps.PENCIL, lw=0.4)
    ax.axvline(0, color=ps.RULE, lw=0.8)
    ax.set_xlabel("lag in months (positive: the index leads Niño 3.4)")
    ax.set_ylabel("correlation with Niño 3.4")
    ax.set_title("Lead and lag on the training years (1980–2009): the recharge signal in the raw data")
    fig.tight_layout()
    fig.savefig(out / "climate_leadlag.svg")
    plt.close(fig)

    ts = biology.time_series(Path(root))
    fig, axes = plt.subplots(2, 5, figsize=(12, 4), sharex=True, sharey=True)
    for g, ax in enumerate(axes.ravel()):
        for r, rec in enumerate(ts):
            ax.plot(np.arange(len(rec)) * biology.DT, rec[:, g], lw=0.9,
                    color=[ps.INK, ps.INK, ps.INK, ps.PENCIL, ps.REST][r], alpha=0.85)
        ax.set_title(f"G{g + 1}", fontsize=9)
    for ax in axes[1]:
        ax.set_xlabel("time")
    axes[0, 0].set_ylabel("expression")
    axes[1, 0].set_ylabel("expression")
    fig.suptitle("DREAM4 network 1: five perturbation time series of 21 points (ink: train; grey: validation; light: held out)",
                 x=0.01, ha="left", color=ps.TITLE, fontsize=10.5, fontweight="semibold")
    fig.tight_layout()
    fig.savefig(out / "biology_series.svg")
    plt.close(fig)

    iv = biology.interventions(Path(root))
    eff = iv["knockouts"] - iv["wildtype"][0]
    np.fill_diagonal(eff, np.nan)
    cmap = LinearSegmentedColormap.from_list("div", [NEG, "#f3f3ef", ps.ACCENT])
    fig, ax = plt.subplots(figsize=(5.2, 4.4))
    m = np.nanmax(np.abs(eff))
    im = ax.imshow(eff, cmap=cmap, vmin=-m, vmax=m)
    ax.set_xticks(range(10), [f"G{i + 1}" for i in range(10)], fontsize=7.5)
    ax.set_yticks(range(10), [f"KO G{i + 1}" for i in range(10)], fontsize=7.5)
    ax.set_xlabel("gene whose steady state changes")
    cb = fig.colorbar(im, ax=ax, shrink=0.8)
    cb.set_label("change from wildtype", fontsize=8)
    ax.set_title("Measured knockout effects: the test for causal models", fontsize=9.5)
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
