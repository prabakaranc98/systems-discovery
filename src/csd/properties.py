"""Properties of a discovery program beyond accuracy, measured on held-out tasks. No LLM involved.

Theory adherence (does it behave as causal inference theory requires?)
  consistency      on identifiable systems, AUROC should rise toward 1 as series get longer
  sign invariance  flipping the sign of a series does not change a causal graph
  null robustness  an added independent series must stay out of the graph and leave the rest unchanged
Verifiability (can a discovery be checked, even without the truth?)
  stability        top-k graphs from the first and second half of each series agree (Jaccard)
  predictive check a VAR restricted to the discovered parents forecasts the last 30% of each series;
                   truth-free score = its error relative to the full VAR. We also test whether this
                   truth-free score tracks the true edge errors across systems (Spearman); if it does,
                   it can verify discoveries on real data, where no truth exists
Explainability of the discovered graph
  lag and sign     for true edges the program finds, a VAR on its graph recovers the true lag and sign

k (edges kept as the program's graph) is the number of true edges, as everywhere else.
"""
from __future__ import annotations

from dataclasses import replace

import numpy as np
from scipy.stats import spearmanr

from .config import Experiment
from .evaluate import _in_top_k
from .metrics import task_auroc
from .motifs import Motif
from .sandbox import run_candidate
from .tasks import Task, make_tasks


def _std(X: np.ndarray) -> np.ndarray:
    return (X - X.mean(axis=0)) / X.std(axis=0)


def _graph(S: np.ndarray, k: int) -> set[tuple[int, int]]:
    top = _in_top_k(S, k)
    return {(int(i), int(j)) for i, j in zip(*np.nonzero(top))}


def _design(X: np.ndarray, j: int, parents: list[int], L: int) -> tuple[np.ndarray, np.ndarray]:
    T = len(X)
    cols = [X[L - l : T - l, i] for i in [j, *parents] for l in range(1, L + 1)]
    return np.column_stack([np.ones(T - L), *cols]), X[L:, j]


def _var_error(X: np.ndarray, parents: dict[int, list[int]], L: int, train: float = 0.7) -> float:
    """Out-of-sample one-step MSE, summed over targets, of a VAR restricted to the given parents."""
    total = 0.0
    for j in range(X.shape[1]):
        A, y = _design(X, j, parents.get(j, []), L)
        cut = int(len(y) * train)
        beta, *_ = np.linalg.lstsq(A[:cut], y[:cut], rcond=None)
        total += float(np.mean((y[cut:] - A[cut:] @ beta) ** 2))
    return total


def _lag_and_sign(X: np.ndarray, j: int, parents: list[int], i: int, L: int) -> tuple[int, float]:
    """Dominant lag and its coefficient for parent i of target j, from a VAR fit on the whole series."""
    A, y = _design(X, j, parents, L)
    beta, *_ = np.linalg.lstsq(A, y, rcond=None)
    block = 1 + L * (1 + parents.index(i))
    coefs = beta[block : block + L]
    lag = int(np.argmax(np.abs(coefs)))
    return lag + 1, float(coefs[lag])


def _parents(edges: set[tuple[int, int]], n: int) -> dict[int, list[int]]:
    return {j: sorted(i for i, jj in edges if jj == j) for j in range(n)}


def identifiable_motifs(motifs: tuple[Motif, ...]) -> set[str]:
    from .assess import identifiability
    return {m.name for m in motifs if identifiability(m)[0]}


def measure(code: str, exp: Experiment, seed: int = 0) -> dict:
    """Run the program on transformed held-out inputs in one sandbox call and compute every property."""
    rng = np.random.default_rng(seed)
    tasks = make_tasks(exp, "heldout")
    L = exp.data.max_lag
    long_T = sorted({exp.data.T, 3 * exp.data.T, 2000})
    longer = {T: make_tasks(replace(exp, data=replace(exp.data, T=T)), "heldout") for T in long_T if T != exp.data.T}
    inputs, flips = {}, {}
    for k, t in enumerate(tasks):
        T, n = t.X.shape
        flips[k] = rng.choice([-1.0, 1.0], size=n)
        noise = np.zeros(T)
        for s in range(1, T):
            noise[s] = 0.5 * noise[s - 1] + rng.standard_normal()
        inputs[f"t{k}_base"] = t.X
        inputs[f"t{k}_flip"] = t.X * flips[k]
        inputs[f"t{k}_null"] = np.column_stack([t.X, _std(noise)])
        inputs[f"t{k}_h1"], inputs[f"t{k}_h2"] = _std(t.X[: T // 2]), _std(t.X[T // 2 :])
    for T, ts in longer.items():
        for k, t in enumerate(ts):
            inputs[f"T{T}_t{k}"] = t.X
    out, errors, seconds, fatal = run_candidate(code, inputs, L, timeout=900)
    if fatal or errors:
        return {"ok": False, "reason": fatal or next(iter(errors.values()))}

    ident = identifiable_motifs(exp.motifs)
    flip_same, null_in, null_keep, stab, pred_free, pred_regret, edge_err, lag_ok, sign_ok = ([] for _ in range(9))
    for k, t in enumerate(tasks):
        n, kk = t.X.shape[1], int(t.truth.sum())
        S = out[f"t{k}_base"]
        g = _graph(S, kk)
        flip_same.append(_graph(out[f"t{k}_flip"], kk) == g)
        Sn = out[f"t{k}_null"]
        weakest = Sn[:n, :n][t.truth].min()
        null_in.append(bool(max(Sn[n, :n].max(), Sn[:n, n].max()) >= weakest))
        null_keep.append(_graph(Sn[:n, :n], kk) == g)
        g1, g2 = _graph(out[f"t{k}_h1"], kk), _graph(out[f"t{k}_h2"], kk)
        stab.append(len(g1 & g2) / max(len(g1 | g2), 1))
        true_edges = {(i, j) for i, j in zip(*np.nonzero(t.truth))}
        full = {(i, j) for i in range(n) for j in range(n) if i != j}
        e_disc, e_true, e_full = (_var_error(t.X, _parents(e, n), L) for e in (g, true_edges, full))
        pred_free.append((e_disc - e_full) / e_full)
        pred_regret.append((e_disc - e_true) / e_true)
        edge_err.append(len(g ^ true_edges))
        par = _parents(g, n)
        for i, j, lag, coef in t.edges:
            if (i, j) in g:
                est_lag, est_coef = _lag_and_sign(t.X, j, par[j], i, L)
                lag_ok.append(est_lag == lag)
                sign_ok.append(np.sign(est_coef) == np.sign(coef))

    consistency = {exp.data.T: float(np.mean([task_auroc(out[f"t{k}_base"], t.truth) for k, t in enumerate(tasks) if t.motif in ident]))}
    for T, ts in longer.items():
        consistency[T] = float(np.mean([task_auroc(out[f"T{T}_t{k}"], t.truth) for k, t in enumerate(ts) if t.motif in ident]))
    rho = spearmanr(pred_free, edge_err).statistic if np.std(edge_err) > 0 else float("nan")
    return {
        "ok": True, "seconds": round(seconds, 1),
        "theory": {"consistency": {str(T): round(v, 4) for T, v in sorted(consistency.items())},
                   "sign_invariance": float(np.mean(flip_same)),
                   "null_intrusion": float(np.mean(null_in)), "null_keeps_graph": float(np.mean(null_keep))},
        "verifiability": {"stability": float(np.mean(stab)), "predictive_excess_vs_full": float(np.mean(pred_free)),
                          "predictive_regret_vs_truth": float(np.mean(pred_regret)),
                          "truth_free_check_tracks_errors": float(rho)},
        "explainability": {"lag_accuracy": float(np.mean(lag_ok)) if lag_ok else float("nan"),
                           "sign_accuracy": float(np.mean(sign_ok)) if sign_ok else float("nan"),
                           "edges_explained": len(lag_ok)},
    }
