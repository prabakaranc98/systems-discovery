"""The acceptance gate and hypothesis status, shared by both harnesses.

A submitted program is a hypothesis ("this change improves discovery"). Its status:
  invalid               failed a hard check
  rejected: screen      no gain over its parent on the search systems
  rejected: validation  gain on search, but not distinguishable from its parent on the validation systems
  accepted              paired gain over its parent on validation, lower bound of a one-sided bootstrap
                        interval at level `alpha` above 0. Only accepted programs (and the seed) can be
                        parents, and the best program is the accepted one with the highest validation score.
Validation systems are separate from search (which screens) and held-out (which only reports).
"""
from __future__ import annotations

import numpy as np

from .config import Experiment
from .evaluate import EvalResult, evaluate_code
from .tasks import Task


def paired_lower_bound(child: EvalResult, parent: EvalResult, alpha: float, n_boot: int, seed: int = 0) -> tuple[float, float]:
    """Mean paired AUROC gain (child − parent) over the same systems, and its one-sided lower bound."""
    pa = {(t["motif"], t["seed"]): t["auroc"] for t in parent.per_task}
    d = np.array([t["auroc"] - pa[(t["motif"], t["seed"])] for t in child.per_task if (t["motif"], t["seed"]) in pa])
    means = d[np.random.default_rng(seed).integers(0, len(d), (n_boot, len(d)))].mean(axis=1)
    return float(d.mean()), float(np.percentile(means, 100 * alpha))


class Gate:
    def __init__(self, exp: Experiment, validation: list[Task]):
        self.exp, self.validation = exp, validation

    def validate(self, code: str) -> EvalResult:
        return evaluate_code(code, self.validation, self.exp)

    def judge(self, code: str, search: EvalResult, parent_search: EvalResult, parent_val: EvalResult) -> tuple[str, EvalResult | None, dict]:
        """Returns (status, validation result or None, details)."""
        a = self.exp.accept
        if not search.valid:
            return "invalid", None, {}
        if search.score <= parent_search.score + a.screen_margin:
            return "rejected: screen", None, {"search_gain": search.score - parent_search.score}
        val = self.validate(code)
        if not val.valid:
            return "invalid", val, {"reason": f"on validation: {val.reason}"}
        gain, lower = paired_lower_bound(val, parent_val, a.alpha, a.n_boot)
        details = {"search_gain": search.score - parent_search.score, "validation_gain": gain, "lower_bound": lower}
        return ("accepted" if lower > 0 else "rejected: validation"), val, details


def tree_stats(rows: list[dict]) -> dict:
    """How the hypotheses of a run branched and fared. rows: archive rows with id, parent, status."""
    hyps = [r for r in rows if r["parent"] is not None]
    kids: dict[int, int] = {}
    depth = {rows[0]["id"]: 0}
    for r in hyps:
        kids[r["parent"]] = kids.get(r["parent"], 0) + 1
        depth[r["id"]] = depth.get(r["parent"], 0) + 1
    count = lambda s: sum(1 for r in hyps if r.get("status", "").startswith(s))  # noqa: E731
    checks = [c for r in hyps for c in r.get("prediction_check", [])]
    return {
        "hypotheses": len(hyps), "accepted": count("accepted"), "rejected_screen": count("rejected: screen"),
        "rejected_validation": count("rejected: validation"), "invalid": count("invalid"),
        "acceptance_rate": round(count("accepted") / len(hyps), 3) if hyps else None,
        "parents_used": len(kids), "mean_children": round(float(np.mean(list(kids.values()))), 2) if kids else 0,
        "max_depth": max(depth.values()),
        "prediction_accuracy": round(float(np.mean([c["correct"] for c in checks])), 3) if checks else None,
        "first_accept": next((r["id"] for r in hyps if r.get("status") == "accepted"), None),
    }
