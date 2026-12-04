"""Baseline: a PCMCI-style method (our simplified implementation, not the reference tigramite code),
with linear partial-correlation tests (ParCorr).
1. Condition selection (PC1): for each target, drop lagged candidates that become independent of it
   given its strongest current candidates (conditioning sets of size 0, 1, 2; alpha 0.2).
2. MCI test: for each source i at lag tau, partial correlation of x_i(t - tau) and x_j(t) given the
   target's parents and the source's own parents shifted by tau. Score of i -> j: max over tau of |r|."""
import numpy as np
from scipy import stats


def _parcorr(x, y, Z):
    if Z:
        A = np.column_stack([np.ones(len(x)), *Z])
        x = x - A @ np.linalg.lstsq(A, x, rcond=None)[0]
        y = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
    r = float(np.corrcoef(x, y)[0, 1])
    df = len(x) - 2 - len(Z)
    t = r * np.sqrt(df / max(1e-12, 1 - r * r))
    return r, float(2 * stats.t.sf(abs(t), df))


def discover(X, max_lag, alpha=0.2, max_cond=2):
    X = np.asarray(X, dtype=float)
    T, n = X.shape
    L2 = 2 * max_lag
    col = lambda i, tau: X[L2 - tau : T - tau, i]  # noqa: E731
    target = lambda j: X[L2:, j]  # noqa: E731
    parents, strength = {}, {}
    for j in range(n):
        cands = [(i, tau) for i in range(n) for tau in range(1, max_lag + 1)]
        for p in range(max_cond + 1):
            kept, frozen = [], dict(strength)  # rank conditioning sets by last round's strengths: order-free
            for c in cands:
                cond = sorted((d for d in cands if d != c), key=lambda d: -frozen.get((d, j), 0.0))[:p]
                r, pval = _parcorr(col(*c), target(j), [col(*d) for d in cond])
                strength[(c, j)] = abs(r)
                if pval <= alpha:
                    kept.append(c)
            cands = kept
            if len(cands) <= p + 1:
                break
        parents[j] = sorted(cands, key=lambda d: -strength[(d, j)])[:3]
    S = np.zeros((n, n))
    for j in range(n):
        for i in range(n):
            if i == j:
                continue
            best = 0.0
            for tau in range(1, max_lag + 1):
                cond = [d for d in parents[j] if d != (i, tau)]
                cond += [(k, t + tau) for k, t in parents[i] if t + tau <= L2]
                r, _ = _parcorr(col(i, tau), target(j), [col(*d) for d in cond])
                best = max(best, abs(r))
            S[i, j] = best
    return S
