"""Seed: conditional (multivariate) Granger causality.

For each target j, compare a regression of x_j on the past of all series with one that
drops the past of series i. A larger F-statistic means i's past adds more information.
"""
import numpy as np


def _lagged(X, max_lag):
    T, n = X.shape
    Z = np.concatenate([X[max_lag - l : T - l] for l in range(1, max_lag + 1)], axis=1)
    return Z, X[max_lag:]  # column l*n + i of Z is series i at lag l+1


def _rss(A, y):
    A1 = np.column_stack([np.ones(len(A)), A])
    beta, *_ = np.linalg.lstsq(A1, y, rcond=None)
    r = y - A1 @ beta
    return float(r @ r)


def discover(X, max_lag):
    X = np.asarray(X, dtype=float)
    n = X.shape[1]
    Z, Y = _lagged(X, max_lag)
    dof = len(Y) - Z.shape[1] - 1
    S = np.zeros((n, n))
    for j in range(n):
        rss_full = _rss(Z, Y[:, j])
        for i in range(n):
            if i != j:
                keep = [c for c in range(Z.shape[1]) if c % n != i]
                rss_restricted = _rss(Z[:, keep], Y[:, j])
                S[i, j] = ((rss_restricted - rss_full) / max_lag) / (rss_full / dof)
    return S
