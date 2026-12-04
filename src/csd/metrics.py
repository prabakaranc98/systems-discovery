"""Scoring a predicted score matrix against a true summary graph."""
from __future__ import annotations

import numpy as np
from scipy.stats import rankdata


def auroc(scores, labels) -> float:
    """Area under the ROC curve via ranks (ties count half). NaN if one class is empty."""
    scores = np.asarray(scores, dtype=float)
    labels = np.asarray(labels, dtype=bool)
    n_pos, n_neg = int(labels.sum()), int((~labels).sum())
    if n_pos == 0 or n_neg == 0:
        return float("nan")
    ranks = rankdata(scores)
    return float((ranks[labels].sum() - n_pos * (n_pos + 1) / 2) / (n_pos * n_neg))


def offdiag(n: int) -> np.ndarray:
    return ~np.eye(n, dtype=bool)


def task_auroc(S: np.ndarray, truth: np.ndarray) -> float:
    m = offdiag(truth.shape[0])
    return auroc(S[m], truth[m])


def trap_hit(S: np.ndarray, truth: np.ndarray, traps) -> bool | None:
    """True if any trap (a tempting non-edge) scores at or above the weakest true edge."""
    if not traps:
        return None
    weakest_true = S[truth & offdiag(truth.shape[0])].min()
    return any(S[i, j] >= weakest_true for i, j in traps)
