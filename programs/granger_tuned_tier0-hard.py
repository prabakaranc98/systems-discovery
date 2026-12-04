"""Tuned baseline: conditional Granger with LAGS=2, RIDGE=0.0, SCORE='F'.
Chosen by `csd tune` on the search and validation systems of config tier0-hard (mean AUROC 0.870).
SCORE: 'F' (F-statistic), 'pr2' (share of the target's variance the source's lags explain), 'logp' (-log p)."""
import numpy as np
from scipy import stats

LAGS, RIDGE, SCORE = 2, 0.0, 'F'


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
