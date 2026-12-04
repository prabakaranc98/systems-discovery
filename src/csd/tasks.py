"""Task sets: each task is one simulated system with its true summary graph.

Three splits, three jobs: "search" screens proposals, "validation" accepts or rejects them (the
acceptance gate), "heldout" only reports at the end and never flows back into the loop.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .config import Experiment
from .simulate import simulate


@dataclass(frozen=True)
class Task:
    motif: str
    seed: int
    names: tuple[str, ...]
    X: np.ndarray  # (T, n) standardized
    truth: np.ndarray  # (n, n) bool, truth[i, j] = i causes j
    traps: tuple[tuple[int, int], ...]
    edges: tuple[tuple[int, int, int, float], ...] = ()  # (src, dst, lag, coefficient) between observed nodes


def make_tasks(exp: Experiment, split: str) -> list[Task]:
    seeds = {"search": exp.data.search_seeds, "validation": exp.data.validation_seeds, "heldout": exp.data.heldout_seeds}[split]
    tasks = []
    for k, m in enumerate(exp.motifs):
        idx = {v: i for i, v in enumerate(m.observed)}
        traps = tuple((idx[a], idx[b]) for a, b in m.traps)
        every = {v: i for i, v in enumerate(m.nodes)}
        for s in seeds:
            X, A = simulate(m, exp.data, np.random.default_rng([s, k]))
            edges = tuple((idx[e.src], idx[e.dst], e.lag, float(A[e.lag - 1, every[e.dst], every[e.src]]))
                          for e in m.edges if e.src in idx and e.dst in idx)
            tasks.append(Task(m.name, s, m.observed, X, m.truth(), traps, edges))
    return tasks
