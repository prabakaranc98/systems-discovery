"""The study dashboard: how well discovery works, from the run records only (no LLM, no new runs).

  outcomes       held-out R², graph AUROC, equation-term precision; per system and protocol; against VAR(1) and Granger
  implications   validation R² (what the agent sees) against interventional correctness (what it should get right)
  reasoning      reproducibility, pre-registration, alternatives named, supported claims that are true
  evolution      graph AUROC and validation R² across each run's submissions, in order

Figures are SVG in the house style (plotstyle). `results/DASHBOARD.md` embeds them with what each shows.
These are diagnostics, not targets: a number here becomes a goal only through an experiment card.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from . import plotstyle as ps  # noqa: E402

SYSTEMS = ["particles", "grid", "ev", "biology", "climate"]
PROTOCOLS = ["free", "structured-0.2", "structured", "structured-0.4"]
LABEL = {"free": "free (0.1)", "structured-0.2": "lab notebook (0.2)", "structured": "reasoning checks (0.3)",
         "structured-0.4": "self-referential (0.4)"}
STYLE = {"free": dict(marker="o", mfc="white", mec=ps.REST, color=ps.REST),
         "structured-0.2": dict(marker="o", mfc="white", mec=ps.PENCIL, color=ps.PENCIL),
         "structured": dict(marker="o", mfc=ps.INK, mec=ps.INK, color=ps.INK),
         "structured-0.4": dict(marker="s", mfc=ps.ACCENT, mec=ps.ACCENT, color=ps.ACCENT)}


def load(root: Path) -> tuple[list[dict], dict, dict]:
    runs = []
    for d in sorted((root / "runs").glob("*-study-*")):
        f = d / "summary.json"
        if not f.exists():
            continue
        s = json.loads(f.read_text())
        a = root / "results" / "studies" / f"{s['run_id']}.audit.json"
        s["audit"] = json.loads(a.read_text()) if a.exists() else {}
        s["protocol"] = s.get("protocol", "free")
        if s["protocol"] == "structured" and str(s.get("harness_version", "")).startswith("0.2"):
            s["protocol"] = "structured-0.2"  # E006 ran 0.2 when it was still called "structured"
        runs.append(s)
    imp_f = root / "results" / "studies" / "implications.json"
    imp = {r["run_id"]: r for r in json.loads(imp_f.read_text())} if imp_f.exists() else {}
    base = {}
    for c in sorted((root / "results" / "campaigns").glob("*.json")):
        base.update(json.loads(c.read_text()).get("baselines", {}))
    return runs, imp, base


def _span(ax, width: float = 0.1) -> None:
    """At least `width` of y-range, so differences in the fourth decimal do not look like effects."""
    lo, hi = ax.get_ylim()
    if hi - lo < width:
        mid = (lo + hi) / 2
        ax.set_ylim(mid - width / 2, mid + width / 2)


def _auroc_axis(ax) -> None:
    ax.set_ylim(0.3, 1.03)
    ax.axhline(0.5, color=ps.RULE, lw=0.8, zorder=0)
    ax.annotate("chance", (0, 0.5), xycoords=("axes fraction", "data"), xytext=(2, 2), textcoords="offset points",
                fontsize=7, color=ps.REST)


def _chosen(s):
    return next((x for x in s["submissions"] if x["id"] == s.get("chosen")), None)


def _strip(ax, runs, value, ref=None, ref_label=None):
    """Dots per protocol (x), one per run; an optional reference line, labeled directly."""
    for k, p in enumerate(PROTOCOLS):
        ys = [v for s in runs if s["protocol"] == p and (v := value(s)) is not None]
        ax.plot([k + (j - (len(ys) - 1) / 2) * 0.08 for j in range(len(ys))], ys, ls="none", ms=4.5, **STYLE[p])
    if ref is not None:
        ax.axhline(ref, color=ps.PENCIL, lw=0.7, ls=(0, (3, 2)))
        ax.annotate(ref_label, (2.45, ref), xytext=(2, 0), textcoords="offset points", va="center",
                    fontsize=7.5, color=ps.PENCIL, annotation_clip=False)
    ax.set_xlim(-0.5, 2.5)
    ax.set_xticks(range(3), ["0.1", "0.2", "0.3"])


def outcomes(runs, base, out: Path) -> Path:
    rows = [("held-out R²", lambda s: (_chosen(s) or {}).get("truth", {}).get("heldout_r2"), "var1_heldout_r2", "VAR(1)"),
            ("graph AUROC", lambda s: (_chosen(s) or {}).get("truth", {}).get("graph_auroc"), "granger_auroc", "Granger"),
            ("term precision", lambda s: ((_chosen(s) or {}).get("truth", {}).get("terms") or {}).get("precision"), None, None)]
    fig, axes = plt.subplots(3, 5, figsize=(11, 6.2), sharex=True)
    for r, (name, fn, bkey, blabel) in enumerate(rows):
        for c, sysname in enumerate(SYSTEMS):
            ax = axes[r, c]
            rs = [s for s in runs if s["system"] == sysname]
            ref = base.get(sysname, {}).get(bkey) if bkey else None
            if name == "term precision" and sysname not in ("particles", "grid"):
                ax.axis("off")
                ax.text(0.5, 0.5, "no true\nequations", ha="center", va="center", color=ps.REST, fontsize=8, transform=ax.transAxes)
                continue
            _strip(ax, rs, fn, ref if ref is None or ref > -1 else None, blabel)
            if name == "graph AUROC":
                _auroc_axis(ax)
            elif name == "term precision":
                ax.set_ylim(0, 1.03)
            else:
                _span(ax, 0.1)
            if r == 0:
                ax.set_title(sysname)
            if c == 0:
                ax.set_ylabel(name)
    axes[2, 0].set_xlabel("harness version")
    handles = [plt.Line2D([], [], ls="none", ms=5, **STYLE[p], label=LABEL[p]) for p in PROTOCOLS]
    fig.legend(handles=handles, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.03))
    fig.suptitle("What the chosen submission recovers, per run (dashed: baseline on the same held-out data)", x=0.01, ha="left",
                 y=1.08, color=ps.TITLE, fontsize=10.5, fontweight="semibold")
    fig.tight_layout()
    p = out / "dash_outcomes.svg"
    fig.savefig(p)
    plt.close(fig)
    return p


def implications(imp, out: Path) -> Path | None:
    if not imp:
        return None
    spec = [("particles", "h10_push3sd", "interventional R² (3 SD push, 10 steps)"),
            ("grid", "h10_push3sd", "interventional R² (3 SD push, 10 steps)"),
            ("biology", "ko_corr", "knockout correlation (DREAM4)")]
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.3))
    for ax, (sysname, key, ylab) in zip(axes, spec):
        rs = [r for r in imp.values() if r["system"] == sysname]
        for r in rs:
            xs = [x["val_r2"] for x in r["submissions"] if x.get(key) is not None]
            ys = [x[key] for x in r["submissions"] if x.get(key) is not None]
            ax.plot(xs, ys, ls="-", lw=0.6, alpha=0.6, **{k: v for k, v in STYLE[r["protocol"]].items() if k != "marker"}, marker="o", ms=3.5)
            ch = next((x for x in r["submissions"] if x["id"] == r["chosen"]), None)
            if ch and ch.get(key) is not None:
                ax.plot([ch["val_r2"]], [ch[key]], "o", ms=7, mfc="none", mec=ps.ACCENT, mew=1.2)
        v = [r["var1"].get(key) for r in rs if r["var1"].get(key) is not None]
        if v:
            ax.axhline(v[0], color=ps.PENCIL, lw=0.7, ls=(0, (3, 2)))
            ax.annotate("VAR(1)", (1, v[0]), xycoords=("axes fraction", "data"), xytext=(2, 0), textcoords="offset points",
                        va="center", fontsize=7.5, color=ps.PENCIL, annotation_clip=False)
        ax.set_ylim((-1.1, 1.05) if sysname != "biology" else (-0.1, 1.0))
        ax.set_title(sysname)
        ax.set_xlabel("validation R² (the agent's only feedback)")
        ax.set_ylabel(ylab, fontsize=8.5)
    handles = [plt.Line2D([], [], ls="none", ms=5, **STYLE[p], label=LABEL[p]) for p in PROTOCOLS]
    handles.append(plt.Line2D([], [], ls="none", marker="o", ms=7, mfc="none", mec=ps.ACCENT, label="chosen by validation R²"))
    fig.legend(handles=handles, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.08))
    fig.suptitle("Prediction against intervention: each line is one run's submissions", x=0.01, ha="left", y=1.16,
                 color=ps.TITLE, fontsize=10.5, fontweight="semibold")
    fig.tight_layout()
    p = out / "dash_implications.svg"
    fig.savefig(p)
    plt.close(fig)
    return p


def _reasoning_measures(s):
    rs, rp = (s["audit"].get("reasoning") or {}), s["audit"].get("reproducibility") or {}
    sup = rs.get("supported_tests") or 0
    hyp = rs.get("hypotheses") or 0
    claims = rs.get("supported_claims") or 0
    return {"scripts reproduce": (rp.get("reproduced", 0) / rp["tests"]) if rp.get("tests") else None,
            "criteria pre-registered": (rs.get("preregistered", 0) / hyp) if hyp else None,
            "supported, alternatives named": (rs.get("supported_with_alternatives", 0) / sup) if sup else None,
            "supported edge claims true": (rs.get("supported_claims_correct", 0) / claims) if claims else None}


def reasoning(runs, out: Path) -> Path:
    names = ["scripts reproduce", "criteria pre-registered", "supported, alternatives named", "supported edge claims true"]
    titles = {"criteria pre-registered": "criteria pre-registered\n(enforced in 0.3)",
              "supported, alternatives named": "supported, alternatives named\n(enforced in 0.3)",
              "scripts reproduce": "scripts reproduce\n(audit re-run)", "supported edge claims true": "supported edge claims true\n(against the truth)"}
    structured = [s for s in runs if s["protocol"] != "free" and s["audit"]]
    fig, axes = plt.subplots(1, 4, figsize=(10.5, 2.9), sharey=True)
    for ax, name in zip(axes, names):
        for k, p in enumerate(PROTOCOLS[1:]):
            ys = [v for s in structured if s["protocol"] == p and (v := _reasoning_measures(s)[name]) is not None]
            ax.plot([k + (j - (len(ys) - 1) / 2) * 0.06 for j in range(len(ys))], ys, ls="none", ms=4.5, **STYLE[p])
            if ys:
                ax.plot([k - 0.25, k + 0.25], [sum(ys) / len(ys)] * 2, color=STYLE[p]["mec"], lw=1.4)
        ax.set_title(titles[name], fontsize=9)
        if name == "supported edge claims true":
            br = [b for s in structured if (b := (s["audit"].get("reasoning") or {}).get("edge_base_rate")) is not None
                  and (s["audit"].get("reasoning") or {}).get("supported_claims")]
            if br:
                ax.axhline(sum(br) / len(br), color=ps.PENCIL, lw=0.7, ls=(0, (3, 2)))
                ax.annotate("share of true edges\n(guessing)", (1.6, sum(br) / len(br)), xytext=(-2, 3), textcoords="offset points",
                            fontsize=7, color=ps.PENCIL, ha="right")
        ax.set_xlim(-0.6, 1.6)
        ax.set_xticks([0, 1], ["0.2", "0.3"])
        ax.set_ylim(-0.05, 1.05)
    axes[0].set_ylabel("share, per run (bar: mean)")
    fig.suptitle("How the agent reasons: lab-notebook audits, one dot per run", x=0.01, ha="left", y=1.04,
                 color=ps.TITLE, fontsize=10.5, fontweight="semibold")
    fig.tight_layout()
    p = out / "dash_reasoning.svg"
    fig.savefig(p)
    plt.close(fig)
    return p


def evolution(runs, out: Path) -> Path:
    fig, axes = plt.subplots(2, 5, figsize=(11, 4.4), sharex=True)
    for c, sysname in enumerate(SYSTEMS):
        for s in [s for s in runs if s["system"] == sysname]:
            subs = [x for x in s["submissions"] if x.get("val_r2") is not None]
            if len(subs) < 1:
                continue
            st = {k: v for k, v in STYLE[s["protocol"]].items() if k != "marker"}
            idx = list(range(1, len(subs) + 1))
            g = [(x.get("truth") or {}).get("graph_auroc") for x in subs]
            axes[0, c].plot(idx, g, marker="o", ms=3, lw=0.8, alpha=0.75, **st)
            axes[1, c].plot(idx, [max(x["val_r2"], -0.5) for x in subs], marker="o", ms=3, lw=0.8, alpha=0.75, **st)
        axes[0, c].set_title(sysname)
        _auroc_axis(axes[0, c])
        _span(axes[1, c], 0.1)
        axes[1, c].set_xlabel("submission, in order")
    axes[0, 0].set_ylabel("graph AUROC\n(unseen truth)")
    axes[1, 0].set_ylabel("validation R²\n(seen; floor −0.5)")
    handles = [plt.Line2D([], [], marker="o", ms=4, **{k: v for k, v in STYLE[p].items() if k != "marker"}, label=LABEL[p]) for p in PROTOCOLS]
    fig.legend(handles=handles, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.05))
    fig.suptitle("How each run's graph and score move across its submissions", x=0.01, ha="left", y=1.11,
                 color=ps.TITLE, fontsize=10.5, fontweight="semibold")
    fig.tight_layout()
    p = out / "dash_evolution.svg"
    fig.savefig(p)
    plt.close(fig)
    return p


CONDITIONS = [("E005", "E005\nfree"), ("E006", "E006\nnotebook"), ("c001", "C001\npilot"),
              ("c002", "C002\ninherited"), ("c003", "C003\nfresh"), ("c004", "C004\nSol"), ("c005", "C005\n0.4"),
              ("c006", "C006\nSol 0.4"), ("c007", "C007\ngen-1"), ("c008", "C008\ngen-2"), ("c009", "C009\ngen-3")]


def _condition(s) -> str | None:
    tag = s.get("tag") or ""
    for key, _ in CONDITIONS:
        if key.startswith("c") and key in tag:
            return key
    return s.get("experiment") if s.get("experiment") in ("E005", "E006") and not tag else None


def _causal(s, imp):
    """The system's causal check for the chosen submission: interventions, knockouts or the lead-6 forecast."""
    if s["system"] == "climate":
        return (_chosen(s) or {}).get("truth", {}).get("nino34_lead6_corr")
    m = imp.get(s["run_id"])
    if not m:
        return None
    ch = next((x for x in m["submissions"] if x["id"] == m["chosen"]), None)
    return None if ch is None else ch.get("ko_corr" if s["system"] == "biology" else "h10_push3sd")


def progress(runs, imp, out: Path) -> Path:
    """Every condition in time order, per system: does discovery improve as the method changes?"""
    rows = [("graph AUROC", lambda s: (_chosen(s) or {}).get("truth", {}).get("graph_auroc")),
            ("held-out R²", lambda s: (_chosen(s) or {}).get("truth", {}).get("heldout_r2")),
            ("causal check", lambda s: _causal(s, imp))]
    ylab = {"particles": "intervention R² (3 SD)", "grid": "intervention R² (3 SD)", "biology": "knockout corr.",
            "climate": "Niño 3.4 lead-6 corr.", "ev": "–"}
    fig, axes = plt.subplots(3, 5, figsize=(16, 6.8), sharex=True)
    for c, sysname in enumerate(SYSTEMS):
        for r, (name, fn) in enumerate(rows):
            ax = axes[r, c]
            if name == "causal check" and sysname == "ev":
                ax.axis("off")
                ax.text(0.5, 0.5, "no causal check yet\n(invariance across\nvehicles: planned)", ha="center", va="center",
                        color=ps.REST, fontsize=7.5, transform=ax.transAxes)
                continue
            for k, (key, _) in enumerate(CONDITIONS):
                for p in PROTOCOLS:
                    ys = [v for s in runs if s["system"] == sysname and _condition(s) == key and s["protocol"] == p
                          and (v := fn(s)) is not None]
                    off = {"free": 0, "structured-0.2": -0.2, "structured": 0.0, "structured-0.4": 0.2}[p]
                    ax.plot([k + off] * len(ys), [max(y, -1.0) for y in ys], ls="none", ms=4.5, **STYLE[p])
            if name == "graph AUROC":
                _auroc_axis(ax)
            elif name == "causal check" and sysname != "climate":
                ax.set_ylim(-1.1, 1.05)
            else:
                _span(ax, 0.1)
            if r == 0:
                ax.set_title(sysname)
            if c == 0:
                ax.set_ylabel(name)
            if name == "causal check":
                ax.set_title(ylab[sysname], fontsize=8, color=ps.LABEL, loc="left")
    for ax in axes[2]:
        ax.set_xticks(range(len(CONDITIONS)), [lab for _, lab in CONDITIONS], fontsize=6, rotation=90)
    handles = [plt.Line2D([], [], ls="none", ms=5, **STYLE[p], label=LABEL[p]) for p in PROTOCOLS]
    fig.legend(handles=handles, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.03))
    fig.suptitle("Progress across conditions, in the order they ran (one dot per run; floored at -1)", x=0.01, ha="left",
                 y=1.08, color=ps.TITLE, fontsize=10.5, fontweight="semibold")
    fig.tight_layout()
    path = out / "dash_progress.svg"
    fig.savefig(path)
    plt.close(fig)
    return path


def timeline(root: Path, out: Path) -> Path | None:
    """The loop step by step for the latest run with a structured trace: what it did, what was refused, what it cost."""
    runs = sorted(d for d in (root / "runs").glob("*-study-*") if (d / "trace.jsonl").exists() and (d / "summary.json").exists())
    if not runs:
        return None
    d = runs[-1]
    ev = [json.loads(x) for x in (d / "trace.jsonl").read_text().splitlines()]
    lanes = ["bash", "observation", "hypothesis", "test", "decision", "submit"]
    steps = [e for e in ev if e["type"] == "step"]
    xs = {(e["episode"], e["step"]): i for i, e in enumerate(steps)}
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(11, 3.8), sharex=True, gridspec_kw={"height_ratios": [3, 1.2]})
    for e in ev:
        if e["type"] != "call":
            continue
        lane = e["kind"] if e["tool"] == "record" and e.get("kind") in lanes else e["tool"]
        if lane not in lanes:
            continue
        x, y = xs[(e["episode"], e["step"])], lanes.index(lane)
        ax.plot([x], [y], "o", ms=5.5, mfc=(ps.INK if e["ok"] else "white"), mec=(ps.INK if e["ok"] else ps.ACCENT), mew=1.1)
    for i, e in enumerate(steps):
        if i and e["episode"] != steps[i - 1]["episode"]:
            ax.axvline(i - 0.5, color=ps.RULE, lw=0.8)
            ax2.axvline(i - 0.5, color=ps.RULE, lw=0.8)
    ax.set_yticks(range(len(lanes)), lanes)
    ax.invert_yaxis()
    ax2.plot(range(len(steps)), [e["spent"] for e in steps], color=ps.INK, lw=1.1)
    ax2.set_ylabel("spent, $")
    ax2.set_xlabel("model turn (episodes separated by rules)")
    ax.plot([], [], "o", mfc="white", mec=ps.ACCENT, label="refused or failed")
    ax.plot([], [], "o", mfc=ps.INK, mec=ps.INK, label="ok")
    ax.legend(loc="upper right", ncol=2, bbox_to_anchor=(1, 1.22))
    s = json.loads((d / "summary.json").read_text())
    fig.suptitle(f"One study, turn by turn: {s['system']}, protocol {s['protocol']} ({s['run_id']})", x=0.01, ha="left",
                 y=1.04, color=ps.TITLE, fontsize=10.5, fontweight="semibold")
    fig.tight_layout()
    path = out / "dash_timeline.svg"
    fig.savefig(path)
    plt.close(fig)
    return path


def build(root: Path) -> Path:
    ps.use()
    out = root / "results" / "figures"
    out.mkdir(parents=True, exist_ok=True)
    runs, imp, base = load(root)
    figs = {"progress": progress(runs, imp, out), "outcomes": outcomes(runs, base, out), "implications": implications(imp, out),
            "reasoning": reasoning(runs, out), "evolution": evolution(runs, out), "timeline": timeline(root, out)}
    from .results_figures import episodes
    figs["episodes"] = episodes(root, sorted(p.stem for p in (root / "results" / "campaigns").glob("*.json")))
    n = {p: sum(s["protocol"] == p for s in runs) for p in PROTOCOLS}
    md = ["# Dashboard", "",
          f"Generated by `uv run csd dashboard` from {len(runs)} study runs ({', '.join(f'{LABEL[p]}: {n[p]}' for p in PROTOCOLS)}). "
          "Diagnostics, not targets: a number here becomes a goal only through an experiment card.", ""]
    captions = {
        "progress": "**Is it improving?** Every condition in the order it ran, per system. C002 runs inherited earlier runs' "
                    "playbooks (answers included); C003 runs started fresh, so C003 is what the agent discovers on its own. "
                    "C004 is C003's 0.3 arm with gpt-6-sol in place of gpt-6-luna (all others: gpt-6-luna). "
                    "The causal check is the strongest test available per system: interventions (particles, grid), DREAM4 "
                    "knockouts (biology), the Niño 3.4 forecast six months ahead (climate).",
        "episodes": "**Does episode 2 improve on episode 1?** Per study, the best validation R² so far and the graph AUROC of "
                    "that submission, after episode 1 and after episode 2, by campaign. Most lines are flat: the second "
                    "episode rarely changes the answer. Behaviour per arm: [studies/TRACES.md](studies/TRACES.md); what each "
                    "campaign found: [solutions/](solutions/).",
        "timeline": "**The loop, turn by turn.** Each dot is one tool call in the latest study with a structured trace "
                    "(`trace.jsonl`): shell commands, lab-notebook entries, submissions. Open green: refused by the protocol "
                    "or failed. Below: cumulative cost.",
        "outcomes": "**What gets discovered.** The chosen submission of each run (selected by validation R², scored against the truth "
                    "it never saw). Dashed: the baseline on the same held-out data. EV and climate graphs are scored on labeled pairs only.",
        "implications": "**Prediction is not causation.** Each line is one run's submissions; the ring is the one validation R² chose. "
                        "Particles and grid: how the other variables respond to a 3 SD push, against the true dynamics. "
                        "Biology: predicted against measured DREAM4 knockouts. Flat lines with spread mean selection by prediction is "
                        "blind to causal correctness.",
        "reasoning": "**How the agent reasons.** From each run's lab-notebook audit. The middle two are enforced by 0.3, so they show "
                     "compliance, not a finding. Supported edge claims true is measured only where hypotheses state their edges "
                     "(0.3) and the truth labels the pair; dashed: what guessing would get.",
        "evolution": "**Graph evolution within a run.** Does the graph improve as the agent gets validation feedback? "
                     "Top: against the truth (unseen). Bottom: what the agent saw.",
    }
    for k, p in figs.items():
        if p:
            md += [f"![{k}](figures/{p.name})", "", captions[k], ""]
    path = root / "results" / "DASHBOARD.md"
    path.write_text("\n".join(md))
    return path
