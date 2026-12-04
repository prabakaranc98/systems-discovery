"""Baselines for both targets on the three systems. No LLM is involved.

Causal target  conditional Granger (F-statistic per source and target, stacked over segments so no
               lag crosses a trip boundary). Scored by AUROC against the truth graph (particles,
               grid) or the physics graph (EV: expected edges positive, forbidden edges negative).
Dynamical      SINDy: sequential thresholded least squares on a library of candidate terms,
target         fitted to finite-difference derivatives. Scored by term recovery against the true
               equations, by the graph its equations imply (O'Brien et al. 2022), and by one-step
               prediction R^2 on held-out data against a linear VAR(1).
EV physics     charge counting (capacity), V = OCV(SOC) - R I (resistance), and power demand from
               motion and auxiliary loads, each fitted on search trips and tested on held-out trips.
"""
from __future__ import annotations

import itertools

import numpy as np

from ..metrics import auroc


# ------------------------------------------------------------------ causal target

def _lags(seg: np.ndarray, L: int) -> tuple[np.ndarray, np.ndarray]:
    T = len(seg)
    return np.concatenate([seg[L - l: T - l] for l in range(1, L + 1)], axis=1), seg[L:]


def granger(segments: list[np.ndarray], max_lag: int) -> np.ndarray:
    """S[i, j]: F-statistic for 'the past of i improves the prediction of j given every other past'."""
    Z, Y = zip(*(_lags(s, max_lag) for s in segments if len(s) > max_lag + 5))
    Z, Y = np.vstack(Z), np.vstack(Y)
    n, m = Y.shape[1], len(Y)
    A = np.column_stack([np.ones(m), Z])
    dof = m - A.shape[1]
    S = np.zeros((n, n))
    for j in range(n):
        beta, *_ = np.linalg.lstsq(A, Y[:, j], rcond=None)
        full = float(np.sum((Y[:, j] - A @ beta) ** 2))
        for i in range(n):
            if i != j:
                keep = [0] + [1 + c for c in range(Z.shape[1]) if c % n != i]
                b2, *_ = np.linalg.lstsq(A[:, keep], Y[:, j], rcond=None)
                red = float(np.sum((Y[:, j] - A[:, keep] @ b2) ** 2))
                S[i, j] = ((red - full) / max_lag) / (full / dof)
    return S


def graph_auroc(S: np.ndarray, truth: np.ndarray, labeled: np.ndarray | None = None) -> float:
    """AUROC over off-diagonal pairs (or only over `labeled` pairs, for partial truth)."""
    mask = ~np.eye(len(S), dtype=bool) if labeled is None else labeled
    return auroc(S[mask], truth[mask])


def top_edges(S: np.ndarray, names: list[str], k: int) -> list[tuple[str, str, float]]:
    off = [(S[i, j], i, j) for i in range(len(S)) for j in range(len(S)) if i != j]
    return [(names[i], names[j], round(float(s), 1)) for s, i, j in sorted(off, reverse=True)[:k]]


# ------------------------------------------------------------------ dynamical target

def derivatives(segments: list[np.ndarray], dt: float) -> tuple[np.ndarray, np.ndarray]:
    """States at t and forward differences (x[t+1] - x[t]) / dt, stacked over segments."""
    Xs, dXs = [], []
    for s in segments:
        Xs.append(s[:-1])
        dXs.append((s[1:] - s[:-1]) / dt)
    return np.vstack(Xs), np.vstack(dXs)


def poly_library(X: np.ndarray, names: list[str], degree: int = 3) -> tuple[np.ndarray, list[str]]:
    cols, labels = [np.ones(len(X))], ["1"]
    for d in range(1, degree + 1):
        for combo in itertools.combinations_with_replacement(range(X.shape[1]), d):
            cols.append(np.prod(X[:, combo], axis=1))
            parts = {}
            for c in combo:
                parts[names[c]] = parts.get(names[c], 0) + 1
            labels.append("*".join(f"{v}^{p}" if p > 1 else v for v, p in parts.items()))
    return np.column_stack(cols), labels


def trig_library(X: np.ndarray, names: list[str], angles: list[str]) -> tuple[np.ndarray, list[str]]:
    """Constant, linear terms, and sin of every angle and of every pairwise difference, one ordering
    per pair (sin(b - a) = -sin(a - b), so both would be the same column)."""
    idx = {v: i for i, v in enumerate(names)}
    cols, labels = [np.ones(len(X))] + [X[:, i] for i in range(X.shape[1])], ["1"] + list(names)
    for a in angles:
        cols.append(np.sin(X[:, idx[a]]))
        labels.append(f"sin({a} - 0)")
    for a, b in itertools.combinations(angles, 2):
        cols.append(np.sin(X[:, idx[a]] - X[:, idx[b]]))
        labels.append(f"sin({a} - {b})")
    return np.column_stack(cols), labels


def stlsq(Theta: np.ndarray, dX: np.ndarray, threshold: float, iters: int = 10) -> np.ndarray:
    """Sequential thresholded least squares (Brunton et al. 2016), on unit-scaled library columns."""
    scale = np.linalg.norm(Theta, axis=0) / np.sqrt(len(Theta))
    scale[scale == 0] = 1.0
    Th = Theta / scale
    Xi = np.linalg.lstsq(Th, dX, rcond=None)[0]
    for _ in range(iters):
        small = np.abs(Xi * scale[:, None]) < threshold  # threshold on coefficients in original units
        Xi[small] = 0.0
        for k in range(dX.shape[1]):
            big = ~small[:, k]
            if big.any():
                Xi[big, k] = np.linalg.lstsq(Th[:, big], dX[:, k], rcond=None)[0]
    return Xi / scale[:, None]


def term_recovery(Xi: np.ndarray, labels: list[str], names: list[str], truth: dict[str, dict[str, float]]) -> dict:
    """Precision and recall of the nonzero terms, and the median relative error of true coefficients."""
    canon = lambda s: s.replace("sin(", "sin(").replace(" ", "")  # noqa: E731
    found, true_set, errs = set(), set(), []
    for k, target in enumerate(names):
        tt = {canon(t): c for t, c in truth.get(target, {}).items()}
        true_set |= {(target, t) for t in tt}
        for r, lab in enumerate(labels):
            if Xi[r, k] != 0:
                found.add((target, canon(lab)))
                if canon(lab) in tt:
                    errs.append(abs(Xi[r, k] - tt[canon(lab)]) / abs(tt[canon(lab)]))
    hit = len(found & true_set)
    return {"precision": hit / max(len(found), 1), "recall": hit / max(len(true_set), 1),
            "terms_found": len(found), "terms_true": len(true_set),
            "median_rel_error": float(np.median(errs)) if errs else float("nan")}


def implied_graph(Xi: np.ndarray, labels: list[str], names: list[str]) -> np.ndarray:
    """S[i, j] = largest |coefficient| of a term containing variable i in the equation of j."""
    S = np.zeros((len(names), len(names)))
    for r, lab in enumerate(labels):
        for i, v in enumerate(names):
            if v in lab.replace("*", " ").replace("^", " ").replace("(", " ").replace(")", " ").replace("-", " ").split():
                S[i] = np.maximum(S[i], np.abs(Xi[r]))
    return S


def r2(y: np.ndarray, yhat: np.ndarray) -> float:
    return float(1 - np.sum((y - yhat) ** 2) / np.sum((y - y.mean(axis=0)) ** 2))


def one_step(segments: list[np.ndarray], predict) -> float:
    """R^2 of predicting the change x[t+1] - x[t] on held-out segments (persistence scores 0)."""
    ys, ps = [], []
    for s in segments:
        ys.append(s[1:] - s[:-1])
        ps.append(predict(s[:-1]) - s[:-1])
    return r2(np.vstack(ys), np.vstack(ps))


def var1(segments: list[np.ndarray]):
    X = np.vstack([s[:-1] for s in segments])
    Y = np.vstack([s[1:] for s in segments])
    A1 = np.column_stack([np.ones(len(X)), X])
    B = np.linalg.lstsq(A1, Y, rcond=None)[0]
    return lambda Z: np.column_stack([np.ones(len(Z)), Z]) @ B


# ------------------------------------------------------------------ EV physics

def ev_physics(df, search: set, held: set) -> dict:
    """Charge counting, voltage model and power demand, fitted on search trips, tested on held-out."""
    import pandas as pd
    key = list(zip(df.veh, df.trip))
    s_mask = np.array([k in search for k in key])
    h_mask = np.array([k in held for k in key])
    out = {}
    # charge counting over 60 s windows: dSOC = c * sum(I) (SOC is reported in coarse steps)
    win = []
    for (veh, trip), g in df.groupby(["veh", "trip"]):
        b = g.t_s // 60
        agg = g.groupby(b).agg(soc0=("soc_pct", "first"), soc1=("soc_pct", "last"), q=("current_a", "sum"), n=("t_s", "size"))
        agg = agg[agg.n >= 55]
        agg["dsoc"], agg["veh"], agg["trip"] = agg.soc1 - agg.soc0, veh, trip
        win.append(agg)
    w = pd.concat(win)
    ws = w[[k in search for k in zip(w.veh, w.trip)]]
    wh = w[[k in held for k in zip(w.veh, w.trip)]]
    c = float(np.sum(ws.q * ws.dsoc) / np.sum(ws.q ** 2))
    out["charge_counting"] = {"capacity_ah": 100 / (3600 * c) if c > 0 else float("nan"),
                              "r2_heldout": r2(wh.dsoc.to_numpy(), c * wh.q.to_numpy())}
    # voltage: V = a + b * SOC + R * I  (R: internal resistance, ohms; I negative = discharge)
    Xv = lambda d: np.column_stack([np.ones(len(d)), d.soc_pct, d.current_a])  # noqa: E731
    bv = np.linalg.lstsq(Xv(df[s_mask]), df.voltage_v[s_mask], rcond=None)[0]
    out["voltage"] = {"resistance_ohm": float(bv[2]), "volts_per_soc_pct": float(bv[1]),
                      "r2_heldout": r2(df.voltage_v[h_mask].to_numpy(), Xv(df[h_mask]) @ bv)}
    # power demand: P = m v a + c_r v + c_a v^3 + heater + ac   (kW, sign: discharge negative)
    v = df.speed_kmh / 3.6
    Xp = np.column_stack([np.ones(len(df)), v * df.accel_ms2, v, v ** 3, df.heater_w / 1000, df.ac_w / 1000])
    bp = np.linalg.lstsq(Xp[s_mask], df.power_kw[s_mask], rcond=None)[0]
    out["power"] = {"coef": dict(zip(["1", "v*a", "v", "v^3", "heater_kw", "ac_kw"], np.round(bp, 4).tolist())),
                    "r2_heldout": r2(df.power_kw[h_mask].to_numpy(), Xp[h_mask] @ bp)}
    return out
