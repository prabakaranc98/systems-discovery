"""Coupled particles in double-well potentials, under Langevin dynamics.

N particles in a chain. Each sits in its own double well U(x) = x^4 - 2x^2 (minima at x = ±1,
barrier height 1), is tied to its neighbours by springs of stiffness k, and feels friction gamma
and thermal noise sigma:
    dx_i = v_i dt
    dv_i = [-4 x_i^3 + 4 x_i - gamma v_i + k (x_{i-1} - x_i) + k (x_{i+1} - x_i)] dt + sigma dW_i
Observed: every position and velocity, every dt_obs. Truth: which variable appears in which
equation (the causal graph) and every coefficient (the dynamics).
"""
from __future__ import annotations

import numpy as np

DEFAULTS = {"n": 4, "k": 0.3, "gamma": 0.5, "sigma": 0.8, "dt": 0.01, "every": 5, "T": 4000}


def names(n: int) -> list[str]:
    return [f"x{i + 1}" for i in range(n)] + [f"v{i + 1}" for i in range(n)]


def neighbours(n: int, i: int) -> list[int]:
    return [j for j in (i - 1, i + 1) if 0 <= j < n]


def simulate(seed: int, **kw) -> tuple[np.ndarray, float]:
    """Returns X (T, 2n) with columns x1..xn, v1..vn, and the observation step dt_obs."""
    p = {**DEFAULTS, **kw}
    n, k, g, s, dt = p["n"], p["k"], p["gamma"], p["sigma"], p["dt"]
    rng = np.random.default_rng(seed)
    x, v = rng.choice([-1.0, 1.0], n) + 0.1 * rng.standard_normal(n), np.zeros(n)
    out = np.empty((p["T"], 2 * n))
    burn = 2000
    for step in range(burn + p["T"] * p["every"]):
        coupling = np.array([sum(k * (x[j] - x[i]) for j in neighbours(n, i)) for i in range(n)])
        a = -4 * x**3 + 4 * x - g * v + coupling
        x, v = x + v * dt, v + a * dt + s * np.sqrt(dt) * rng.standard_normal(n)
        if step >= burn and (step - burn) % p["every"] == 0:
            out[(step - burn) // p["every"]] = np.concatenate([x, v])
    return out, dt * p["every"]


def truth_graph(n: int) -> np.ndarray:
    """G[i, j] = variable i appears in the equation of variable j (diagonal ignored)."""
    G = np.zeros((2 * n, 2 * n), dtype=bool)
    for i in range(n):
        G[n + i, i] = True                      # v_i -> x_i  (dx_i = v_i)
        G[i, n + i] = True                      # x_i -> v_i  (own well)
        for j in neighbours(n, i):
            G[j, n + i] = True                  # x_j -> v_i  (spring)
    return G


def truth_terms(n: int, k: float = DEFAULTS["k"], gamma: float = DEFAULTS["gamma"]) -> dict[str, dict[str, float]]:
    """The true right-hand side of each equation, as {term: coefficient}."""
    terms = {}
    for i in range(n):
        xi, vi = f"x{i + 1}", f"v{i + 1}"
        terms[xi] = {vi: 1.0}
        t = {f"{xi}^3": -4.0, xi: 4.0 - k * len(neighbours(n, i)), vi: -gamma}
        for j in neighbours(n, i):
            t[f"x{j + 1}"] = k
        terms[vi] = t
    return terms
