"""Baseline: strongest lagged cross-correlation, max over lags 1..max_lag of |corr(x_i[t-l], x_j[t])|."""
import numpy as np


def discover(X, max_lag):
    X = np.asarray(X, dtype=float)
    T, n = X.shape
    S = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                S[i, j] = max(abs(np.corrcoef(X[: T - l, i], X[l:, j])[0, 1]) for l in range(1, max_lag + 1))
    return S
