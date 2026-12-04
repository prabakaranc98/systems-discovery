"""Baseline: Lasso-Granger. For each target, an L1-penalized regression on the lagged values of all
series, solved by coordinate descent over a grid of penalties. Score of i -> j: the sum of |coefficients|
of i's lags across the grid, so edges that survive stronger penalties score higher."""
import numpy as np


def _lasso(A, y, lam, iters=3000, tol=1e-12):
    beta = np.zeros(A.shape[1])
    col_sq = (A ** 2).sum(axis=0)
    r = y.copy()
    for _ in range(iters):
        delta = 0.0
        for k in range(A.shape[1]):
            old = beta[k]
            rho = A[:, k] @ r + col_sq[k] * old
            new = np.sign(rho) * max(abs(rho) - lam, 0.0) / col_sq[k]
            if new != old:
                r -= A[:, k] * (new - old)
                beta[k] = new
                delta = max(delta, abs(new - old))
        if delta < tol:
            break
    return beta


def discover(X, max_lag):
    X = np.asarray(X, dtype=float)
    T, n = X.shape
    Z = np.concatenate([X[max_lag - l : T - l] for l in range(1, max_lag + 1)], axis=1)
    Z = (Z - Z.mean(axis=0)) / Z.std(axis=0)
    S = np.zeros((n, n))
    for j in range(n):
        y = X[max_lag:, j] - X[max_lag:, j].mean()
        lam_max = np.abs(Z.T @ y).max()
        for lam in lam_max * np.geomspace(0.9, 0.01, 12):
            beta = _lasso(Z, y, lam)
            for i in range(n):
                if i != j:
                    S[i, j] += np.abs(beta[[l * n + i for l in range(max_lag)]]).sum()
    return S
