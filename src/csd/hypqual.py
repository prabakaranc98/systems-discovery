"""Quality and direction of hypothesis testing, per study, from the lab notebook (free; no model calls).

Each test is a decision: a verdict on the edges its hypothesis asserts. Replayed in the order the agent made them:

  with truth (systems that have it)
    decision precision   share of decided pairs (supported or refuted edge claims) that are right
    direction            cumulative right minus wrong decisions, test by test; early against late precision
  without truth (any task)
    falsifiable          share of hypotheses with a pre-registered criterion
    out of sample        share of tests whose plan or result mentions held-out data, other recordings or a second method
    refine after failure share of refuted or inconclusive tests followed by a hypothesis that refines it (direction)
    replicated           share of tested hypotheses tested more than once
    coherence            the final graph agrees with the notebook: supported edges ranked high, refuted edges low
    coverage             pairs decided per pair available
    tests per decision   effort per decided pair

`validate()` asks which truth-free signals track the truth across all studies (rank correlation): those can judge a
setup, in the meta-loop, on tasks without truth.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np

OOS = re.compile(r"held[- ]?out|validation|leave[- ]?one|other recording|unseen|cross[- ]?recording|out[- ]of[- ]sample|second method|independent", re.I)


def _graph(root: Path, run_dir: Path, s: dict, names: list[str]):
    from .study import _graph_matrix
    if not s.get("chosen"):
        return None
    try:
        return _graph_matrix(run_dir / "submissions" / f"s{s['chosen']:02d}" / "graph.json", names)
    except Exception:  # noqa: BLE001
        return None


def study_quality(root: Path, run_dir: Path, st) -> dict | None:
    s = json.loads((run_dir / "summary.json").read_text())
    lab = s.get("lab") or []
    H = {e["id"]: e for e in lab if e["kind"] == "hypothesis"}
    T = [e for e in lab if e["kind"] == "test"]
    if not H:
        return None
    idx = {n: i for i, n in enumerate(st.names)}
    n = len(st.names)
    mask = st.labeled if st.labeled is not None else ~np.eye(n, dtype=bool)
    decided, traj, right_seq = {}, [0], []
    for t in T:
        h = H.get(t.get("hypothesis_id"), {})
        v = t.get("verdict")
        if v not in ("supported", "refuted"):
            traj.append(traj[-1])
            continue
        step = 0
        for e in h.get("about") or []:
            i, j = idx.get(e.get("source")), idx.get(e.get("target"))
            if i is None or j is None or i == j:
                continue
            claim_present = bool(e.get("present")) if v == "supported" else not bool(e.get("present"))
            decided[(i, j)] = claim_present
            if mask[i, j]:
                ok = claim_present == bool(st.truth[i, j])
                right_seq.append(ok)
                step += 1 if ok else -1
        traj.append(traj[-1] + step)
    tested = {t.get("hypothesis_id") for t in T}
    failures = [t for t in T if t.get("verdict") in ("refuted", "inconclusive")]
    refined = sum(1 for t in failures if any(h.get("parent") == t.get("hypothesis_id") for h in H.values()))
    counts = {}
    for t in T:
        counts[t.get("hypothesis_id")] = counts.get(t.get("hypothesis_id"), 0) + 1
    G = _graph(root, run_dir, s, st.names)
    coh = None
    if G is not None and decided:
        med = np.median(G[~np.eye(n, dtype=bool)])
        agree = [(G[i, j] > med) == present for (i, j), present in decided.items()]
        coh = float(np.mean(agree))
    half = len(right_seq) // 2
    out = {"run_id": s["run_id"], "system": s["system"], "protocol": s.get("protocol"), "model": s.get("model"),
           "generation": s.get("generation"), "campaign": None, "hypotheses": len(H), "tests": len(T),
           "falsifiable": float(np.mean(["threshold" in h for h in H.values()])),
           "out_of_sample": float(np.mean([bool(OOS.search(f"{H.get(t.get('hypothesis_id'), {}).get('test_plan', '')} {t.get('result', '')}"))
                                            for t in T])) if T else None,
           "refine_after_failure": refined / len(failures) if failures else None,
           "replicated": sum(1 for c in counts.values() if c > 1) / len(tested) if tested else None,
           "coherence": coh, "coverage": len(decided) / max(int((~np.eye(n, dtype=bool)).sum()), 1),
           "tests_per_decision": len(T) / len(decided) if decided else None,
           "decision_precision": float(np.mean(right_seq)) if right_seq else None,
           "net_correct": traj[-1], "trajectory": traj,
           "early_precision": float(np.mean(right_seq[:half])) if half else None,
           "late_precision": float(np.mean(right_seq[half:])) if half else None}
    t_ = s.get("submissions") or []
    ch = next((x for x in t_ if x["id"] == s.get("chosen")), None)
    out["graph_auroc"] = ((ch or {}).get("truth") or {}).get("graph_auroc")
    return out


def all_quality(root: Path) -> list[dict]:
    from .study import build
    camp = {}
    for f in (root / "results" / "campaigns").glob("*.json"):
        for r in json.loads(f.read_text()).get("rows", []):
            if r.get("run_id"):
                camp[r["run_id"]] = f.stem
    cache, rows = {}, []
    for f in sorted((root / "runs").glob("*-study-*/summary.json")):
        s = json.loads(f.read_text())
        if s.get("protocol", "free") == "free":
            continue
        try:
            st = cache.setdefault(s["system"], build(s["system"], root))
        except Exception:  # noqa: BLE001
            continue
        q = study_quality(root, f.parent, st)
        if q:
            q["campaign"] = camp.get(s["run_id"])
            rows.append(q)
    return rows


def _rank(x):
    from scipy.stats import rankdata
    return rankdata(np.asarray(x, float))  # average ranks for ties: many signals are 0 or 1 in many studies


def validate(rows: list[dict], truth_key: str) -> dict:
    """Spearman correlation of each truth-free signal with a truth measure, over studies where both exist,
    with a bootstrap interval."""
    out = {}
    rng = np.random.default_rng(0)
    for k in ("falsifiable", "out_of_sample", "refine_after_failure", "replicated", "coherence", "coverage", "tests_per_decision"):
        pairs = [(r[k], r[truth_key]) for r in rows if r.get(k) is not None and r.get(truth_key) is not None]
        if len(pairs) < 10:
            continue
        a, b = np.array(pairs).T
        if np.std(a) == 0 or np.std(b) == 0:
            out[k] = ("no variation", None, None, len(pairs))
            continue
        rho = float(np.corrcoef(_rank(a), _rank(b))[0, 1])
        bs = []
        for _ in range(1000):
            i = rng.integers(0, len(a), len(a))
            if np.std(a[i]) > 0 and np.std(b[i]) > 0:
                bs.append(np.corrcoef(_rank(a[i]), _rank(b[i]))[0, 1])
        out[k] = (rho, float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), len(pairs)) if bs else (rho, None, None, len(pairs))
    return out


def within_system(rows: list[dict], truth_key: str, k: str):
    """Spearman correlation with ranks taken within each system (removes system difficulty), bootstrap interval."""
    from scipy.stats import rankdata
    xs, ys = [], []
    for sysname in {r["system"] for r in rows}:
        g = [(r[k], r[truth_key]) for r in rows if r["system"] == sysname and r.get(k) is not None and r.get(truth_key) is not None]
        if len(g) < 5:
            continue
        a, b = np.array(g, float).T
        if np.std(a) == 0 or np.std(b) == 0:
            continue
        ra, rb = rankdata(a), rankdata(b)
        xs += list((ra - ra.mean()) / ra.std())
        ys += list((rb - rb.mean()) / rb.std())
    if len(xs) < 20:
        return None
    xs, ys = np.array(xs), np.array(ys)
    rng = np.random.default_rng(0)
    bs = [np.corrcoef(xs[i], ys[i])[0, 1] for i in (rng.integers(0, len(xs), len(xs)) for _ in range(1000))]
    return float(np.corrcoef(xs, ys)[0, 1]), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), len(xs)


GROUPS = [("0.3", lambda r: r["protocol"] == "structured" and (r["campaign"] or "").startswith("c003")),
          ("0.4", lambda r: r["protocol"] == "structured-0.4" and (r["campaign"] or "") in ("c005-v04-luna", "m002-root-sel")),
          ("meta gen-1", lambda r: r["campaign"] == "c007-gen1"), ("meta gen-2", lambda r: r["campaign"] == "c008-gen2"),
          ("meta gen-3", lambda r: r["campaign"] == "c009-gen3"), ("0.5", lambda r: r["campaign"] == "c010-v05"),
          ("claim levels", lambda r: r["campaign"] == "c011-direct"), ("Sol 0.3/0.4", lambda r: "sol" in (r["model"] or ""))]
HIDDEN = {"chain4-hidden", "common-cause"}


def build(root: Path) -> Path:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from . import plotstyle as ps
    ps.use()
    rows = all_quality(root)
    f = lambda v: "–" if v is None else f"{v:.2f}"  # noqa: E731
    keys = ["decision_precision", "coherence", "coverage", "tests_per_decision", "replicated", "out_of_sample",
            "refine_after_failure", "net_correct"]
    md = ["# How well the agent tests hypotheses, and where it is heading", "",
          "Generated by `uv run csd hypotheses` from every lab notebook (free). Each test is a decision on the edges its "
          "hypothesis asserts, replayed in the order made. Definitions: `src/csd/hypqual.py`.", "",
          "## 1. Which signals without truth track the truth", "",
          "Spearman correlation **within systems** (ranks taken inside each system, so system difficulty does not count), "
          "with 95% bootstrap intervals. A signal that tracks the truth here can judge a setup, in the meta-loop, on tasks "
          "with no truth at all.", "",
          "| truth-free signal | tracks decision precision (are its verdicts right?) | tracks graph AUROC |", "|---|---|---|"]
    for k in ("coherence", "coverage", "tests_per_decision", "replicated", "out_of_sample", "refine_after_failure"):
        cells = []
        for tk in ("decision_precision", "graph_auroc"):
            v = within_system(rows, tk, k)
            cells.append("too few" if v is None else f"{v[0]:+.2f} [{v[1]:+.2f}, {v[2]:+.2f}] (n {v[3]})")
        md.append(f"| {k.replace('_', ' ')} | {cells[0]} | {cells[1]} |")
    md += ["", "## 2. By setup", "", "Means over studies; fully observed and hidden-variable systems apart.", "",
           "| setup | systems | studies | " + " | ".join(k.replace("_", " ") for k in keys) + " |", "|---|---|---|" + "---|" * len(keys)]
    for name, pred in GROUPS:
        for label, sysset in (("observed", lambda s: s not in HIDDEN), ("hidden", lambda s: s in HIDDEN)):
            g = [r for r in rows if pred(r) and sysset(r["system"])]
            if not g:
                continue
            cells = [f(float(np.mean(v))) if (v := [r[k] for r in g if r.get(k) is not None]) else "–" for k in keys]
            md.append(f"| {name} | {label} | {len(g)} | " + " | ".join(cells) + " |")
    pairs = [(r["early_precision"], r["late_precision"]) for r in rows if r["early_precision"] is not None and r["late_precision"] is not None]
    e, l = np.array(pairs).T
    md += ["", "## 3. Direction within a study", "",
           f"Decision precision in the first half of a study's tests against the second half (n = {len(pairs)}): "
           f"{e.mean():.2f} → {l.mean():.2f}; later better in {int((l > e + 1e-9).sum())}, worse in {int((l < e - 1e-9).sum())}, "
           f"unchanged in {int((np.abs(l - e) <= 1e-9).sum())}. The agent does not get more accurate as a study goes on.", "",
           "![direction](figures/hypothesis_direction.svg)", ""]
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.6), sharey=True)
    colors = [ps.INK, ps.PENCIL, ps.ACCENT, "#7fa274", ps.REST, ps.LABEL, ps.TITLE, "#9a5b3c"]
    for ax, (title, sysset) in zip(axes, (("fully observed systems", lambda s: s not in HIDDEN), ("hidden-variable systems", lambda s: s in HIDDEN))):
        for (name, pred), c in zip(GROUPS, colors):
            g = [r["trajectory"] for r in rows if pred(r) and sysset(r["system"]) and len(r["trajectory"]) > 1]
            if len(g) < 2:
                continue
            L = 16
            M = np.array([(t + [t[-1]] * L)[:L] for t in g], float)
            ax.plot(range(L), M.mean(axis=0), color=c, lw=1.2, label=f"{name} ({len(g)})")
        ax.axhline(0, color=ps.RULE, lw=0.8)
        ax.set_title(title, fontsize=9)
        ax.set_xlabel("tests so far, in the order made")
        ax.legend(fontsize=6.5, ncol=2)
    axes[0].set_ylabel("right minus wrong decisions (cumulative)")
    fig.suptitle("Direction of hypothesis testing: does each test add right decisions or wrong ones? (mean per setup)",
                 x=0.01, ha="left", color=ps.TITLE, fontsize=9.5, fontweight="semibold")
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    fig.savefig(root / "results" / "figures" / "hypothesis_direction.svg")
    plt.close(fig)
    md += ["## 4. Reading", "",
           "- **Coherence is the best truth-free sign of good testing:** when the final graph agrees with the agent's own "
           "verdicts, those verdicts are more often right. It can be computed on any task, and given to the agent itself.",
           "- **Breadth trades against accuracy:** studies that decide more pairs decide them less accurately.",
           "- **Replication goes with better graphs.** Out-of-sample testing and refining after a failure do not track the truth "
           "on their own.",
           "- **Every proxy is weak to moderate (at most about 0.35).** The meta-loop uses them as diagnostics and as a "
           "composite, never as a single target (Goodhart), and checks them again on held-out systems.", ""]
    path = root / "results" / "HYPOTHESES.md"
    path.write_text("\n".join(md))
    (root / "results" / "studies" / "hypothesis_quality.json").write_text(json.dumps(rows, indent=1, default=float))
    return path
