"""Which submission a study reports (issue #5). Validation R² alone picked causally worse models; this rule adds the
truth-free checks the agent itself can run, so it leaks nothing.

  rule "r2"      the best validation R² (as before)
  rule "checks"  among submissions within `tol` of the best validation R², drop those that blow up when a variable is
                 pushed (truth-free, training data), then take the fewest equation terms; ties by validation R²
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np


def stability(code: str, st, push: float = 3.0, steps: int = 10) -> float | None:
    """Largest move after a push, in units of the data range; None if the model fails. Training data only."""
    from .implications import model_rollout
    X = np.vstack(st.train)
    sd, span = X.std(axis=0), np.ptp(X, axis=0)
    sd[sd == 0], span[span == 0] = 1.0, 1.0
    base = X[np.linspace(0, len(X) - 1, 30).astype(int)]
    d = X.shape[1]
    batch = np.vstack([base + push * sd[i] * np.eye(d)[i] for i in range(d)])
    P = model_rollout(code, batch, steps)
    return None if P is None else float(np.max(np.abs(P - batch) / span))


def terms(eq_file: Path) -> int | None:
    try:
        return sum(len(v) for v in json.loads(eq_file.read_text()).values())
    except Exception:  # noqa: BLE001
        return None


def choose(subs: list[dict], rule: str = "checks", tol: float = 0.005, limit: float = 5.0) -> dict | None:
    """subs: dicts with id, val_r2, and (for 'checks') growth and n_terms."""
    valid = [s for s in subs if s.get("val_r2") is not None]
    if not valid:
        return None
    best = max(valid, key=lambda s: s["val_r2"])
    if rule == "r2":
        return best
    near = [s for s in valid if s["val_r2"] >= best["val_r2"] - tol]
    stable = [s for s in near if s.get("growth") is not None and s["growth"] <= limit] or near
    return min(stable, key=lambda s: (s.get("n_terms") if s.get("n_terms") is not None else 10**6, -s["val_r2"]))
