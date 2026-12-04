"""Simulate a motif as a stable linear vector autoregression.

x_t = sum_l A_l x_{t-l} + e_t, with e_t ~ N(0, I). Observed series are standardized before
any program sees them, which removes the "variance grows downstream" artifact of simulated
benchmarks (Reisach et al. 2021, "Beware of the Simulated DAG!").
"""
from __future__ import annotations

import numpy as np

from .config import DataConfig
from .motifs import Motif


def spectral_radius(A: np.ndarray) -> float:
    """Largest |eigenvalue| of the VAR companion matrix; < 1 means stable."""
    L, n, _ = A.shape
    C = np.zeros((n * L, n * L))
    C[:n, :] = np.concatenate(list(A), axis=1)
    if L > 1:
        C[n:, :-n] = np.eye(n * (L - 1))
    return float(np.max(np.abs(np.linalg.eigvals(C))))


def sample_coefficients(motif: Motif, cfg: DataConfig, rng: np.random.Generator,
                        max_radius: float = 0.95, tries: int = 500) -> np.ndarray:
    """A[l-1][dst, src] is the effect of src at lag l on dst. Resampled until stable."""
    idx = {v: i for i, v in enumerate(motif.nodes)}
    n, L = len(motif.nodes), motif.max_lag
    for _ in range(tries):
        A = np.zeros((L, n, n))
        for v in motif.nodes:
            A[0, idx[v], idx[v]] = cfg.hidden_ar if v in motif.hidden else rng.uniform(*cfg.ar)
        for e in motif.edges:
            lo, hi = cfg.hidden_edge_weight if e.src in motif.hidden else cfg.edge_weight
            A[e.lag - 1, idx[e.dst], idx[e.src]] += rng.uniform(lo, hi) * rng.choice([-1.0, 1.0])
        if spectral_radius(A) < max_radius:
            return A
    raise RuntimeError(f"no stable system found for motif {motif.name!r}")


def simulate(motif: Motif, cfg: DataConfig, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Standardized observed series (T, n_observed) and the true coefficients A (lags, n, n)."""
    A = sample_coefficients(motif, cfg, rng)
    L, n, _ = A.shape
    total = cfg.T + cfg.burn_in + L
    noise = rng.standard_normal((total, n))
    x = np.zeros((total, n))
    for t in range(L, total):
        x[t] = noise[t] + sum(A[l] @ x[t - l - 1] for l in range(L))
    obs = [i for i, v in enumerate(motif.nodes) if v not in motif.hidden]
    X = x[L + cfg.burn_in :, obs]
    return (X - X.mean(axis=0)) / X.std(axis=0), A
