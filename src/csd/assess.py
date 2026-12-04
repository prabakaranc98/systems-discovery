"""Assess a loop run on four dimensions, then a verdict: results/assessments/<run_id>.{md,json}.

  Accuracy        held-out AUROC with 95% bootstrap intervals; paired best − seed; edge errors
  Theory          identifiability of each system from its definition; the seed's ceiling on long
                  series (finite-sample gap vs assumption gap); consistency, sign invariance and
                  null robustness of each program (properties.py)
  Verifiability   stability across halves; truth-free predictive check, and whether it tracks errors
  Explainability  lag and sign of found edges; for agent runs, how often an edit's stated prediction
                  about which systems it improves came true
Evidence for each claim: checks, controls, traces and figures, linked.
"""
from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

import numpy as np

from .config import Experiment
from .evaluate import EvalResult, evaluate_code
from .motifs import Motif
from .properties import measure
from .tasks import make_tasks


def bootstrap(values, n_boot: int = 4000, seed: int = 0) -> tuple[float, float, float]:
    """Mean and 95% percentile-bootstrap interval."""
    v = np.asarray(values, dtype=float)
    means = v[np.random.default_rng(seed).integers(0, len(v), (n_boot, len(v)))].mean(axis=1)
    return float(v.mean()), float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def confounded_pairs(m: Motif) -> list[tuple[str, str]]:
    """Observed pairs that share a hidden parent."""
    pairs = []
    for h in m.hidden:
        kids = sorted({e.dst for e in m.edges if e.src == h and e.dst not in m.hidden})
        pairs += [(a, b) for i, a in enumerate(kids) for b in kids[i + 1:]]
    return pairs


def identifiability(m: Motif) -> tuple[bool, str]:
    pairs = confounded_pairs(m)
    if pairs:
        names = ", ".join(f"{a}–{b}" for a, b in pairs)
        return False, (f"Not identifiable for methods that assume no hidden confounders: {names} share a hidden cause, "
                       "so their lagged dependence survives conditioning on every observed past. More data does not remove it.")
    return True, ("Identifiable: all causes are observed and effects are lagged, so conditioning on the observed pasts "
                  "recovers the summary graph (conditional Granger is consistent as T grows, for linear stationary systems).")


def _paired(a: EvalResult, b: EvalResult, motif: str | None = None) -> list[float]:
    ka = {(t["motif"], t["seed"]): t["auroc"] for t in a.per_task}
    return [t["auroc"] - ka[(t["motif"], t["seed"])] for t in b.per_task
            if (motif is None or t["motif"] == motif) and (t["motif"], t["seed"]) in ka]


def _errors(r: EvalResult, motif: str | None = None) -> float:
    v = [t["errors_at_k"] for t in r.per_task if motif is None or t["motif"] == motif]
    return float(np.mean(v)) if v else float("nan")


def prediction_accuracy(run_dir: Path) -> dict:
    """Share of an edit's stated predictions ('improves X', 'worsens Y') that came true on search tasks."""
    rows = [json.loads(x) for x in (run_dir / "archive.jsonl").read_text().splitlines() if x.strip()]
    checks = [c for r in rows for c in r.get("prediction_check", [])]
    return {"claims": len(checks), "correct": sum(c["correct"] for c in checks),
            "accuracy": float(np.mean([c["correct"] for c in checks])) if checks else float("nan")}


def compute(exp: Experiment, record: dict, run_dir: Path, t_long: int = 2000) -> dict:
    best_id = record["best"]["id"]
    seed_code = (run_dir / "programs" / "p000.py").read_text()
    best_code = (run_dir / "programs" / f"p{best_id:03d}.py").read_text()
    heldout = make_tasks(exp, "heldout")
    rs, rb = evaluate_code(seed_code, heldout, exp), evaluate_code(best_code, heldout, exp)
    long = replace(exp, data=replace(exp.data, T=t_long), eval=replace(exp.eval, timeout_s=900))
    cs = evaluate_code(seed_code, make_tasks(long, "heldout"), long)
    motifs = [m.name for m in exp.motifs]
    ident = {m.name: identifiability(m) for m in exp.motifs}
    diff = bootstrap(_paired(rs, rb))
    tuned_path = exp.loop.seed_program.parent / f"granger_tuned_{exp.name}.py"
    rt = evaluate_code(tuned_path.read_text(), heldout, exp) if tuned_path.exists() else None
    vs_tuned = bootstrap(_paired(rt, rb)) if rt and rt.valid else None
    closable = [m for m in motifs if ident[m][0] and cs.valid]
    gap = sum(cs.per_motif[m] - rs.per_motif[m] for m in closable)
    closed = sum(rb.per_motif[m] - rs.per_motif[m] for m in closable) / gap if gap > 1e-9 else float("nan")
    return {
        "run_id": record["run_id"], "experiment": record.get("experiment"), "harness": record.get("harness", "program-edit"),
        "config": exp.name, "best_id": best_id, "n_heldout": len(heldout), "t_long": t_long, "motifs": motifs,
        "verdict": "SUPPORTED" if diff[1] > 0 else "REFUTED" if diff[2] < 0 else "INCONCLUSIVE",
        "accuracy": {"seed": bootstrap([t["auroc"] for t in rs.per_task]), "best": bootstrap([t["auroc"] for t in rb.per_task]),
                     "paired_diff": diff, "gap_closed": closed,
                     "tuned": rt.score if rt and rt.valid else None, "vs_tuned": vs_tuned,
                     "verdict_vs_tuned": None if vs_tuned is None else ("BEATS" if vs_tuned[1] > 0 else "BELOW" if vs_tuned[2] < 0 else "TIES"),
                     "per_motif": {m: {"seed": rs.per_motif[m], "best": rb.per_motif[m], "diff": bootstrap(_paired(rs, rb, m)),
                                       "errors_seed": _errors(rs, m), "errors_best": _errors(rb, m),
                                       "trap_seed": rs.trap_rate.get(m), "trap_best": rb.trap_rate.get(m)} for m in motifs},
                     "errors_seed": _errors(rs), "errors_best": _errors(rb),
                     "checks": {"seed": rs.valid, "best": rb.valid, "control_seed": rs.control_auroc, "control_best": rb.control_auroc}},
        "theory": {"identifiable": {m: ident[m][0] for m in motifs}, "why": {m: ident[m][1] for m in motifs},
                   "seed_ceiling": {m: cs.per_motif.get(m) for m in motifs} if cs.valid else {}},
        "properties": {"seed": measure(seed_code, exp), "best": measure(best_code, exp)},
        "predictions": prediction_accuracy(run_dir),
    }


def _ci(x) -> str:
    return f"{x[0]:.3f} [{x[1]:.3f}, {x[2]:.3f}]"


def _f(v, digits: int = 3) -> str:
    return "–" if v is None or (isinstance(v, float) and np.isnan(v)) else f"{v:.{digits}f}"


def render(a: dict) -> str:
    acc, th, ps, pb = a["accuracy"], a["theory"], a["properties"]["seed"], a["properties"]["best"]
    rid, b = a["run_id"], a["best_id"]
    longest = lambda p: (list(p["theory"]["consistency"].values())[-1] if p.get("ok") else None)  # noqa: E731

    def row(dim, name, key, s, bb, better):
        mark = "" if s is None or bb is None else ("**better**" if (bb - s) * better > 0.005 else "worse" if (bb - s) * better < -0.005 else "same")
        return f"| {dim} | {name} | {_f(s)} | {_f(bb)} | {key} | {mark} |"

    g = lambda p, sec, k: p[sec][k] if p.get("ok") else None  # noqa: E731
    md = [f"# Assessment: {rid}", "",
          f"Experiment {a['experiment'] or '–'} · harness `{a['harness']}` · config `{a['config']}` · best program #{b} vs seed · "
          f"{a['n_heldout']} held-out systems, never seen by the loop. Generated by `uv run csd assess`.", "",
          f"**Claim:** program #{b} discovers causal structure better than the seed on held-out systems.",
          f"**Verdict: {a['verdict']}** on accuracy (paired AUROC difference {_ci(acc['paired_diff'])}). "
          f"Gap closed on identifiable systems: {_f(acc['gap_closed'] * 100, 0)}%.",
          (f"**Against the tuned baseline** (grid-searched conditional Granger, held-out {acc['tuned']:.3f}): best − tuned "
           f"{_ci(acc['vs_tuned'])} → **{acc['verdict_vs_tuned']}**." if acc.get("vs_tuned") else "No tuned baseline for this config (`csd tune`)."), "",
          "## Scorecard", "", "| dimension | measure | seed | best | good is | best vs seed |", "|---|---|---|---|---|---|",
          row("accuracy", "held-out AUROC", "higher", acc["seed"][0], acc["best"][0], 1),
          row("accuracy", "edge errors at k (per system)", "lower", acc["errors_seed"], acc["errors_best"], -1),
          row("theory", f"consistency: AUROC on identifiable systems at T={a['t_long']}", "→ 1", longest(ps), longest(pb), 1),
          row("theory", "sign invariance (graph unchanged when a series is negated)", "1", g(ps, "theory", "sign_invariance"), g(pb, "theory", "sign_invariance"), 1),
          row("theory", "null intrusion (unrelated series enters the graph)", "lower", g(ps, "theory", "null_intrusion"), g(pb, "theory", "null_intrusion"), -1),
          row("theory", "null robustness (graph unchanged by the unrelated series)", "1", g(ps, "theory", "null_keeps_graph"), g(pb, "theory", "null_keeps_graph"), 1),
          row("verifiability", "stability (Jaccard, first vs second half)", "higher", g(ps, "verifiability", "stability"), g(pb, "verifiability", "stability"), 1),
          row("verifiability", "predictive regret vs the true graph", "lower", g(ps, "verifiability", "predictive_regret_vs_truth"), g(pb, "verifiability", "predictive_regret_vs_truth"), -1),
          row("verifiability", "truth-free check tracks errors (Spearman)", "higher", g(ps, "verifiability", "truth_free_check_tracks_errors"), g(pb, "verifiability", "truth_free_check_tracks_errors"), 1),
          row("explainability", "lag of found edges correct", "higher", g(ps, "explainability", "lag_accuracy"), g(pb, "explainability", "lag_accuracy"), 1),
          row("explainability", "sign of found edges correct", "higher", g(ps, "explainability", "sign_accuracy"), g(pb, "explainability", "sign_accuracy"), 1),
          "", f"Edit predictions that came true (agent harness): {a['predictions']['correct']}/{a['predictions']['claims']} "
          f"({_f(a['predictions']['accuracy'])})." if a["predictions"]["claims"] else "Edit predictions: not recorded by this harness.",
          "Only accuracy carries an interval; the other rows are point estimates on the same held-out systems.", "",
          "## 1. Accuracy, with uncertainty", "",
          "| | held-out AUROC, mean [95% interval] |", "|---|---|",
          f"| seed | {_ci(acc['seed'])} |", f"| best #{b} | {_ci(acc['best'])} |", f"| best − seed, paired | {_ci(acc['paired_diff'])} |", "",
          "| system | seed | best | paired difference [95%] | edge errors, seed → best | trap rate, seed → best |", "|---|---|---|---|---|---|"]
    for m in a["motifs"]:
        pm = acc["per_motif"][m]
        md.append(f"| {m} | {pm['seed']:.3f} | {pm['best']:.3f} | {_ci(pm['diff'])} | {pm['errors_seed']:.2f} → {pm['errors_best']:.2f} | "
                  f"{_f(pm['trap_seed'], 2)} → {_f(pm['trap_best'], 2)} |")
    md += ["", "## 2. Theory: identifiability and assumptions", "",
           f"| system | identifiable? | seed at T={a['t_long']} (ceiling) | best at T=config | seed at T=config | finite-sample gap | gap from the seed's assumptions |",
           "|---|---|---|---|---|---|---|"]
    for m in a["motifs"]:
        c = th["seed_ceiling"].get(m)
        s0, b0 = acc["per_motif"][m]["seed"], acc["per_motif"][m]["best"]
        ok = th["identifiable"][m]
        md.append(f"| {m} | {'yes' if ok else '**no**'} | {_f(c)} | {b0:.3f} | {s0:.3f} | {_f(c - s0 if c is not None else None)} | "
                  f"{_f((1 - c) if (c is not None and not ok) else 0.0)} |")
    if ps.get("ok") and pb.get("ok"):
        md += ["", "Consistency (AUROC on identifiable systems as series lengthen): "
               f"seed {ps['theory']['consistency']}, best {pb['theory']['consistency']}."]
    md += [""] + [f"- **{m}:** {th['why'][m]}" for m in a["motifs"]]
    md += ["", "## 3. Evidence", "",
           f"- Hard checks on held-out: seed {'passed' if acc['checks']['seed'] else 'FAILED'}, best {'passed' if acc['checks']['best'] else 'FAILED'}. "
           f"Control AUROC on time-shuffled series: seed {acc['checks']['control_seed']:.2f}, best {acc['checks']['control_best']:.2f} (chance 0.5).",
           f"- Episode by episode, including the hypothesis tree: [trace](../traces/{rid}.md). "
           f"Discovered graphs along the improvement path: [figure](../figures/{rid}-graphs.svg).",
           "- Property definitions: `src/csd/properties.py`. k = number of true edges.", "",
           "## Reading", "",
           "- A finite-sample gap can be closed by better estimation under the same assumptions; that is what search can improve.",
           "- A gap from the seed's assumptions needs other assumptions, other outputs (a method that can say 'confounded'), or interventions.",
           "- The truth-free check matters for real data, where no truth exists: if it does not track errors here, it cannot verify discoveries there yet.",
           "- The verdict uses held-out systems only. The search score that selected the best program is not evidence."]
    return "\n".join(md) + "\n"


def write_assessment(exp: Experiment, record: dict, run_dir: Path, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    a = compute(exp, record, run_dir)
    (out_dir / f"{record['run_id']}.json").write_text(json.dumps(a, indent=1, default=float))
    path = out_dir / f"{record['run_id']}.md"
    path.write_text(render(a))
    return path
