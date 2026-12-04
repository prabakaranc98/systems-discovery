"""The tuned baseline: grid search over a parameterized conditional Granger, with no LLM.
Each setting is scored on the search and validation systems (the data the loops see); the best
is written to programs/granger_tuned_<config>.py and the grid to results/tuning-<config>.md.
Held-out systems are never used here. This is the bar an LLM-found program must beat."""
from __future__ import annotations

import itertools
from pathlib import Path

from .config import Experiment
from .evaluate import evaluate_code
from .tasks import make_tasks

TEMPLATE = '''"""Tuned baseline: conditional Granger with LAGS={lags}, RIDGE={ridge}, SCORE={score!r}.
Chosen by `csd tune` on the search and validation systems of config {config} (mean AUROC {fit:.3f}).
SCORE: 'F' (F-statistic), 'pr2' (share of the target's variance the source's lags explain), 'logp' (-log p)."""
import numpy as np
from scipy import stats

LAGS, RIDGE, SCORE = {lags}, {ridge}, {score!r}


def _rss(A, y, lam):
    A1 = np.column_stack([np.ones(len(A)), A])
    P = lam * np.eye(A1.shape[1])
    P[0, 0] = 0.0
    beta = np.linalg.solve(A1.T @ A1 + P, A1.T @ y)
    r = y - A1 @ beta
    return float(r @ r)


def discover(X, max_lag):
    X = np.asarray(X, dtype=float)
    T, n = X.shape
    L = min(LAGS, max_lag)
    Z = np.concatenate([X[L - l : T - l] for l in range(1, L + 1)], axis=1)
    Y = X[L:]
    dof = len(Y) - Z.shape[1] - 1
    S = np.zeros((n, n))
    for j in range(n):
        full = _rss(Z, Y[:, j], RIDGE)
        for i in range(n):
            if i != j:
                keep = [c for c in range(Z.shape[1]) if c % n != i]
                red = _rss(Z[:, keep], Y[:, j], RIDGE)
                F = max(red - full, 0.0) / L / (full / dof)
                if SCORE == "F":
                    S[i, j] = F
                elif SCORE == "pr2":
                    S[i, j] = max(red - full, 0.0) / red
                else:
                    S[i, j] = -np.log(max(stats.f.sf(F, L, dof), 1e-300))
    return S
'''

GRID = {"lags": (1, 2, 3), "ridge": (0.0, 1.0, 10.0), "score": ("F", "pr2", "logp")}


def tune(exp: Experiment, programs: Path, results: Path) -> tuple[Path, dict]:
    tasks = make_tasks(exp, "search") + make_tasks(exp, "validation")
    rows = []
    for lags, ridge, score in itertools.product(*GRID.values()):
        code = TEMPLATE.format(lags=lags, ridge=ridge, score=score, config=exp.name, fit=0.0)
        r = evaluate_code(code, tasks, exp)
        rows.append({"lags": lags, "ridge": ridge, "score": score, "fit": r.score if r.valid else 0.0,
                     "valid": r.valid, "reason": r.reason})
    best = max(rows, key=lambda x: x["fit"])
    out = programs / f"granger_tuned_{exp.name}.py"
    out.write_text(TEMPLATE.format(config=exp.name, **{k: best[k] for k in ("lags", "ridge", "score", "fit")}))
    md = [f"# Tuning: conditional Granger on `{exp.name}`", "",
          f"Grid of {len(rows)} settings, each scored by mean AUROC on {len(tasks)} search and validation systems (held-out never used). "
          f"Chosen: lags {best['lags']}, ridge {best['ridge']}, score {best['score']} ({best['fit']:.3f}) → `{out.name}`.", "",
          "| lags | ridge | score | mean AUROC (search + validation) |", "|---|---|---|---|"]
    md += [f"| {x['lags']} | {x['ridge']} | {x['score']} | {x['fit']:.3f}{'' if x['valid'] else ' (invalid: ' + x['reason'] + ')'} |"
           for x in sorted(rows, key=lambda x: -x["fit"])]
    (results / f"tuning-{exp.name}.md").write_text("\n".join(md) + "\n")
    return out, best
