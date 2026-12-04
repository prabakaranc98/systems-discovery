"""Tier 1b: dynamical systems defined only by their equations, with neutral names and descriptions.

Each system is a dict of right-hand sides {variable: {term: coefficient}}, in the term syntax the evaluator scores
(products with powers, the constant "1"). The simulator integrates exactly those equations (Euler-Maruyama, additive
noise), so the truth graph, the true terms and the interventional check all come from one definition.

Names and descriptions say nothing about the domain, so the model cannot recall the answer: these are recall-free by
construction (the climate and biology systems are not). They exist so the meta-loop can keep training, selection and
test systems apart (docs/META-LOOP-SPEC.md).

  chain3   a three-level food chain (Lotka-Volterra, prey self-limited): product interactions, noisy damped oscillations
  fhn2     two coupled excitable units (FitzHugh-Nagumo): cubic terms, a weak coupling
  lorenz3  the Lorenz system: chaotic, product terms
"""
from __future__ import annotations

import numpy as np

SPECS = {
    "chain3": {
        "names": ["s1", "s2", "s3"],
        "terms": {"s1": {"s1": 1.0, "s1^2": -0.2, "s1*s2": -0.5},
                  "s2": {"s2": -0.5, "s1*s2": 0.5, "s2*s3": -0.4},
                  "s3": {"s3": -0.3, "s2*s3": 0.3}},
        # a stable positive equilibrium at (2.5, 1.0, 1.875); noise keeps it moving
        "x0": [2.5, 1.0, 1.875], "x0_spread": 0.4, "sigma": 0.15, "dt": 0.01, "every": 10, "T": 2500, "floor": 1e-3,
        "description": "A simulated system of 3 interacting quantities s1, s2, s3 (dimensionless, always positive).",
    },
    "fhn2": {
        "names": ["a1", "b1", "a2", "b2"],
        "terms": {"a1": {"a1": 0.7, "a1^3": -1 / 3, "b1": -1.0, "1": 0.5, "a2": 0.3},
                  "b1": {"a1": 0.08, "1": 0.056, "b1": -0.064},
                  "a2": {"a2": 0.7, "a2^3": -1 / 3, "b2": -1.0, "1": 0.5, "a1": 0.3},
                  "b2": {"a2": 0.08, "1": 0.056, "b2": -0.064}},
        "x0": [0.0, 0.0, 1.0, 0.5], "x0_spread": 0.5, "sigma": 0.05, "dt": 0.02, "every": 5, "T": 3000,
        "description": "A simulated system of 4 interacting quantities a1, b1, a2, b2 (dimensionless).",
    },
    "lorenz3": {
        "names": ["z1", "z2", "z3"],
        "terms": {"z1": {"z1": -10.0, "z2": 10.0},
                  "z2": {"z1": 28.0, "z1*z3": -1.0, "z2": -1.0},
                  "z3": {"z1*z2": 1.0, "z3": -8 / 3}},
        "x0": [1.0, 1.0, 20.0], "x0_spread": 5.0, "sigma": 0.5, "dt": 0.002, "every": 10, "T": 2500,
        "description": "A simulated system of 3 interacting quantities z1, z2, z3 (dimensionless).",
    },
}


def _rhs(X: np.ndarray, names: list[str], terms: dict) -> np.ndarray:
    from ..implications import term_value
    v = {n: X[:, i] for i, n in enumerate(names)}
    return np.column_stack([sum(c * term_value(t, v) for t, c in terms[n].items()) for n in names])


def simulate(system: str, seed: int) -> tuple[np.ndarray, float]:
    p = SPECS[system]
    rng = np.random.default_rng(seed)
    x = np.array(p["x0"], float) + p["x0_spread"] * rng.standard_normal(len(p["names"]))
    if "floor" in p:
        x = np.maximum(x, 0.2)
    out = np.empty((p["T"], len(p["names"])))
    burn = 500
    for step in range(burn + p["T"] * p["every"]):
        x = x + p["dt"] * _rhs(x[None, :], p["names"], p["terms"])[0] + p["sigma"] * np.sqrt(p["dt"]) * rng.standard_normal(len(x))
        if "floor" in p:
            x = np.maximum(x, p["floor"])
        if step >= burn and (step - burn) % p["every"] == 0:
            out[(step - burn) // p["every"]] = x
    return out, p["dt"] * p["every"]


def truth_graph(system: str) -> np.ndarray:
    """G[a, b] = variable a appears in the equation of variable b (diagonal ignored)."""
    p = SPECS[system]
    names = p["names"]
    G = np.zeros((len(names), len(names)), bool)
    for j, target in enumerate(names):
        for term in p["terms"][target]:
            for i, n in enumerate(names):
                if n in term.replace("^", "*").split("*"):
                    G[i, j] = True
    np.fill_diagonal(G, False)
    return G
