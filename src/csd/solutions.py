"""What a campaign actually found: final solutions, and how they evolved episode by episode.

  results/figures/solutions_<campaign>.svg   one row per study, one column per submission (in order):
                                             the submitted graph as a matrix, true edges marked
  results/solutions/<campaign>.md            per study: the path (hypotheses and verdicts per episode, checked
                                             against the truth), each submission's scores, the final graph and,
                                             for simulated systems, every equation term against its true coefficient

Evaluator-side and read-only: it uses the run records, the truth and `implications.json`.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

from . import plotstyle as ps  # noqa: E402

ORDER = ["particles", "grid", "ev", "biology", "climate"]
SEQ = LinearSegmentedColormap.from_list("seq", ["#ffffff", "#cfdcc9", "#7fa274", ps.ACCENT, ps.TITLE])


def _runs(root: Path, campaign: str) -> list[dict]:
    rec = json.loads((root / "results" / "campaigns" / f"{campaign}.json").read_text())
    out = []
    for r in rec["rows"]:
        if r.get("error"):
            continue
        s = json.loads((root / "runs" / r["run_id"] / "summary.json").read_text())
        s["_row"] = r
        out.append(s)
    return sorted(out, key=lambda s: (ORDER.index(s["system"]), s["protocol"], s["_row"]["rep"]))


def figure(root: Path, campaign: str, runs: list[dict], studies: dict) -> Path:
    from .study import _graph_matrix
    ncol = max(len(s["submissions"]) for s in runs)
    fig, axes = plt.subplots(len(runs), ncol, figsize=(2.1 * ncol + 1.2, 2.05 * len(runs)), squeeze=False)
    for i, s in enumerate(runs):
        st = studies[s["system"]]
        n = len(st.names)
        mask = st.labeled if st.labeled is not None else ~np.eye(n, dtype=bool)
        for j in range(ncol):
            ax = axes[i, j]
            if j >= len(s["submissions"]):
                ax.axis("off")
                continue
            sub = s["submissions"][j]
            try:
                S = _graph_matrix(root / "runs" / s["run_id"] / "submissions" / f"s{sub['id']:02d}" / "graph.json", st.names)
            except Exception:  # noqa: BLE001
                S = np.zeros((n, n))
            S = S / S.max() if S.max() > 0 else S
            show = np.where(mask, S, np.nan)
            ax.imshow(show, cmap=SEQ, vmin=0, vmax=1)
            ti, tj = np.where(st.truth & mask)
            ax.plot(tj, ti, "o", ms=2.2, color=ps.INK)
            ui, uj = np.where(~mask & ~np.eye(n, dtype=bool))
            ax.plot(uj, ui, "s", ms=2.5, color=ps.RULE)
            t = sub.get("truth") or {}
            chosen = "  ← chosen" if sub["id"] == s.get("chosen") else ""
            ax.set_title(f"#{sub['id']} ep {sub['episode']}{chosen}\nval R² {sub['val_r2']} · AUROC "
                         f"{'–' if t.get('graph_auroc') is None else round(t['graph_auroc'], 2)}", fontsize=7)
            ax.set_xticks([])
            ax.set_yticks([])
            if j == 0:
                ax.set_ylabel(f"{s['system']}\n{s['protocol']}", fontsize=8)
    fig.suptitle(f"{campaign}: each submission's graph (rows: source, columns: target; darker = higher score). "
                 "Dots: true edges. Grey squares: pairs without a label", x=0.01, ha="left", color=ps.TITLE, fontsize=9.5,
                 fontweight="semibold")
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    path = root / "results" / "figures" / f"solutions_{campaign}.svg"
    fig.savefig(path)
    plt.close(fig)
    return path


def _equations_table(root: Path, s: dict, st) -> list[str]:
    from .study import canonical
    sub = next((x for x in s["submissions"] if x["id"] == s.get("chosen")), None)
    f = root / "runs" / s["run_id"] / "submissions" / f"s{sub['id']:02d}" / "equations.json" if sub else None
    if st.terms is None or f is None or not f.exists():
        return []
    try:
        eqs = json.loads(f.read_text())
    except Exception:  # noqa: BLE001
        return ["", "Equations: the file does not parse."]
    md = ["", "**Final equations against the truth** (canonical terms; coefficient of the time derivative):", "",
          "| target | term | true | found | |", "|---|---|---|---|---|"]
    for target in st.names:
        true = dict(canonical(k, v, st.names) for k, v in (st.terms.get(target) or {}).items())
        found = {}
        for k, v in (eqs.get(target) or {}).items():
            try:
                ck, cv = canonical(k, float(v), st.names)
            except Exception:  # noqa: BLE001
                continue
            found[ck] = found.get(ck, 0.0) + cv
        for term in list(true) + [k for k in found if k not in true]:
            tv, fv = true.get(term), found.get(term)
            mark = "missing" if fv is None or fv == 0 else ("spurious" if tv is None else "")
            md.append(f"| {target} | `{term}` | {'' if tv is None else round(tv, 3)} | {'' if fv is None else round(fv, 3)} | {mark} |")
    return md


def study_md(root: Path, s: dict, st, imp: dict) -> list[str]:
    r = s["_row"]
    md = [f"## {s['system']} · {s['protocol']} · replicate {r['rep']}", "",
          f"`{s['run_id']}` · model `{s['model']}` · ${s['spent_usd']:.3f} · stop: {s['stop']} · "
          f"[report](../studies/{s['run_id']}.md) · [audit](../studies/{s['run_id']}.audit.md)", ""]
    hyps = {e["id"]: e for e in s.get("lab", []) if e["kind"] == "hypothesis"}
    idx = {n: i for i, n in enumerate(st.names)}
    mask = st.labeled if st.labeled is not None else ~np.eye(len(st.names), dtype=bool)

    def truth_check(h):
        ok = n = 0
        for e in h.get("about") or []:
            i, j = idx.get(e.get("source")), idx.get(e.get("target"))
            if i is None or j is None or not mask[i, j] or h.get("status") not in ("supported", "refuted"):
                continue
            right = bool(e["present"]) == bool(st.truth[i, j])
            ok, n = ok + (right if h["status"] == "supported" else not right), n + 1
        return f"{ok}/{n} right" if n else ""
    m = imp.get(s["run_id"]) or {}
    for ep in sorted({e["episode"] for e in s.get("lab", [])} | {x["episode"] for x in s["submissions"]}):
        md += [f"**Episode {ep}**", ""]
        for e in [e for e in s.get("lab", []) if e["episode"] == ep]:
            if e["kind"] == "observation":
                md.append(f"- observe {e['id']}: {str(e.get('text', ''))[:220]}")
            elif e["kind"] == "hypothesis":
                crit = f" · criterion: {e['statistic'][:70]} {e['op']} {e['threshold']}" if "threshold" in e else ""
                md.append(f"- hypothesize {e['id']}{' (refines ' + e['parent'] + ')' if e.get('parent') else ''}: "
                          f"{str(e.get('claim', ''))[:200]}{crit} → **{e.get('status', 'open')}** {truth_check(e)}")
            elif e["kind"] == "test":
                md.append(f"  - test {e['id']} of {e.get('hypothesis_id')}: value {e.get('value', '–')} → {e.get('verdict')}")
            elif e["kind"] == "decision":
                md.append(f"- decide {e['id']}: {str(e.get('text', ''))[:200]}")
        for x in [x for x in s["submissions"] if x["episode"] == ep]:
            t = x.get("truth") or {}
            im = next((y for y in m.get("submissions", []) if y["id"] == x["id"]), {})
            extra = ", ".join(f"{k} {v}" for k, v in im.items() if k in ("h10_push3sd", "ko_corr"))
            terms = t.get("terms") or {}
            md.append(f"- **submit #{x['id']}**{' (chosen)' if x['id'] == s.get('chosen') else ''}: val R² {x['val_r2']}, "
                      f"held-out {None if t.get('heldout_r2') is None else round(t['heldout_r2'], 3)}, graph AUROC "
                      f"{None if t.get('graph_auroc') is None else round(t['graph_auroc'], 3)}"
                      + (f", terms {terms.get('precision', 0):.2f} precision / {terms.get('recall', 0):.2f} recall" if terms else "")
                      + (f", {extra}" if extra else "")
                      + (f", Niño 3.4 lead-6 {t['nino34_lead6_corr']:.3f}" if t.get("nino34_lead6_corr") is not None else ""))
            if x.get("hypothesis"):
                md.append(f"  - its account: {x['hypothesis'][:300]}")
        md.append("")
    md += _equations_table(root, s, st)
    return md + [""]


def build(root: Path, campaign: str) -> Path:
    from .study import build as study
    ps.use()
    runs = _runs(root, campaign)
    studies = {k: study(k, root) for k in {s["system"] for s in runs}}
    imp_f = root / "results" / "studies" / "implications.json"
    imp = {r["run_id"]: r for r in json.loads(imp_f.read_text())} if imp_f.exists() else {}
    fig = figure(root, campaign, runs, studies)
    from .results_figures import build as more
    extra = more(root, campaign)
    md = [f"# What {campaign} found", "",
          "Generated by `uv run csd solutions`. Per study: the path through the lab notebook (each hypothesis's final verdict, "
          "and whether the edges it asserted are true), every submission's scores, and the final solution. The agent saw "
          "only validation R²; everything else is scored afterwards.", "",
          "## The identified graphs", "", f"![graphs](../figures/{extra['graphs'].name})", "",
          "## The identified systems, simulated", "", f"![simulations](../figures/{extra['sims'].name})", "",
          "## The path through the hypothesis tree", "", f"![tree](../figures/{extra['tree'].name})", "",
          "## Each submission, in order", "", f"![solutions](../figures/{fig.name})", "", "## Study by study", ""]
    for s in runs:
        md += study_md(root, s, studies[s["system"]], imp)
    out = root / "results" / "solutions"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{campaign}.md"
    path.write_text("\n".join(md))
    return path
