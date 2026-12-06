"""matplotlib in the pracha.me house style (after prabakaranc98.github.io/figures/house.mplstyle, with
the current greens from pracha.me/design/): ink data, a pencil frame, at most one wash and one accent
point, direct labels, text kept as text in SVG so the page sets it in its own type.

Sized for the page it is read on (docs/FIGURES.md, checked by `csd figlint`): a figure is WIDTH inches wide
(720 px, so a README column shows it at full size), body text 12 pt, nothing under 11 pt, at most two or three
panels across. On a phone that is about 8 px body text; wider figures only shrink it.
"""
from __future__ import annotations

import matplotlib as mpl

INK, INK2, PENCIL, RULE = "#1d211f", "#43473c", "#6c7062", "#e1e6dc"
TITLE, LABEL, ACCENT, WASH, REST = "#1d4a32", "#666c3a", "#2e6b27", "#1e4620", "#a7b8a0"
# right against wrong: the house green and a light orange, apart in lightness so colour-blind readers see them
# (dataviz validator: protan ΔE 20.4; the orange is under 3:1 on white, so always label it directly)
RIGHT, WRONG = ACCENT, "#e8964a"
# up to three highlighted series with no right/wrong meaning: ink, a blue and a brown (validator: protan ΔE 20.0,
# all above 3:1 on white); every other series in GREY
HIGHLIGHT, GREY = [INK, "#3f6fb0", "#a8662a"], "#c9cdc1"
WIDTH = 7.5  # inches: 720 px, the README column without shrinking


RC = {
    "figure.facecolor": "white", "savefig.facecolor": "white", "savefig.bbox": "tight", "savefig.pad_inches": 0.08,
    "svg.fonttype": "none", "svg.hashsalt": "pracha-house",
    "font.family": "sans-serif", "font.sans-serif": ["Avenir Next", "Nunito Sans", "Figtree", "DejaVu Sans"],
    "font.size": 12, "text.color": INK,
    "axes.facecolor": "none", "axes.edgecolor": PENCIL, "axes.linewidth": 0.8, "axes.grid": False,
    "axes.spines.top": False, "axes.spines.right": False, "axes.labelcolor": LABEL, "axes.labelsize": 12,
    "axes.titlesize": 13, "axes.titlecolor": TITLE, "axes.titleweight": "semibold", "axes.titlelocation": "left",
    "axes.titlepad": 8, "axes.prop_cycle": mpl.cycler(color=[INK, PENCIL, REST, INK2]),
    "xtick.color": PENCIL, "ytick.color": PENCIL, "xtick.labelsize": 11, "ytick.labelsize": 11,
    "xtick.major.size": 3, "ytick.major.size": 3,
    "lines.linewidth": 1.8, "lines.markersize": 5, "legend.frameon": False, "legend.fontsize": 11,
    "figure.titlesize": 14, "figure.titleweight": "semibold",
}


def use() -> None:
    mpl.rcParams.update(RC)


def accent(ax, x, y, label: str | None = None, dx: float = 6, dy: float = 4) -> None:
    """The one accent point (the result), with a paper ring and an optional direct label."""
    ax.plot([x], [y], "o", color=ACCENT, markersize=8, markeredgecolor="white", markeredgewidth=2, zorder=5)
    if label:
        ax.annotate(label, (x, y), xytext=(dx, dy), textcoords="offset points", color=ACCENT, fontsize=12, weight="semibold")


def figure(rows: int = 1, cols: int = 1, panel_height: float = 3.0, **kw):
    """A figure the README column shows at full size: WIDTH wide, `panel_height` inches per row."""
    import matplotlib.pyplot as plt
    return plt.subplots(rows, cols, figsize=(WIDTH, panel_height * rows), **kw)


def title(fig, text: str, sub: str | None = None) -> float:
    """The finding as the title, left-aligned, and an optional one-line subtitle, placed in inches from the top so
    they never overlap on short figures. Returns the top of the space left for the axes (for tight_layout's rect)."""
    h = fig.get_figheight()
    fig.suptitle(text, x=0.01, y=1 - 0.08 / h, ha="left", va="top", color=TITLE, fontsize=14, fontweight="semibold")
    if sub:
        fig.text(0.01, 1 - 0.40 / h, sub, ha="left", va="top", color=PENCIL, fontsize=11)
    return 1 - (0.62 if sub else 0.36) / h
