"""Baseline: chance. A deterministic pseudo-random score computed from the two series'
values, so it passes the determinism and column-order checks while carrying no causal signal."""
import numpy as np


def discover(X, max_lag):
    X = np.asarray(X, dtype=float)
    n = X.shape[1]
    S = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                v = float(X[0, i] * 12.9898 + X[0, j] * 78.233)  # first values only: no causal signal
                S[i, j] = (np.sin(v) * 43758.5453) % 1.0
    return S
