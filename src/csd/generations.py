"""Generations of the meta-loop: lineage, what the analyst changed, and scores on training and held-out systems.

gen-0 is C005 (gpt-6-luna, protocol 0.4, the hand-written prompt). gen-k (k >= 1) is the campaign whose config sets
`generation = k`; its prompt was written by the analyst from gen-(k-1)'s evidence (results/generations/gen-k/).
Writes results/GENERATIONS.md and results/figures/generations.svg.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from matplotlib.ticker import MaxNLocator  # noqa: E402

from . import plotstyle as ps  # noqa: E402
from .dashboard import end_labels, head, head_height, label_room  # noqa: E402
from .meta import HELD_OUT, TRAINING  # noqa: E402

GEN0 = "c005-v04-luna"


def _campaigns(root: Path) -> dict[int, str]:
    out = {0: GEN0} if (root / "results" / "campaigns" / f"{GEN0}.json").exists() else {}
    for f in (root / "results" / "campaigns").glob("*.json"):
        g = json.loads(f.read_text())["campaign"].get("generation")
        if g is not None:
            out[int(g)] = f.stem
    return dict(sorted(out.items()))


def _metrics(root: Path, campaign: str) -> dict:
    rec = json.loads((root / "results" / "campaigns" / f"{campaign}.json").read_text())
    imp_f = root / "results" / "studies" / "implications.json"
    imp = {r["run_id"]: r for r in json.loads(imp_f.read_text())} if imp_f.exists() else {}
    m = {"cost": 0.0, "sup": [0, 0], "ref": [0, 0], "auroc_train": [], "auroc_held": [], "causal": [], "lead6": [],
         "hyps": [], "roots": [], "depth": [], "checks": [], "ep2_builds": [], "refusals": [], "subs": []}
    for r in rec["rows"]:
        if r.get("error"):
            continue
        m["cost"] += r.get("spent_usd") or 0
        s = json.loads((root / "runs" / r["run_id"] / "summary.json").read_text())
        a_f = root / "results" / "studies" / f"{r['run_id']}.audit.json"
        rs = (json.loads(a_f.read_text()).get("reasoning") or {}) if a_f.exists() else {}
        if r["system"] in TRAINING:
            m["sup"][0] += rs.get("supported_claims_correct") or 0
            m["sup"][1] += rs.get("supported_claims") or 0
            m["ref"][0] += rs.get("refuted_claims_correct") or 0
            m["ref"][1] += rs.get("refuted_claims") or 0
            if r.get("graph_auroc") is not None:
                m["auroc_train"].append(r["graph_auroc"])
            mi = imp.get(r["run_id"])
            if mi:
                ch = next((x for x in mi["submissions"] if x["id"] == mi["chosen"]), None)
                v = None if ch is None else ch.get("ko_corr" if r["system"] == "biology" else "h10_push3sd")
                if v is not None:
                    m["causal"].append(max(v, -1.0))
        else:
            if r.get("graph_auroc") is not None:
                m["auroc_held"].append(r["graph_auroc"])
            if r.get("nino34_lead6_corr") is not None:
                m["lead6"].append(r["nino34_lead6_corr"])
        m["refusals"].append(len(s.get("refusals") or []))
        m["subs"].append(len(s["submissions"]))
        H = [e for e in s["lab"] if e["kind"] == "hypothesis"]
        depth = {}
        for h in H:
            depth[h["id"]] = depth.get(h.get("parent"), -1) + 1 if h.get("parent") in depth else 0
        ids1 = {h["id"] for h in H if h["episode"] == 1}
        m["hyps"].append(len(H))
        m["roots"].append(sum(1 for h in H if not h.get("parent")))
        m["depth"].append(max(depth.values(), default=0))
        m["ep2_builds"].append(sum(1 for h in H if h["episode"] == 2 and h.get("parent") in ids1))
        tr = root / "runs" / r["run_id"] / "trace.jsonl"
        if tr.exists():
            m["checks"].append(sum(1 for x in tr.read_text().splitlines() if '"tool": "check"' in x))
    mean = lambda v: float(np.mean(v)) if v else None  # noqa: E731
    return {"campaign": campaign, "discovery $": round(m["cost"], 3),
            "supported true": m["sup"][0] / m["sup"][1] if m["sup"][1] else None, "supported n": m["sup"][1],
            "refuted false": m["ref"][0] / m["ref"][1] if m["ref"][1] else None, "refuted n": m["ref"][1],
            "AUROC train": mean(m["auroc_train"]), "causal train": mean(m["causal"]),
            "AUROC held-out": mean(m["auroc_held"]), "Niño lead-6": mean(m["lead6"]),
            "hypotheses": mean(m["hyps"]), "roots": mean(m["roots"]), "max depth": mean(m["depth"]),
            "ep2 builds": mean(m["ep2_builds"]), "check calls": mean(m["checks"]),
            "refusals": mean(m["refusals"]), "submissions": mean(m["subs"])}


MEASURE = {"supported claims true": "supported true", "refuted claims false": "refuted false", "graph AUROC, training": "AUROC train",
           "causal check, training": "causal train", "roots per study": "roots", "hypotheses per study": "hypotheses",
           "refusals per study": "refusals", "submissions per study": "submissions"}


def score_predictions(root: Path, rows: dict) -> list[dict]:
    """Each analyst change that names a measure and a direction, scored on its generation against the parent it edited."""
    out = []
    for g in rows:
        a_f = root / "results" / "generations" / f"gen-{g}" / "analysis.json"
        if not a_f.exists():
            continue
        a = json.loads(a_f.read_text())
        parent = a.get("parent_generation", g - 1)
        if parent not in rows:
            continue
        for c in (a.get("proposal") or {}).get("changes", []):
            key = MEASURE.get(c.get("metric", ""))
            applied = c.get("kind") == "prompt" and not a.get("prompt_problems")
            if not key:
                continue
            if not applied:  # rule, tool and budget changes wait for approval: nothing to score yet
                out.append({"generation": g, "parent": parent, "kind": c.get("kind"), "change": c.get("change", "")[:120],
                            "metric": c["metric"], "direction": c.get("direction"), "before": None, "after": None,
                            "outcome": "not applied (needs approval)"})
                continue
            before, after = rows[parent].get(key), rows[g].get(key)
            if before is None or after is None:
                continue
            delta = after - before
            tol = 0.02 if key in ("supported true", "refuted false", "AUROC train", "causal train") else 0.2
            outcome = "no change" if abs(delta) <= tol else ("held" if (delta > 0) == (c.get("direction") == "up") else "failed")
            out.append({"generation": g, "parent": parent, "kind": c.get("kind"), "change": c.get("change", "")[:120],
                        "metric": c["metric"], "direction": c.get("direction"), "before": round(before, 3), "after": round(after, 3),
                        "outcome": outcome})
    (root / "results" / "generations" / "predictions_auto.json").write_text(json.dumps(out, indent=1))
    return out


def build(root: Path) -> Path:
    ps.use()
    gens = _campaigns(root)
    rows = {g: _metrics(root, c) for g, c in gens.items()}
    for g in rows:
        a_f = root / "results" / "generations" / f"gen-{g}" / "analysis.json"
        a = json.loads(a_f.read_text()) if a_f.exists() else {}
        rows[g]["analyst $"] = a.get("spent_usd")
        rows[g]["changes"] = [c.get("kind") for c in (a.get("proposal") or {}).get("changes", [])]
        pf = root / ("prompts/study_structured_0.4.md" if g == 0 else f"results/generations/gen-{g}/prompt.md")
        rows[g]["prompt words"] = len(pf.read_text().split()) if pf.exists() else None
    gs = list(rows)
    title = "The meta-loop, generation by generation"
    sub = "Discovery: gpt-6-luna; analyst: gpt-6-sol. Held-out systems (green squares) were never shown to the analyst."
    fig, axes = plt.subplots(2, 2, figsize=(ps.WIDTH, 2 * 2.9 + head_height(title, sub)))
    panels = [("self-verification (training)", [("supported true", ps.INK, "o"), ("refuted false", ps.ACCENT, "s")]),
              ("graph AUROC", [("AUROC train", ps.INK, "o"), ("AUROC held-out", ps.ACCENT, "s")]),
              ("causal checks", [("causal train", ps.INK, "o"), ("Niño lead-6", ps.ACCENT, "s")]),
              ("hypothesis trees", [("hypotheses", ps.INK, "o"), ("roots", ps.PENCIL, "^"), ("max depth", ps.ACCENT, "s")])]
    for ax, (title_, series) in zip(axes.flat, panels):
        for key, color, marker in series:
            ys = [rows[g][key] for g in gs]
            ax.plot(gs, [np.nan if y is None else y for y in ys], marker=marker, color=color, lw=1.6, ms=6, label=key)
        ax.set_title(title_, fontsize=13)
        ax.set_xticks(gs, [f"gen {g}" for g in gs], fontsize=12)
        if title_ != "hypothesis trees":
            ax.set_ylim(-0.05 if title_ != "graph AUROC" else 0.3, 1.05)
        ax.yaxis.set_major_locator(MaxNLocator(4, steps=[1, 2, 2.5, 5, 10]))
    top = head(fig, title, sub)
    fig.tight_layout(rect=(0, 0, 1, top), h_pad=1.4, w_pad=1.0)
    for ax, (_, series) in zip(axes.flat, panels):  # direct labels at the last generation, once the layout is final
        label_room(ax, [k for k, _, _ in series], gs[0], gs[-1])
        end_labels(ax, [(gs[-1], rows[gs[-1]][k], k, c) for k, c, _ in series])
    fig.savefig(root / "results" / "figures" / "generations.svg")
    plt.close(fig)
    f = lambda v, n=2: "–" if v is None else (f"{v:.{n}f}" if isinstance(v, float) else str(v))  # noqa: E731
    md = ["# Generations of the meta-loop", "",
          "Generated by `uv run csd generations`. Discovery loop: gpt-6-luna under protocol 0.4, fresh playbooks, 2 replicates "
          "per system. Meta-loop: after each generation, gpt-6-sol reads the evidence pack of the **training** systems "
          f"({', '.join(TRAINING)}) and rewrites the agent's prompt; **held-out** systems ({', '.join(HELD_OUT)}) judge each "
          "generation and are never shown to the analyst. What each generation chases: [docs/DISCOVERY.md](../docs/DISCOVERY.md).", "",
          "![generations](figures/generations.svg)", "",
          "| gen | campaign | analyst feedback | changes proposed | supported true (train) | refuted false (train) | AUROC train | "
          "causal train | AUROC held-out | Niño lead-6 | hypotheses · roots · depth | ep2 builds | check calls | prompt words | $ discovery + analyst |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for g, r in rows.items():
        fb = f"[gen-{g}](generations/gen-{g}/feedback.md)" if (root / "results" / "generations" / f"gen-{g}" / "feedback.md").exists() else "hand-written (0.4)"
        md.append(f"| {g} | [{r['campaign']}](campaigns/{r['campaign']}.md) | {fb} | {', '.join(r['changes']) or '–'} | "
                  f"{f(r['supported true'])} (n {r['supported n']}) | {f(r['refuted false'])} (n {r['refuted n']}) | {f(r['AUROC train'])} | "
                  f"{f(r['causal train'])} | {f(r['AUROC held-out'])} | {f(r['Niño lead-6'])} | {f(r['hypotheses'], 1)} · {f(r['roots'], 1)} · "
                  f"{f(r['max depth'], 1)} | {f(r['ep2 builds'], 1)} | {f(r['check calls'], 1)} | {r['prompt words']} | {r['discovery $']:.2f} + {f(r['analyst $'], 3)} |")
    scored = score_predictions(root, rows)
    if scored:
        md += ["", "## The analyst's predictions, scored automatically", "",
               "Each change that names a measure and a direction, on its generation against the parent it edited "
               "(tolerance: 0.02 for shares and AUROC, 0.2 for counts). Earlier generations were scored by hand: "
               "[predictions.json](generations/predictions.json).", "",
               "| gen | parent | change | measure | direction | before | after | outcome |", "|---|---|---|---|---|---|---|---|"]
        md += [f"| {x['generation']} | {x['parent']} | {x['change']} | {x['metric']} | {x['direction']} | {x['before']} | {x['after']} | "
               f"**{x['outcome']}** |" for x in scored]
    path = root / "results" / "GENERATIONS.md"
    path.write_text("\n".join(md) + "\n")
    return path
