"""Is a setup better than the one before? Every fresh-start condition on the same measures, with 95% bootstrap intervals
over studies (the unit that was replicated). Writes results/EVALUATION.md and results/figures/evaluation.svg."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from . import plotstyle as ps  # noqa: E402
from .meta import HELD_OUT, TRAINING  # noqa: E402

CONDITIONS = [("lab notebook 0.2", "c003-five-systems-fresh", "structured-0.2", "luna"),
              ("reasoning checks 0.3", "c003-five-systems-fresh", "structured", "luna"),
              ("self-referential 0.4 (gen-0)", "c005-v04-luna", "structured-0.4", "luna"),
              ("meta-loop gen-1", "c007-gen1", "structured-0.4", "luna"),
              ("meta-loop gen-2", "c008-gen2", "structured-0.4", "luna"),
              ("meta-loop gen-3 (holistic; parent gen-1)", "c009-gen3", "structured-0.4", "luna"),
              ("Sol, 0.3", "c004-sol", "structured", "sol"),
              ("Sol, 0.4", "c006-v04-sol", "structured-0.4", "sol")]
MEASURES = ["supported claims true", "refuted claims false", "graph AUROC, training", "graph AUROC, held-out", "causal check, training"]


def _studies(root: Path, campaign: str, protocol: str) -> list[dict]:
    f = root / "results" / "campaigns" / f"{campaign}.json"
    if not f.exists():
        return []
    imp_f = root / "results" / "studies" / "implications.json"
    imp = {r["run_id"]: r for r in json.loads(imp_f.read_text())} if imp_f.exists() else {}
    out = []
    for r in json.loads(f.read_text())["rows"]:
        if r.get("error") or r["protocol"] != protocol:
            continue
        a = json.loads((root / "results" / "studies" / f"{r['run_id']}.audit.json").read_text()).get("reasoning") or {}
        m = imp.get(r["run_id"])
        ch = next((x for x in m["submissions"] if x["id"] == m["chosen"]), None) if m else None
        causal = None if ch is None else ch.get("ko_corr" if r["system"] == "biology" else "h10_push3sd")
        out.append({"system": r["system"], "auroc": r.get("graph_auroc"), "causal": None if causal is None else max(causal, -1.0),
                    "sup": (a.get("supported_claims_correct") or 0, a.get("supported_claims") or 0),
                    "ref": (a.get("refuted_claims_correct") or 0, a.get("refuted_claims") or 0)})
    return out


def _stat(studies: list[dict], measure: str) -> float | None:
    if measure in ("supported claims true", "refuted claims false"):
        k = "sup" if measure.startswith("supported") else "ref"
        ok, n = sum(s[k][0] for s in studies if s["system"] in TRAINING), sum(s[k][1] for s in studies if s["system"] in TRAINING)
        return ok / n if n else None
    group, key = (TRAINING, "auroc") if measure == "graph AUROC, training" else (HELD_OUT, "auroc") if "held-out" in measure else (TRAINING, "causal")
    v = [s[key] for s in studies if s["system"] in group and s[key] is not None]
    return float(np.mean(v)) if v else None


def _boot(studies, measure, n=2000, seed=0):
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(n):
        res = [studies[i] for i in rng.integers(0, len(studies), len(studies))]
        v = _stat(res, measure)
        if v is not None:
            vals.append(v)
    return (float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))) if vals else (None, None)


def build(root: Path) -> Path:
    ps.use()
    table = []
    for name, camp, proto, model in CONDITIONS:
        st = _studies(root, camp, proto)
        if not st:
            continue
        table.append((name, model, len(st), {m: (_stat(st, m), *_boot(st, m)) for m in MEASURES}))
    fig, axes = plt.subplots(1, len(MEASURES), figsize=(14, 3.6), sharey=True)
    for ax, m in zip(axes, MEASURES):
        for i, (name, model, n, vals) in enumerate(table):
            v, lo, hi = vals[m]
            if v is None:
                continue
            color = ps.ACCENT if "meta-loop" in name else (ps.PENCIL if model == "sol" else ps.INK)
            ax.plot([lo, hi], [i, i], color=color, lw=1.4)
            ax.plot([v], [i], "o", color=color, ms=5)
        ax.set_title(m, fontsize=9)
        ax.set_xlim(-0.05 if "causal" not in m else -1.05, 1.05)
    axes[0].set_yticks(range(len(table)), [f"{t[0]} ({t[1]}, n={t[2]})" for t in table], fontsize=8)
    axes[0].invert_yaxis()
    fig.suptitle("Every fresh-start condition, with 95% bootstrap intervals over studies (green: meta-loop generations; "
                 "grey: gpt-6-sol). Overlapping intervals: not shown to differ", x=0.01, ha="left", color=ps.TITLE,
                 fontsize=9.5, fontweight="semibold")
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    fig.savefig(root / "results" / "figures" / "evaluation.svg")
    plt.close(fig)
    f = lambda v: "–" if v is None else f"{v:.2f}"  # noqa: E731
    md = ["# Is it better than before? Every condition, with intervals", "",
          "Generated by `uv run csd evaluate`. Fresh starts only (no inherited playbook). Training systems: "
          f"{', '.join(TRAINING)}; held-out: {', '.join(HELD_OUT)}. Mean or pooled share, [95% bootstrap interval over studies]. "
          "With 2 replicates per system per condition, intervals are wide: a difference counts only where intervals separate.", "",
          "![evaluation](figures/evaluation.svg)", "",
          "| condition | model | studies | " + " | ".join(MEASURES) + " |", "|---|---|---|" + "---|" * len(MEASURES)]
    for name, model, n, vals in table:
        md.append(f"| {name} | {model} | {n} | " + " | ".join(f"{f(vals[m][0])} [{f(vals[m][1])}, {f(vals[m][2])}]" for m in MEASURES) + " |")
    path = root / "results" / "EVALUATION.md"
    path.write_text("\n".join(md) + "\n")
    return path
