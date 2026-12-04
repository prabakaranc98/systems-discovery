"""Causal motifs: small systems with a known lagged graph, defined in configs/motifs/*.toml."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Edge:
    src: str
    dst: str
    lag: int


@dataclass(frozen=True)
class Motif:
    name: str
    nodes: tuple[str, ...]
    edges: tuple[Edge, ...]
    hidden: tuple[str, ...] = ()
    traps: tuple[tuple[str, str], ...] = ()
    note: str = ""

    @property
    def observed(self) -> tuple[str, ...]:
        return tuple(v for v in self.nodes if v not in self.hidden)

    @property
    def max_lag(self) -> int:
        return max(e.lag for e in self.edges)

    def truth(self) -> np.ndarray:
        """Summary graph over observed nodes: truth[i, j] = i causes j at some lag."""
        idx = {v: i for i, v in enumerate(self.observed)}
        A = np.zeros((len(idx), len(idx)), dtype=bool)
        for e in self.edges:
            if e.src in idx and e.dst in idx:
                A[idx[e.src], idx[e.dst]] = True
        return A


def motifs_from_dicts(items: list[dict]) -> tuple[Motif, ...]:
    motifs = []
    for m in items:
        edges = tuple(Edge(s, t, int(lag)) for s, t, lag in m["edges"])
        nodes = tuple(m["nodes"]) if "nodes" in m else tuple(dict.fromkeys(v for e in edges for v in (e.src, e.dst)))
        motifs.append(Motif(
            name=m["name"], nodes=nodes, edges=edges,
            hidden=tuple(m.get("hidden", ())), traps=tuple(tuple(t) for t in m.get("traps", ())),
            note=m.get("note", ""),
        ))
    return tuple(motifs)
