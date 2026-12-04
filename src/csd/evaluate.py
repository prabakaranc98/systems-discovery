"""Evaluate a candidate program: hard checks first, then the score. No LLM is involved.

Hard checks (failing any one gives score 0):
  1. static check (allowed imports only, defines discover)
  2. runs within the time limit and returns a finite (n, n) matrix for every input
  3. deterministic: the same input twice gives the same output
  4. column-order invariant: permuting the input columns permutes the output the same way
  5. control: on series whose time order is destroyed (each column shuffled independently,
     marginals kept), mean AUROC must stay near chance. Above eval.control_max means the
     program scores from something other than temporal dependence.
Score: mean AUROC over tasks of the summary graph (i causes j at any lag).
Discovered graph: for each system type, how often each edge ranks in the program's top k
(k = number of true edges), across that type's tasks. Used to track how graphs change.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass, field

import numpy as np

from .config import Experiment
from .metrics import task_auroc, trap_hit
from .sandbox import run_candidate, static_check
from .tasks import Task


@dataclass
class EvalResult:
    valid: bool
    score: float
    reason: str = ""
    per_motif: dict = field(default_factory=dict)
    trap_rate: dict = field(default_factory=dict)
    control_auroc: float = float("nan")
    graphs: dict = field(default_factory=dict)  # motif -> {names, freq, truth, traps}
    per_task: list = field(default_factory=list)  # [{motif, seed, auroc, errors_at_k}], for intervals
    seconds: float = 0.0
    n_tasks: int = 0

    def to_dict(self) -> dict:
        return asdict(self)


def _invalid(reason: str, seconds: float = 0.0, n_tasks: int = 0) -> EvalResult:
    return EvalResult(valid=False, score=0.0, reason=reason, seconds=seconds, n_tasks=n_tasks)


def evaluate_code(code: str, tasks: list[Task], exp: Experiment, seed: int = 0) -> EvalResult:
    reason = static_check(code)
    if reason:
        return _invalid(reason, n_tasks=len(tasks))

    rng = np.random.default_rng(seed)
    inputs, perms = {}, {}
    for k, t in enumerate(tasks):
        p = rng.permutation(t.X.shape[1])
        perms[k] = p
        inputs[f"t{k}_a"] = t.X
        inputs[f"t{k}_b"] = t.X  # same input again: determinism
        inputs[f"t{k}_perm"] = t.X[:, p]
        inputs[f"t{k}_ctrl"] = np.column_stack([rng.permutation(col) for col in t.X.T])

    outputs, errors, seconds, fatal = run_candidate(code, inputs, exp.data.max_lag, exp.eval.timeout_s)
    if fatal:
        return _invalid(fatal, seconds, len(tasks))
    if errors:
        key, msg = next(iter(errors.items()))
        return _invalid(f"error on {key}: {msg}", seconds, len(tasks))

    aurocs, ctrl, traps, topk, per_task = defaultdict(list), [], defaultdict(list), defaultdict(list), []
    for k, t in enumerate(tasks):
        n = t.X.shape[1]
        S, S2, Sp, Sc = (outputs.get(f"t{k}_{s}") for s in ("a", "b", "perm", "ctrl"))
        for M in (S, S2, Sp, Sc):
            if M is None or M.shape != (n, n):
                return _invalid(f"task {k}: output must have shape ({n}, {n})", seconds, len(tasks))
            if not np.all(np.isfinite(M)):
                return _invalid(f"task {k}: output has NaN or inf", seconds, len(tasks))
        tol = 1e-9 + 1e-6 * float(np.abs(S).max())
        if not np.allclose(S, S2, rtol=1e-6, atol=tol):
            return _invalid("not deterministic: same input gave different outputs", seconds, len(tasks))
        p = perms[k]
        if not np.allclose(Sp, S[np.ix_(p, p)], rtol=1e-6, atol=tol):
            return _invalid("not column-order invariant: permuting inputs changed the scores", seconds, len(tasks))
        aurocs[t.motif].append(task_auroc(S, t.truth))
        top = _in_top_k(S, int(t.truth.sum()))
        topk[t.motif].append(top)
        per_task.append({"motif": t.motif, "seed": t.seed, "auroc": aurocs[t.motif][-1],
                         "errors_at_k": int(((top > 0) != t.truth)[~np.eye(len(top), dtype=bool)].sum())})
        ctrl.append(task_auroc(Sc, t.truth))
        hit = trap_hit(S, t.truth, t.traps)
        if hit is not None:
            traps[t.motif].append(hit)

    control = float(np.nanmean(ctrl))
    per_motif = {m: float(np.mean(v)) for m, v in aurocs.items()}
    first = {t.motif: t for t in reversed(tasks)}
    graphs = {m: {"names": list(first[m].names), "freq": np.round(np.mean(v, axis=0), 3).tolist(),
                  "truth": first[m].truth.astype(int).tolist(), "traps": [list(x) for x in first[m].traps]}
              for m, v in topk.items()}
    trap_rate = {m: float(np.mean(v)) for m, v in traps.items()}
    score = float(np.mean([a for v in aurocs.values() for a in v]))
    if control > exp.eval.control_max:
        return EvalResult(False, 0.0, f"control failed: AUROC {control:.2f} on time-shuffled series",
                          per_motif, trap_rate, control, graphs, per_task, seconds, len(tasks))
    return EvalResult(True, score, "", per_motif, trap_rate, control, graphs, per_task, seconds, len(tasks))


def _in_top_k(S: np.ndarray, k: int) -> np.ndarray:
    """1 where an off-diagonal entry is among the k highest scores (ties included)."""
    off = ~np.eye(S.shape[0], dtype=bool)
    threshold = np.sort(S[off])[::-1][k - 1]
    return ((S >= threshold) & off).astype(float)
