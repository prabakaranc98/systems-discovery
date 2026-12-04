"""Testable implications of a submitted model, scored by the evaluator (docs/IDENTIFIABILITY.md, section 3).

A model can predict one step ahead well and still be wrong about what happens when the system is pushed.
These checks push it:

  interventional R² (particles, grid)
      do(x_i,t := x_i,t + one train SD) on held-out states. The true noise-free dynamics (Euler on the
      true equations) and the agent's model are rolled forward h steps from the pushed and the unpushed
      state. The responses of the *other* variables, in train-SD units, are compared:
      R² = 1 - sum (model - true)² / sum true². h = 1 gives direct effects; h = 10 adds indirect ones.
      Floored at -10: a model whose response blows up under the push (it diverges) scores -10.
  knockouts (biology, DREAM4)
      Each gene clamped at its measured knockout level from the measured wildtype, rolled to steady state.
      The predicted change of every other gene is compared with the measured knockout steady state:
      correlation, and recall: the share of measured effects (|change| > 0.1) the model reproduces with
      the right sign (|predicted| > 0.02), and precision: of the effects the model predicts, the share that
      are real and of the right sign. Recall alone rewards predicting small effects everywhere.

Both are computed for the VAR(1) reference as well, so a score has a bar.
"""
from __future__ import annotations

import re

import numpy as np

from .sandbox import run_candidate, static_check

SUBSTEPS = {"particles": 5, "grid": 5, "chain3": 10, "fhn2": 5, "lorenz3": 10}  # integration substeps per observation step

ROLLOUT = '''

def csd_rollout_(X):
    S = np.asarray(X, dtype=float)
    cols = np.asarray(CSD_CLAMP_COLS_, dtype=int)
    vals = np.asarray(CSD_CLAMP_VALS_, dtype=float)
    rows = np.arange(len(cols))[cols >= 0]  # column -1: this row is not clamped
    for _ in range(CSD_STEPS_):
        S[rows, cols[rows]] = vals[rows]
        S = np.asarray(predict(S), dtype=float)
    S[rows, cols[rows]] = vals[rows]
    return S
'''


def term_value(term: str, v: dict[str, np.ndarray]) -> np.ndarray:
    t = term.replace(" ", "")
    if t == "1":
        return np.ones_like(next(iter(v.values())))
    m = re.fullmatch(r"sin\((\w+)-(\w+)\)", t)
    if m:
        a, b = m.groups()
        return np.sin(v[a] - (0.0 if b == "0" else v[b]))
    out = np.ones_like(next(iter(v.values())))
    for f in t.split("*"):
        name, _, p = f.partition("^")
        out = out * v[name] ** (int(p) if p else 1)
    return out


def true_step(S: np.ndarray, names: list[str], terms: dict, dt: float, substeps: int) -> np.ndarray:
    S = S.copy()
    h = dt / substeps
    for _ in range(substeps):
        v = {n: S[:, i] for i, n in enumerate(names)}
        S = S + h * np.column_stack([sum(c * term_value(k, v) for k, c in terms.get(n, {}).items()) if terms.get(n)
                                     else np.zeros(len(S)) for n in names])
    return S


def model_rollout(code: str, S0: np.ndarray, steps: int, clamp_cols=None, clamp_vals=None) -> np.ndarray | None:
    if static_check(code, required="predict"):
        return None
    head = (f"\nimport numpy as np\nCSD_STEPS_ = {int(steps)}\nCSD_CLAMP_COLS_ = {list(map(int, clamp_cols or []))}\n"
            f"CSD_CLAMP_VALS_ = {list(map(float, clamp_vals or []))}\n")
    out, errors, _, fatal = run_candidate(code + head + ROLLOUT, {"s": S0}, 0, timeout=300, fn="csd_rollout_")
    if fatal or errors or "s" not in out or out["s"].shape != S0.shape or not np.all(np.isfinite(out["s"])):
        return None
    return out["s"]


def _responses(roll, S0: np.ndarray, sd: np.ndarray, push: float = 1.0) -> np.ndarray | None:
    """Batch = base states, then base + push * sd_i e_i for each i. Returns (n_vars, n_states, n_vars) responses in SD units."""
    n, d = S0.shape
    batch = np.vstack([S0] + [S0 + push * sd[i] * np.eye(d)[i] for i in range(d)])
    end = roll(batch)
    if end is None:
        return None
    base = end[:n]
    return np.stack([(end[(i + 1) * n:(i + 2) * n] - base) / sd for i in range(d)])


def _r2(model: np.ndarray, true: np.ndarray) -> float:
    d = true.shape[0]
    off = ~np.eye(d, dtype=bool)  # [i, :, j] with j != i: responses of the other variables
    m = np.concatenate([model[i][:, off[i]].ravel() for i in range(d)])
    t = np.concatenate([true[i][:, off[i]].ravel() for i in range(d)])
    with np.errstate(over="ignore", invalid="ignore"):
        r2 = float(1 - np.sum((m - t) ** 2) / np.sum(t ** 2))
    return r2 if np.isfinite(r2) and r2 > -10 else -10.0  # -10: the model diverges under the push


def interventional(code: str | None, st, horizons=(1, 10), n_states: int = 150, seed: int = 0, var1=None,
                   big_push: float = 3.0) -> dict:
    """Interventional R² of a model (code) or, with code=None, of the VAR(1) map `var1`."""
    rng = np.random.default_rng(seed)
    H = np.vstack(st.heldout)
    S0 = H[rng.choice(len(H), size=min(n_states, len(H)), replace=False)]
    sd = np.vstack(st.train).std(axis=0)
    out = {}
    for h in horizons:
        def truth(B, h=h):
            for _ in range(h):
                B = true_step(B, st.names, st.terms, st.dt, _substeps(st))
            return B

        def model(B, h=h):
            if code is not None:
                return model_rollout(code, B, h)
            for _ in range(h):
                B = var1(B)
            return B
        t, m = _responses(truth, S0, sd), _responses(model, S0, sd)
        out[f"h{h}"] = None if m is None else round(_r2(m, t), 3)
    h = max(horizons)  # a push of big_push SD: outside the small-swing regime the data mostly cover
    t, m = _responses(lambda B: _roll_truth(B, st, h), S0, sd, big_push), _responses(
        (lambda B: model_rollout(code, B, h)) if code is not None else (lambda B: _roll_var1(B, var1, h)), S0, sd, big_push)
    out[f"h{h}_push{big_push:g}sd"] = None if m is None else round(_r2(m, t), 3)
    return out


def _roll_truth(B, st, h):
    for _ in range(h):
        B = true_step(B, st.names, st.terms, st.dt, _substeps(st))
    return B


def _substeps(st) -> int:
    return SUBSTEPS.get(st.name, getattr(st, "substeps", 10))


def _roll_var1(B, var1, h):
    for _ in range(h):
        B = var1(B)
    return B


def score_run(run_dir, root) -> dict:
    """Implications for every valid submission of a study run, and the VAR(1) reference."""
    import json
    from pathlib import Path

    from .study import build
    from .systems import analysis as A
    s = json.loads((Path(run_dir) / "summary.json").read_text())
    st = build(s["system"], Path(root))
    if s["system"] != "biology" and not st.terms:  # interventions need the true equations
        return {}
    f = (lambda code, **kw: knockouts(code, st, root, **kw)) if s["system"] == "biology" else (lambda code, **kw: interventional(code, st, **kw))
    rows = []
    for sub in s["submissions"]:
        if sub.get("val_r2") is None:
            continue
        code = (Path(run_dir) / "submissions" / f"s{sub['id']:02d}" / "model.py").read_text()
        rows.append({"id": sub["id"], "val_r2": sub["val_r2"], "heldout_r2": (sub.get("truth") or {}).get("heldout_r2"),
                     "graph_auroc": (sub.get("truth") or {}).get("graph_auroc"), **f(code)})
    return {"run_id": s["run_id"], "system": s["system"], "protocol": s.get("protocol", "free"), "experiment": s.get("experiment"),
            "chosen": s.get("chosen"), "submissions": rows, "var1": f(None, var1=A.var1(st.train))}


def knockouts(code: str | None, st, root, steps: int = 60, var1=None) -> dict:
    from .systems import biology
    iv = biology.interventions(root)
    wt, ko = iv["wildtype"][0], iv["knockouts"]
    d = len(wt)
    S0 = np.repeat(wt[None, :], d + 1, axis=0)  # row d is the unclamped wildtype: the model's own baseline
    cols, vals = list(range(d)), [ko[k, k] for k in range(d)]

    def roll(B):
        if code is not None:
            return model_rollout(code, B, steps, cols + [-1], vals + [0.0])  # the wildtype row is not clamped
        B = B.copy()
        for _ in range(steps):
            B[np.arange(d), cols] = vals
            B = var1(B)
        B[np.arange(d), cols] = vals
        return B
    end = roll(S0)
    if end is None:
        return {"ko_corr": None, "ko_recall": None, "ko_precision": None}
    off = ~np.eye(d, dtype=bool)
    pred = (end[:d] - end[d])[off]
    meas = (ko - wt)[off]
    big = np.abs(meas) > 0.1
    corr = float(np.corrcoef(pred, meas)[0, 1]) if np.std(pred) > 0 else 0.0
    said = np.abs(pred) > 0.02
    hit = said & (np.sign(pred) == np.sign(meas))
    return {"ko_corr": round(corr, 3), "ko_recall": round(float(hit[big].mean()), 3) if big.any() else None,
            "ko_precision": round(float((hit & big)[said].mean()), 3) if said.any() else None, "ko_effects": int(big.sum())}


def _key(system: str) -> str:
    return "ko_corr" if system == "biology" else "h10_push3sd"


def write_report(rows: list[dict], path) -> None:
    """IMPLICATIONS.md: per run, the chosen submission's implications against VAR(1), and whether selection
    by validation R² picked the submission that is most right under intervention."""
    md = ["# Testable implications: interventions", "",
          "Generated by `uv run csd implications`. Particles and grid: interventional R² of the other variables' responses to "
          "do(x_i := x_i + push), at horizon 1 (direct), 10 (with indirect), and 10 after a 3 SD push. Biology: DREAM4 knockouts, "
          "correlation of predicted and measured changes, recall and precision of the measured effects (|change| > 0.1). "
          "See `src/csd/implications.py` and docs/IDENTIFIABILITY.md.", "",
          "| run | exp | protocol | chosen | val R² | held-out R² | implications of the chosen submission | VAR(1) | best submission under intervention | chosen is best? |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    agree = total = 0
    for r in rows:
        subs = r["submissions"]
        if not subs:
            continue
        k = _key(r["system"])
        ch = next((x for x in subs if x["id"] == r["chosen"]), subs[0])
        scored = [x for x in subs if x.get(k) is not None]
        best = max(scored, key=lambda x: x[k]) if scored else None
        fmt = lambda d: ", ".join(f"{a} {b}" for a, b in d.items() if a not in ("id", "val_r2", "heldout_r2", "graph_auroc", "ko_effects"))  # noqa: E731
        same = best is not None and (best["id"] == ch["id"] or abs(best[k] - (ch.get(k) or -9)) < 0.01)
        if len(scored) > 1:
            agree, total = agree + same, total + 1
        md.append(f"| {r['run_id']} | {r['experiment']} | {r['protocol']} | #{ch['id']} | {ch['val_r2']} | "
                  f"{'–' if ch['heldout_r2'] is None else round(ch['heldout_r2'], 3)} | {fmt(ch)} | {fmt(r['var1'])} | "
                  f"{'–' if best is None else '#' + str(best['id']) + ' ' + k + ' ' + str(best[k])} | {'yes' if same else '**no**'} |")
    md += ["", f"Selection by validation R² picked the submission that is best under intervention (within 0.01) in {agree} of {total} "
           "runs with more than one valid submission."]
    path.write_text("\n".join(md) + "\n")


TRAJECTORY = """

def csd_trajectory_(X):
    S = np.asarray(X, dtype=float)
    out = [S[0].copy()]
    for _ in range(CSD_STEPS_):
        S = np.asarray(predict(S), dtype=float)
        out.append(S[0].copy())
    return np.array(out)
"""


def model_trajectory(code: str, s0: np.ndarray, steps: int) -> np.ndarray | None:
    """Free-running simulation of a submitted model from one state: (steps + 1, n_vars), or None if it fails."""
    if static_check(code, required="predict"):
        return None
    head = f"\nimport numpy as np\nCSD_STEPS_ = {int(steps)}\n"
    out, errors, _, fatal = run_candidate(code + head + TRAJECTORY, {"s": np.asarray(s0, float)[None, :]}, 0, timeout=300,
                                          fn="csd_trajectory_")
    if fatal or errors or "s" not in out:
        return None
    return out["s"]
