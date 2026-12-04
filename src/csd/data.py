"""The data repository: freeze a config's task sets to files with a checksum manifest.

Tasks are always generated from (config, seed), which is the source of truth. The frozen copy
under data/synthetic/<config>/ exists to inspect the data, share it, and check that a later
generation still produces the same arrays (the manifest records a sha256 per task).
"""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

import numpy as np

from .config import Experiment
from .tasks import Task, make_tasks


def _sha(t: Task) -> str:
    h = hashlib.sha256()
    for a in (t.X, t.truth.astype(np.uint8)):
        h.update(np.ascontiguousarray(a).tobytes())
    return h.hexdigest()


def export(exp: Experiment, root: Path) -> Path:
    out = root / "synthetic" / exp.name
    entries = []
    for split in ("search", "heldout"):
        (out / split).mkdir(parents=True, exist_ok=True)
        for t in make_tasks(exp, split):
            name = f"{split}/{t.motif}-s{t.seed}.npz"
            np.savez(out / name, X=t.X, truth=t.truth, names=np.array(t.names), traps=np.array(t.traps, dtype=int).reshape(-1, 2))
            entries.append({"file": name, "split": split, "motif": t.motif, "seed": t.seed,
                            "T": int(t.X.shape[0]), "n": int(t.X.shape[1]), "edges": int(t.truth.sum()), "sha256": _sha(t)})
    manifest = {
        "config": exp.name,
        "config_sha256": hashlib.sha256(exp.path.read_bytes()).hexdigest(),
        "generated": time.strftime("%Y-%m-%d %H:%M"),
        "arrays": "X: (T, n) standardized series · truth: (n, n) bool, truth[i, j] = i causes j · "
                  "names: observed node names · traps: (k, 2) tempting non-edges",
        "tasks": entries,
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2))
    return out


def verify(exp: Experiment, root: Path) -> list[str]:
    """Regenerate and compare with the manifest. Returns the files whose checksum changed."""
    manifest = json.loads((root / "synthetic" / exp.name / "manifest.json").read_text())
    current = {f"{t_split}/{t.motif}-s{t.seed}.npz": _sha(t)
               for t_split in ("search", "heldout") for t in make_tasks(exp, t_split)}
    return [e["file"] for e in manifest["tasks"] if current.get(e["file"]) != e["sha256"]]
