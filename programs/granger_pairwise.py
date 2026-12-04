"""Baseline: pairwise Granger causality. Conditions only on the target's own past, so it
should fall for indirect paths and common causes."""
import numpy as np


def _lags(x, max_lag):
    T = len(x)
    return np.column_stack([x[max_lag - l : T - l] for l in range(1, max_lag + 1)])


def _rss(A, y):
    A1 = np.column_stack([np.ones(len(A)), A])
    beta, *_ = np.linalg.lstsq(A1, y, rcond=None)
    r = y - A1 @ beta
    return float(r @ r)


def discover(X, max_lag):
    X = np.asarray(X, dtype=float)
    n = X.shape[1]
    S = np.zeros((n, n))
    for j in range(n):
        y = X[max_lag:, j]
        own = _lags(X[:, j], max_lag)
        rss_r = _rss(own, y)
        for i in range(n):
            if i != j:
                full = np.column_stack([own, _lags(X[:, i], max_lag)])
                rss_f = _rss(full, y)
                dof = len(y) - full.shape[1] - 1
                S[i, j] = ((rss_r - rss_f) / max_lag) / (rss_f / dof)
    return S
