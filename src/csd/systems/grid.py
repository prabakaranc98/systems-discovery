"""A small power grid: buses following the swing equation on a known line network.

    dθ_i = ω_i dt
    M dω_i = [P_i - D ω_i - K Σ_{j ~ i} sin(θ_i - θ_j)] dt + σ dW_i        (Σ P_i = 0)
P_i is each bus's net power injection (generators positive, loads negative); σ is load noise.
As in power systems practice, angles are measured relative to a reference bus (bus 1), so the
observed variables are the frequency deviations ω_1..ω_n and the relative angles φ_i = θ_i - θ_1
for i = 2..n. Truth: which variable appears in which equation (the lines), the sine coupling,
and every coefficient.
"""
from __future__ import annotations

import numpy as np

LINES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 3)]
P = np.array([1.5, -0.5, -0.5, 1.0, -1.5])
DEFAULTS = {"M": 1.0, "D": 0.4, "K": 2.0, "sigma": 0.3, "dt": 0.01, "every": 5, "T": 4000}


def n_buses() -> int:
    return len(P)


def names() -> list[str]:
    n = n_buses()
    return [f"w{i + 1}" for i in range(n)] + [f"phi{i + 1}" for i in range(1, n)]


def adjacency() -> np.ndarray:
    A = np.zeros((n_buses(), n_buses()), dtype=bool)
    for a, b in LINES:
        A[a, b] = A[b, a] = True
    return A


def simulate(seed: int, **kw) -> tuple[np.ndarray, float]:
    """Returns X (T, 2n - 1) with columns w1..wn, phi2..phin, and the observation step dt_obs."""
    p = {**DEFAULTS, **kw}
    n, A = n_buses(), adjacency()
    rng = np.random.default_rng(seed)
    th, w = 0.3 * rng.standard_normal(n), np.zeros(n)
    out = np.empty((p["T"], 2 * n - 1))
    burn = 3000
    for step in range(burn + p["T"] * p["every"]):
        diff = np.sin(th[:, None] - th[None, :]) * A
        dw = (P - p["D"] * w - p["K"] * diff.sum(axis=1)) / p["M"]
        th, w = th + w * p["dt"], w + dw * p["dt"] + p["sigma"] * np.sqrt(p["dt"]) * rng.standard_normal(n) / p["M"]
        if step >= burn and (step - burn) % p["every"] == 0:
            out[(step - burn) // p["every"]] = np.concatenate([w, th[1:] - th[0]])
    return out, p["dt"] * p["every"]


def truth_graph() -> np.ndarray:
    """G[a, b] = variable a appears in the equation of variable b, over (w1..wn, phi2..phin)."""
    n, A = n_buses(), adjacency()
    idx_w = {i: i for i in range(n)}
    idx_phi = {i: n + i - 1 for i in range(1, n)}
    G = np.zeros((2 * n - 1, 2 * n - 1), dtype=bool)
    for i in range(1, n):
        G[idx_w[i], idx_phi[i]] = True          # dphi_i = w_i - w_1
        G[idx_w[0], idx_phi[i]] = True
    for i in range(n):
        for j in range(n):
            if A[i, j]:                          # sin(theta_i - theta_j) = sin(phi_i - phi_j), with phi_1 = 0
                if i > 0:
                    G[idx_phi[i], idx_w[i]] = True
                if j > 0:
                    G[idx_phi[j], idx_w[i]] = True
    np.fill_diagonal(G, False)
    return G


def truth_terms(M: float = DEFAULTS["M"], D: float = DEFAULTS["D"], K: float = DEFAULTS["K"]) -> dict[str, dict[str, float]]:
    """True right-hand sides. Sine terms in canonical form, as the library builds them:
    sin(phi_a - phi_b) with a < b, and sin(phi_a - 0) for a line to the reference bus (phi_1 = 0)."""
    n, A = n_buses(), adjacency()
    terms = {}
    for i in range(1, n):
        terms[f"phi{i + 1}"] = {f"w{i + 1}": 1.0, "w1": -1.0}
    for i in range(n):
        t = {"1": float(P[i] / M), f"w{i + 1}": -D / M}
        for j in range(n):
            if not A[i, j]:
                continue
            if j == 0:      # sin(theta_i - theta_1) = sin(phi_i)
                label, sign = f"sin(phi{i + 1} - 0)", 1.0
            elif i == 0:    # sin(theta_1 - theta_j) = -sin(phi_j)
                label, sign = f"sin(phi{j + 1} - 0)", -1.0
            else:           # sin(phi_i - phi_j) = ±sin(phi_a - phi_b), a < b
                a, b = min(i, j), max(i, j)
                label, sign = f"sin(phi{a + 1} - phi{b + 1})", (1.0 if i == a else -1.0)
            t[label] = t.get(label, 0.0) - sign * K / M
        terms[f"w{i + 1}"] = t
    return terms
