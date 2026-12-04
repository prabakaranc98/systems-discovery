"""A gene regulatory network: DREAM4 in-silico challenge, 10-gene networks (Marbach et al. 2009/2010;
GeneNetWeaver; distributed in the Bioconductor DREAM4 package, GPL). Five networks, each with:
  time series  5 recordings x 21 points (t = 0..1000, step 50); a perturbation acts on some genes
               from t = 0 and is removed at t = 500
  gold standard  the true regulator -> target graph (15 edges in network 1; no self-loops)
  interventions  steady states after knocking out / knocking down each gene, and dual knockouts
Truth for the causal target is the gold standard. The generating equations (thermodynamic
models of transcription, with noise) are not given as terms, so the dynamical target is scored
by prediction only. Downloaded data is untrusted: it is parsed as TSV, never executed.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

DT = 50.0


def _dir(root: Path, network: int) -> Path:
    return root / "data" / "external" / "dream4" / "lightlyProcessedDownloadedData" / f"insilico_size10_{network}"


def names() -> list[str]:
    return [f"G{i}" for i in range(1, 11)]


def time_series(root: Path, network: int = 1) -> list[np.ndarray]:
    """The 5 recordings, each (21, 10); blank lines separate recordings in the file."""
    series, cur = [], []
    for line in (_dir(root, network) / "timeseries.tsv").read_text().splitlines()[1:]:
        if not line.strip():
            if cur:
                series.append(np.array(cur))
                cur = []
            continue
        cur.append([float(x) for x in line.split("\t")[1:]])
    if cur:
        series.append(np.array(cur))
    return series


def truth_graph(root: Path, network: int = 1) -> np.ndarray:
    idx = {g: i for i, g in enumerate(names())}
    G = np.zeros((10, 10), dtype=bool)
    for line in (_dir(root, network) / "goldStandard.tsv").read_text().splitlines():
        a, b, w = line.split("\t")
        if w.strip() == "1":
            G[idx[a], idx[b]] = True
    return G


def interventions(root: Path, network: int = 1) -> dict[str, np.ndarray]:
    """Steady states: wildtype (1, 10); knockouts and knockdowns (10, 10), row k = gene k perturbed."""
    def read(name: str) -> np.ndarray:
        rows = [line.split("\t") for line in (_dir(root, network) / name).read_text().splitlines()[1:] if line.strip()]
        return np.array([[float(x) for x in r] for r in rows])
    return {k: read(f"{k}.tsv") for k in ("wildtype", "knockouts", "knockdowns")}
