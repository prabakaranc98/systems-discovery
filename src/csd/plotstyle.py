"""matplotlib in the pracha.me house style (after prabakaranc98.github.io/figures/house.mplstyle, with
the current greens from pracha.me/design/): ink data, a pencil frame, at most one wash and one accent
point, direct labels, text kept as text in SVG so the page sets it in its own type."""
from __future__ import annotations

import matplotlib as mpl

INK, INK2, PENCIL, RULE = "#1d211f", "#43473c", "#6c7062", "#e1e6dc"
TITLE, LABEL, ACCENT, WASH, REST = "#1d4a32", "#666c3a", "#2e6b27", "#1e4620", "#a7b8a0"

RC = {
    "figure.facecolor": "white", "savefig.facecolor": "white", "savefig.bbox": "tight", "savefig.pad_inches": 0.06,
    "svg.fonttype": "none", "svg.hashsalt": "pracha-house",
    "font.family": "sans-serif", "font.sans-serif": ["Avenir Next", "Nunito Sans", "Figtree", "DejaVu Sans"],
    "font.size": 10, "text.color": INK,
    "axes.facecolor": "none", "axes.edgecolor": PENCIL, "axes.linewidth": 0.6, "axes.grid": False,
    "axes.spines.top": False, "axes.spines.right": False, "axes.labelcolor": LABEL, "axes.labelsize": 9.5,
    "axes.titlesize": 10.5, "axes.titlecolor": TITLE, "axes.titleweight": "semibold", "axes.titlelocation": "left",
    "axes.prop_cycle": mpl.cycler(color=[INK, PENCIL, REST, INK2]),
    "xtick.color": PENCIL, "ytick.color": PENCIL, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
    "xtick.major.size": 2.5, "ytick.major.size": 2.5,
    "lines.linewidth": 1.1, "lines.markersize": 3.5, "legend.frameon": False, "legend.fontsize": 8.5,
}


def use() -> None:
    mpl.rcParams.update(RC)


def accent(ax, x, y, label: str | None = None, dx: float = 6, dy: float = 4) -> None:
    """The one accent point (the result), with a paper ring and an optional direct label."""
    ax.plot([x], [y], "o", color=ACCENT, markersize=6, markeredgecolor="white", markeredgewidth=1.5, zorder=5)
    if label:
        ax.annotate(label, (x, y), xytext=(dx, dy), textcoords="offset points", color=ACCENT, fontsize=8.5, weight="semibold")
