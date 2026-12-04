"""Spending as a deliberate decision (docs/PROCESS.md): what was spent, on what, what is left, and what a run will cost.

  spent()      every study record and every analyst call, by experiment and model
  estimate()   a campaign or meta-search config: studies × the mean cost per study of that model so far, and the worst case
  headroom()   free: baselines on the systems a run would select on; at the ceiling, selection cannot discriminate (M001)
  power()      free: studies per arm needed to detect a difference, from the replicate noise measured so far
"""
from __future__ import annotations

import json
import math
import tomllib
from collections import defaultdict
from pathlib import Path


def spent(root: Path) -> dict:
    by_exp, by_model, n = defaultdict(float), defaultdict(float), defaultdict(int)
    per_study = defaultdict(list)
    for f in (root / "runs").glob("*-study-*/summary.json"):
        s = json.loads(f.read_text())
        c = s.get("spent_usd") or 0.0
        exp = (s.get("experiment") or "?").replace("meta:m001", "E012")
        by_exp[exp] += c
        by_model[s["model"]] += c
        n[exp] += 1
        per_study[s["model"]].append(c)
    for f in list((root / "results" / "generations").glob("*/analysis.json")) + list((root / "results" / "metasearch").glob("*/gen-*/analysis.json")):
        a = json.loads(f.read_text())
        exp = "E010 analyst" if "generations" in str(f) else "E012 analyst"
        by_exp[exp] += a.get("spent_usd") or 0.0
        by_model[a.get("model", "?")] += a.get("spent_usd") or 0.0
        n[exp] += 1
    caps = tomllib.loads((root / "configs" / "budgets.toml").read_text())
    return {"by_experiment": dict(by_exp), "by_model": dict(by_model), "count": dict(n), "total": sum(by_model.values()),
            "mean_per_study": {m: sum(v) / len(v) for m, v in per_study.items() if v},
            "cap_total": caps.get("project", {}).get("total"), "cap_models": caps.get("models", {})}


def check(root: Path, model: str | None, worst_case: float) -> str:
    """Refuse when the project or the model would pass its cap. Returns the reason, or '' if allowed."""
    s = spent(root)
    if s["cap_total"] is not None and s["total"] + worst_case > s["cap_total"] + 1e-9:
        return (f"project budget: ${s['total']:.2f} spent + up to ${worst_case:.2f} = ${s['total'] + worst_case:.2f}, over the "
                f"${s['cap_total']:.2f} cap in configs/budgets.toml. Raise it deliberately, or shrink the run.")
    m = model or "gpt-6-luna"
    if m in s["cap_models"] and s["by_model"].get(m, 0) + worst_case > s["cap_models"][m] + 1e-9:
        return f"{m}: ${s['by_model'].get(m, 0):.2f} spent + up to ${worst_case:.2f}, over its ${s['cap_models'][m]:.2f} cap"
    return ""


def estimate(root: Path, studies: int, model: str | None, cap_per_study: float) -> tuple[float, float]:
    mean = spent(root)["mean_per_study"].get(model or "gpt-6-luna", cap_per_study)
    return studies * mean, studies * cap_per_study


def headroom(root: Path, systems: list[str], ceiling: float = 0.95) -> list[tuple[str, float, float, bool]]:
    from .study import baselines, build
    out = []
    for k in systems:
        b = baselines(build(k, root))
        g = b.get("granger_auroc", float("nan"))
        out.append((k, g, b["var1_heldout_r2"], g >= ceiling))
    return out


def power(delta: float, sd: float = 0.106, alpha: float = 0.05, beta: float = 0.2) -> int:
    """Studies per arm to detect a difference `delta` in a per-study measure with standard deviation `sd` (two-sided).
    sd 0.106: graph AUROC, from 29 replicate pairs (mean |difference| 0.12)."""
    z = {0.05: 1.96, 0.1: 1.645}[alpha] + {0.2: 0.8416, 0.1: 1.2816}[beta]
    return math.ceil(2 * (z * sd / delta) ** 2)
