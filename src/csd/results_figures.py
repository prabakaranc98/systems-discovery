"""Figures of what a campaign found, from the run records (evaluator-side).

  tree_<campaign>.svg     the path through the hypothesis tree, per study: hypotheses in the order they were made,
                          refinements joined to their parent; fill = verdict; ✓/✗ = were its edge claims true
  graphs_<campaign>.svg   each study's final graph against the truth: right, spurious, missed
  sims_<campaign>.svg     the identified systems, simulated: particles and grid run freely from a held-out state
                          (truth: the noise-free true dynamics); climate forecasts Niño 3.4 six months ahead from every
                          month since 2016; biology predicts the knockouts; EV predicts current one step ahead on a held-out drive
  episodes.svg            episode over episode: best validation R² and graph AUROC after episode 1 and after episode 2, per study
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from . import plotstyle as ps  # noqa: E402
from .solutions import _runs  # noqa: E402

FILL = {"supported": ps.INK, "refuted": "white", "inconclusive": ps.REST, "open": "#eeeeea"}


def _truth_mark(h, st) -> str:
    if h.get("status") not in ("supported", "refuted") or not h.get("about"):
        return ""
    idx = {n: i for i, n in enumerate(st.names)}
    mask = st.labeled if st.labeled is not None else ~np.eye(len(st.names), dtype=bool)
    ok = n = 0
    for e in h["about"]:
        i, j = idx.get(e.get("source")), idx.get(e.get("target"))
        if i is None or j is None or not mask[i, j]:
            continue
        right = bool(e["present"]) == bool(st.truth[i, j])
        ok, n = ok + (right if h["status"] == "supported" else not right), n + 1
    return "" if not n else ("✓" if ok == n else ("×" if ok == 0 else f"{ok}/{n}"))


def _tree_key(fig, top: float, rival: str, rule: bool = False) -> None:
    """The key for a hypothesis tree, under the title: verdict by fill, episode 2 by shape or a rule, rivals dashed."""
    key = dict(ls="none", ms=12, mec=ps.INK, mew=0.9)
    handles = [plt.Line2D([], [], marker="o", mfc=FILL["supported"], label="supported", **key),
               plt.Line2D([], [], marker="o", mfc=FILL["refuted"], label="refuted", **key),
               plt.Line2D([], [], marker="o", mfc=FILL["inconclusive"], label="inconclusive or untested", **key),
               (plt.Line2D([], [], color=ps.RULE, lw=1.5, label="episode 2 starts") if rule else
                plt.Line2D([], [], marker="s", mfc="white", label="episode 2", **key))]
    if not rule:
        handles.append(plt.Line2D([], [], marker="o", mfc="white", ls="none", ms=12, mec=ps.ACCENT, mew=1.8,
                                  label="edge claims true"))
    handles.append(plt.Line2D([], [], color=ps.REST, lw=1.2, ls=(0, (2, 2)), label=rival))
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.0, top + 0.04 / fig.get_figheight()), ncol=3,
               fontsize=12, handlelength=1.6, columnspacing=1.4)


def tree(root: Path, campaign: str, runs, studies) -> Path:
    """One row per study: its hypotheses left to right in the order they were made, each refinement one level below
    its parent. Row height follows the depth of its tree."""
    from .systems_figures import heading, panel_head
    shapes = []
    for s in runs:
        hyps = [e for e in s["lab"] if e["kind"] == "hypothesis"]
        pos, depth = {}, {}
        for k, h in enumerate(hyps):
            depth[h["id"]] = depth.get(h.get("parent"), -1) + 1 if h.get("parent") in depth else 0
            pos[h["id"]] = (k, depth[h["id"]])
        shapes.append((hyps, pos, depth))
    rows = [0.75 + 0.45 * (max(d.values(), default=0) + 1) for _, _, d in shapes]  # inches: title, submitted line, levels
    fig, axes = plt.subplots(len(runs), 1, figsize=(ps.WIDTH, 1.75 + sum(rows)), squeeze=False,
                             gridspec_kw=dict(height_ratios=rows))
    top = heading(fig, f"{campaign}: the path through the hypothesis tree",
                  "hypotheses in the order made, refinements a level below their parent; ✓ / ×: edge claims true or not")
    _tree_key(fig, top, "rival", rule=True)
    for ax, s, (hyps, pos, depth) in zip(axes[:, 0], runs, shapes):
        st = studies[s["system"]]
        for h in hyps:
            if h.get("parent") in pos:
                (x0, y0), (x1, y1) = pos[h["parent"]], pos[h["id"]]
                ax.plot([x0, x1], [y0, y1], color=ps.PENCIL, lw=1.0, zorder=1)
            if h.get("rival") in pos:
                (x0, y0), (x1, y1) = pos[h["rival"]], pos[h["id"]]
                ax.plot([x0, x1], [y0, y1], color=ps.REST, lw=1.2, ls=(0, (2, 2)), zorder=1)
        for h in hyps:
            x, y = pos[h["id"]]
            ax.plot([x], [y], "o", ms=13, mfc=FILL.get(h.get("status", "open"), "white"), mec=ps.INK, mew=0.9, zorder=2)
            ax.annotate(h["id"], (x, y), xytext=(0, 9), textcoords="offset points", ha="center", va="bottom", fontsize=11,
                        color=ps.PENCIL)
            mark = _truth_mark(h, st)
            if mark:
                ax.annotate(mark, (x, y), xytext=(9, 0), textcoords="offset points", ha="left", va="center", fontsize=12,
                            color=ps.ACCENT if mark == "✓" else ps.INK, fontweight="semibold")
        ep2 = next((k for k, h in enumerate(hyps) if h["episode"] == 2), None)
        submitted = []
        for ep in (1, 2):
            xs = [k for k, h in enumerate(hyps) if h["episode"] == ep]
            subs = [x for x in s["submissions"] if x["episode"] == ep]
            if xs and subs:
                best = max((x["val_r2"] for x in subs if x["val_r2"] is not None), default=None)
                t = max(((x.get("truth") or {}).get("graph_auroc") or 0 for x in subs), default=0)
                submitted.append(f"ep {ep} val R² {best}, AUROC {t:.2f}")
        if ep2 is not None:
            ax.axvline(ep2 - 0.5, color=ps.RULE, lw=1.5)
        ax.set_xlim(-0.6, max(len(hyps), 1) - 0.4)
        ax.set_ylim(max(depth.values(), default=0) + 0.4, -0.55)
        ax.axis("off")
        panel_head(ax, f"{s['system']} · {s['protocol']} · {s['model']} · {len(hyps)} hypotheses",
                   ["submitted: " + "; ".join(submitted) if submitted else "nothing submitted"], color=ps.LABEL)
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.01, top=top - 1.3 / fig.get_figheight(), hspace=0.75)
    path = root / "results" / "figures" / f"tree_{campaign}.svg"
    fig.savefig(path)
    plt.close(fig)
    return path


def graphs(root: Path, campaign: str, runs, studies) -> Path:
    """Three graphs across (EV's long names take two slots), more runs in more rows; right edges in the house green,
    spurious ones in orange and dashed, missed ones grey and dotted, keyed once under the title."""
    from .study import _graph_matrix
    from .systems_figures import ROW, arrow, grid_axes, heading, pack, panel_head, ring, span
    spans = [span(studies[s["system"]].names) for s in runs]
    fig = plt.figure(figsize=(ps.WIDTH, 1.06 + ROW * len(pack(spans))))
    top = heading(fig, f"{campaign}: the identified graphs", "edges scored at least half the top score; labeled pairs only")
    found = dict(color=ps.RIGHT, lw=1.2, ls="-")
    spurious = dict(color=ps.WRONG, lw=1.3, ls=(0, (3, 2)))
    missed = dict(color=ps.REST, lw=1.1, ls=(0, (1, 2)))
    fig.legend(handles=[plt.Line2D([], [], label="found and true", **found),
                        plt.Line2D([], [], label="found, not true", **spurious),
                        plt.Line2D([], [], label="true, missed", **missed)],
               loc="upper left", bbox_to_anchor=(0.0, top + 0.04 / fig.get_figheight()), ncol=3, fontsize=12,
               handlelength=2.4, columnspacing=1.6)
    axes, _ = grid_axes(fig, spans, top - 0.32 / fig.get_figheight())
    for ax, s in zip(axes, runs):
        st = studies[s["system"]]
        n = len(st.names)
        mask = st.labeled if st.labeled is not None else ~np.eye(n, dtype=bool)
        ch = s.get("chosen")
        S = np.zeros((n, n))
        if ch:
            try:
                S = _graph_matrix(root / "runs" / s["run_id"] / "submissions" / f"s{ch:02d}" / "graph.json", st.names)
            except Exception:  # noqa: BLE001
                pass
        claimed = S >= 0.5 * S.max() if S.max() > 0 else np.zeros_like(S, bool)
        np.fill_diagonal(claimed, False)
        pos = ring(ax, st.names)
        tp = fp = fn = 0
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                true, lab, cl = st.truth[i, j], mask[i, j], claimed[i, j]
                style = None
                if cl and true and lab:
                    style, tp = found, tp + 1
                elif cl and lab and not true:
                    style, fp = spurious, fp + 1
                elif true and lab and not cl:
                    style, fn = missed, fn + 1
                if style:
                    arrow(ax, pos[i], pos[j], **style)
        panel_head(ax, s["system"], [f"right {tp} · spurious {fp} · missed {fn}"], color=ps.INK)
    path = root / "results" / "figures" / f"graphs_{campaign}.svg"
    fig.savefig(path)
    plt.close(fig)
    return path


def _fill(text: str, width: int = 34) -> str:
    """A panel title or axis label broken into as few lines as fit a half-width panel at 12 pt, of even length."""
    import textwrap
    n = len(textwrap.wrap(text, width))
    w = -(-len(text) // n)
    while len(textwrap.wrap(text, w)) > n:
        w += 1
    return "\n".join(textwrap.wrap(text, w))


def sims(root: Path, campaign: str, runs, studies) -> Path:
    """Each identified system against its baselines, one row per system. Left: what the model does. Right: the score
    that decides it. One key for every panel, under the title."""
    from .implications import SUBSTEPS, model_rollout, model_trajectory, true_step
    from .systems import analysis as A
    from .systems import biology
    from .systems_figures import heading
    first = {}
    for s in runs:
        first.setdefault(s["system"], s)
    order = [k for k in ("particles", "grid", "climate", "biology", "ev") if k in first]
    fig, axes = ps.figure(len(order), 2, panel_height=2.75, squeeze=False)
    fig.set_figheight(fig.get_figheight() + 0.95)
    base_kw = dict(color=ps.PENCIL, lw=1.3, ls=(0, (3, 2)))
    for c, k in enumerate(order):
        top, bot = axes[c, 0], axes[c, 1]
        s, st = first[k], studies[k]
        ch = s.get("chosen")
        code = (root / "runs" / s["run_id"] / "submissions" / f"s{ch:02d}" / "model.py").read_text() if ch else None
        f = A.var1(st.train)
        if k in ("particles", "grid"):
            H, steps = st.heldout[0], 200
            T = [H[0]]
            for _ in range(steps):
                T.append(true_step(T[-1][None, :], st.names, st.terms, st.dt, SUBSTEPS[k])[0])
            T = np.array(T)
            V = [H[0]]
            for _ in range(steps):
                V.append(f(V[-1][None, :])[0])
            V = np.array(V)
            M = model_trajectory(code, H[0], steps) if code else None
            j = 0 if k == "particles" else st.names.index("w2")
            t = np.arange(steps + 1) * st.dt
            top.plot(t, T[:, j], color=ps.INK, lw=1.5, label="true (noise-free)")
            top.plot(t, V[:, j], label="VAR(1)", **base_kw)
            if M is not None:
                top.plot(t, np.clip(M[:, j], -10, 10), color=ps.ACCENT, lw=1.5, label="discovered")
            top.set_title(_fill(f"{k}: {st.names[j]}, run freely from a held-out state"))
            top.set_xlabel(f"time ({st.time_unit})")
            Hs = np.vstack(st.heldout)
            sd = np.vstack(st.train).std(0)
            starts = Hs[np.linspace(0, len(Hs) - 1, 30).astype(int)]
            hs, err = [1, 2, 5, 10, 20, 50, 100, 200], {"discovered": [], "VAR(1)": [], "no change": []}
            for h in hs:
                Tt, Vt = starts.copy(), starts.copy()
                for _ in range(h):
                    Tt = true_step(Tt, st.names, st.terms, st.dt, SUBSTEPS[k])
                    Vt = f(Vt)
                Mt = model_rollout(code, starts, h) if code else None
                rm = lambda P: float(np.sqrt(np.mean(((P - Tt) / sd) ** 2)))  # noqa: E731
                err["discovered"].append(np.nan if Mt is None else rm(Mt))
                err["VAR(1)"].append(rm(Vt))
                err["no change"].append(rm(starts))
            bot.plot(hs, err["no change"], color=ps.REST, lw=1.5, label="no change")
            bot.plot(hs, err["VAR(1)"], label="VAR(1)", **base_kw)
            bot.plot(hs, err["discovered"], color=ps.ACCENT, lw=1.6, marker="o", ms=4.5, label="discovered")
            bot.set_xscale("log")
            bot.set_xlabel("steps ahead")
            bot.set_ylabel(_fill("error vs truth (train SDs)", 18))
            i10 = hs.index(10)
            bot.set_title(_fill(f"at 10 steps: discovered {err['discovered'][i10]:.3f}, VAR(1) {err['VAR(1)'][i10]:.3f}"))
        elif k == "climate":
            H = st.heldout[0]
            P = model_rollout(code, H[:-6], 6) if code else None
            V = H[:-6]
            for _ in range(6):
                V = f(V)
            m = np.arange(6, len(H))
            top.plot(m, H[6:, 0], color=ps.INK, lw=1.5, label="observed")
            top.plot(m, V[:, 0], label="VAR(1)", **base_kw)
            if P is not None:
                top.plot(m, P[:, 0], color=ps.ACCENT, lw=1.5, label="discovered")
            top.set_title(_fill("climate: Niño 3.4, forecast 6 months ahead"))
            top.set_xlabel("months since Jan 2016")
            corr = {}
            for lead in range(1, 13):
                Vl, Pl = H[:-lead], model_rollout(code, H[:-lead], lead) if code else None
                for _ in range(lead):
                    Vl = f(Vl)
                corr.setdefault("discovered", []).append(np.nan if Pl is None else np.corrcoef(Pl[:, 0], H[lead:, 0])[0, 1])
                corr.setdefault("VAR(1)", []).append(np.corrcoef(Vl[:, 0], H[lead:, 0])[0, 1])
                corr.setdefault("persistence", []).append(np.corrcoef(H[:-lead, 0], H[lead:, 0])[0, 1])
            leads = list(range(1, 13))
            bot.plot(leads, corr["persistence"], color=ps.REST, lw=1.5, label="persistence")
            bot.plot(leads, corr["VAR(1)"], label="VAR(1)", **base_kw)
            bot.plot(leads, corr["discovered"], color=ps.ACCENT, lw=1.6, marker="o", ms=4.5, label="discovered")
            bot.set_xlabel("lead (months)")
            bot.set_ylabel(_fill("correlation with observed", 18))
            bot.set_title(_fill(f"at 6 months: discovered {corr['discovered'][5]:.2f}, VAR(1) {corr['VAR(1)'][5]:.2f}"))
        elif k == "biology":
            iv = biology.interventions(root)
            wt, ko = iv["wildtype"][0], iv["knockouts"]
            d = len(wt)
            S0 = np.repeat(wt[None, :], d + 1, axis=0)
            cols, vals = list(range(d)), [ko[i, i] for i in range(d)]
            end = model_rollout(code, S0, 60, cols + [-1], vals + [0.0]) if code else None
            B = S0.copy()
            for _ in range(60):
                B[np.arange(d), cols] = vals
                B = f(B)
            B[np.arange(d), cols] = vals
            off = ~np.eye(d, dtype=bool)
            meas = (ko - wt)[off]
            pv = (B[:d] - B[d])[off]
            top.axhline(0, color=ps.RULE, lw=0.8)
            top.plot(meas, pv, "x", ms=5, mew=1.2, color=ps.PENCIL, label="VAR(1)")
            if end is not None:
                pm = (end[:d] - end[d])[off]
                top.plot(meas, pm, "o", ms=5, mew=1.2, mfc="none", mec=ps.ACCENT, label="discovered")
            top.set_xlabel("measured change after a knockout")
            top.set_ylabel(_fill("predicted change", 18))
            top.set_title(_fill("biology: the 90 knockout effects"))
            top.legend(loc="lower left", fontsize=11, handletextpad=0.2, borderaxespad=0.2)  # markers here, not the key's lines
            cm = np.corrcoef(pm, meas)[0, 1] if end is not None and np.std(pm) > 0 else 0.0
            cv = np.corrcoef(pv, meas)[0, 1] if np.std(pv) > 0 else 0.0
            bot.bar([0, 1], [cm, cv], color=[ps.ACCENT, ps.PENCIL], width=0.5)
            bot.set_xticks([0, 1], ["discovered", "VAR(1)"])
            bot.set_ylim(-0.2, 1)
            bot.axhline(0, color=ps.PENCIL, lw=0.5)
            bot.set_ylabel(_fill("correlation with measured", 18))
            bot.set_title(_fill("discovered predicts no effect at all" if end is not None and np.std(pm) == 0
                                else f"correlation: discovered {cm:.2f}, VAR(1) {cv:.2f}"))
        elif k == "ev":
            Hs = max(st.heldout, key=len)
            H = Hs[:300]
            j = st.names.index("current_a")
            P = model_rollout(code, H[:-1], 1) if code else None
            V = f(H[:-1])
            dt_ = H[1:, j] - H[:-1, j]
            top.plot(np.arange(len(dt_)), dt_, color=ps.INK, lw=1.0, label="observed change")
            if P is not None:
                top.plot(np.arange(len(dt_)), P[:, j] - H[:-1, j], color=ps.ACCENT, lw=1.1, label="discovered")
            top.set_title(_fill("EV: change in current over the next second"))
            top.set_xlabel("seconds (held-out drive)")
            Hall = np.vstack(st.heldout)
            Pa = model_rollout(code, Hall[:-1], 1) if code else None
            Va = f(Hall[:-1])
            da = Hall[1:, j] - Hall[:-1, j]
            r2 = lambda pred: 1 - np.sum((da - (pred[:, j] - Hall[:-1, j])) ** 2) / np.sum((da - da.mean()) ** 2)  # noqa: E731
            vals_ = [np.nan if Pa is None else r2(Pa), r2(Va), 0.0]
            bot.bar([0, 1, 2], vals_, color=[ps.ACCENT, ps.PENCIL, ps.REST], width=0.5)
            bot.set_xticks([0, 1, 2], ["discovered", "VAR(1)", "no change"])
            bot.set_ylim(min(-0.05, np.nanmin(vals_) - 0.05), max(0.3, np.nanmax(vals_) + 0.05))
            bot.set_ylabel(_fill("R² of the change, all held-out drives", 22))
            bot.set_title(_fill(f"discovered {vals_[0]:.2f} vs VAR(1) {vals_[1]:.2f}: levels look easy, changes are not"))
    top_ = heading(fig, f"{campaign}: the identified systems against their baselines",
                   "replicate 0's chosen model. Left: what it does. Right: the score that decides it")
    h = fig.get_figheight()
    fig.legend(handles=[plt.Line2D([], [], color=ps.INK, lw=1.5, label="true (noise-free) or observed"),
                        plt.Line2D([], [], label="VAR(1)", **base_kw),
                        plt.Line2D([], [], color=ps.ACCENT, lw=1.6, marker="o", ms=4.5, label="discovered"),
                        plt.Line2D([], [], color=ps.REST, lw=1.5, label="no change, or persistence")],
               loc="upper left", bbox_to_anchor=(0.0, top_ + 0.04 / h), ncol=2, fontsize=12, handlelength=2.4,
               columnspacing=1.6)
    for ax in axes.ravel():
        ax.title.set_fontsize(12)
    fig.tight_layout(rect=(0, 0, 1, top_ - 0.6 / h), h_pad=1.2, w_pad=1.5)
    path = root / "results" / "figures" / f"sims_{campaign}.svg"
    fig.savefig(path)
    plt.close(fig)
    return path


def episodes(root: Path, campaigns: list[str]) -> Path:
    """Two panels stacked: best validation R² so far, and the graph AUROC of that submission, episode 1 → 2 per study."""
    from .systems_figures import heading
    fig, axes = ps.figure(2, 1, panel_height=2.9)
    fig.set_figheight(fig.get_figheight() + 0.6)
    for ci, camp in enumerate(campaigns):
        f = root / "results" / "campaigns" / f"{camp}.json"
        if not f.exists():
            continue
        for r in json.loads(f.read_text())["rows"]:
            if r.get("error"):
                continue
            s = json.loads((root / "runs" / r["run_id"] / "summary.json").read_text())
            vals = []
            for ep in (1, 2):
                subs = [x for x in s["submissions"] if x["episode"] <= ep and x["val_r2"] is not None]
                best = max(subs, key=lambda x: x["val_r2"]) if subs else None
                vals.append((None if best is None else max(best["val_r2"], -0.5),
                             None if best is None else (best.get("truth") or {}).get("graph_auroc")))
            for ax, k in zip(axes, (0, 1)):
                a, b = vals[0][k], vals[1][k]
                if a is not None and b is not None:
                    x0 = ci * 3
                    ax.plot([x0, x0 + 1], [a, b], color=ps.INK if b > a + 1e-3 else (ps.ACCENT if b < a - 1e-3 else ps.REST),
                            lw=1.2, marker="o", ms=4, alpha=0.8)
    for ax, name in zip(axes, ("best validation R² so far (floor −0.5)", "graph AUROC of that submission")):
        ax.set_xticks([c * 3 + 0.5 for c in range(len(campaigns))], [c.replace("-five-systems", "").replace("-fresh", "")
                                                                     for c in campaigns], rotation=30, ha="right", fontsize=12,
                      rotation_mode="anchor")
        ax.set_title(name)
        ax.set_ylabel("episode 1 → episode 2")
    top = heading(fig, "Episode over episode, per study", "ink: improved; green: worse; grey: unchanged", 12)
    fig.tight_layout(rect=(0, 0, 1, top), h_pad=1.0)
    path = root / "results" / "figures" / "episodes.svg"
    fig.savefig(path)
    plt.close(fig)
    return path


def build(root: Path, campaign: str) -> dict:
    from .study import build as study
    ps.use()
    runs = _runs(root, campaign)
    studies = {k: study(k, root) for k in {s["system"] for s in runs}}
    return {"tree": tree(root, campaign, runs, studies), "graphs": graphs(root, campaign, runs, studies),
            "sims": sims(root, campaign, runs, studies)}


def _wrap(s: str, n: int = 26, lines: int = 2) -> str:
    words, out, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n:
            out.append(cur)
            cur = w
            if len(out) == lines:
                break
        else:
            cur = (cur + " " + w).strip()
    if len(out) < lines and cur:
        out.append(cur)
    text = "\n".join(out)
    return text + ("…" if len(" ".join(out)) < len(s) else "")


def hypothesis_trees(root: Path, run_ids: list[str], out_name: str = "hypothesis_trees.svg") -> Path:
    """Each study's hypotheses as an indented tree, one row per hypothesis: the question on top, each refinement
    indented under its parent, so one deep chain and many shallow roots read at a glance. Fill: verdict. Ring and mark:
    were its edge claims true. Square: episode 2. Dashed bracket: rivals. Numbers: the order the agent created them (its
    traversal). On the same row, in words: the claim (cut to one line), its test and the verdict."""
    import textwrap
    from .study import build
    from .systems_figures import heading
    ps.use()
    W, ROW, STEP, X0, SUB = ps.WIDTH, 0.3, 0.27, 0.2, 0.21  # inches: width, row pitch, indent per level, root, line
    blocks = []
    for rid in run_ids:
        s = json.loads((root / "runs" / rid / "summary.json").read_text())
        hyps = [e for e in s["lab"] if e["kind"] == "hypothesis"]
        ids = {h["id"] for h in hyps}
        kids, order = {}, []
        for h in hyps:
            kids.setdefault(h.get("parent") if h.get("parent") in ids else "Q", []).append(h["id"])

        def walk(node, depth):
            for c in kids.get(node, []):
                order.append((c, depth))
                walk(c, depth + 1)
        walk("Q", 1)
        subs = textwrap.wrap("submissions: " + "; ".join(
            f"#{x['id']} ep{x['episode']} val R² {x['val_r2']} AUROC {round((x.get('truth') or {}).get('graph_auroc') or 0, 2)}"
            for x in s.get("submissions", [])), 88)
        blocks.append((s, build(s["system"], root), hyps, [e for e in s["lab"] if e["kind"] == "test"], kids, order, subs))
    deepest = max((d for b in blocks for _, d in b[5]), default=1)
    x_claim, x_verdict = X0 + deepest * STEP + 0.3, W - 0.6  # the claim column; the verdicts end here
    room = int((x_verdict - x_claim - 0.25) * 72 / 6.4)  # characters between them at 12 pt, with room for wider fonts
    head = 1.5  # title, subtitle and key
    body = sum((1 + len(b[5])) * ROW + len(b[6]) * SUB + 0.3 for b in blocks)
    fig = plt.figure(figsize=(W, head + body))
    top = heading(fig, "Hypothesis trees: refinements indented under their parent",
                  "numbers: the order the agent made them; ✓ / ×: its edge claims true or not")
    key = dict(ls="none", ms=12, mec=ps.INK, mew=0.9)
    fig.legend(handles=[plt.Line2D([], [], marker="o", mfc=FILL["supported"], label="supported", **key),
                        plt.Line2D([], [], marker="o", mfc=FILL["refuted"], label="refuted", **key),
                        plt.Line2D([], [], marker="o", mfc=FILL["inconclusive"], label="inconclusive or untested", **key),
                        plt.Line2D([], [], marker="s", mfc="white", label="episode 2", **key),
                        plt.Line2D([], [], marker="o", mfc="white", ls="none", ms=12, mec=ps.ACCENT, mew=1.8,
                                   label="edge claims true"),
                        plt.Line2D([], [], color=ps.REST, lw=1.2, ls=(0, (2, 2)), label="rivals")],
               loc="upper left", bbox_to_anchor=(0.0, top + 0.04 / fig.get_figheight()), ncol=3, fontsize=12,
               handlelength=1.6, columnspacing=1.4)
    ax = fig.add_axes((0.01, 0, 0.97, body / (head + body)))  # inset: an axes box counts in the saved width
    ax.set_xlim(0.01 * W, 0.98 * W)
    ax.set_ylim(body, 0)  # inches from the top of the trees
    ax.axis("off")
    y = 0.15
    for s, st, hyps, tests, kids, order, subs in blocks:
        H = {h["id"]: h for h in hyps}
        pos = {"Q": (X0, y)}
        for i, (hid, d) in enumerate(order):
            pos[hid] = (X0 + d * STEP, y + (i + 1) * ROW)
        for parent, ch in kids.items():
            for c in ch:
                (x0, y0), (x1, y1) = pos[parent], pos[c]
                ax.plot([x0, x0, x1], [y0, y1, y1], color=ps.PENCIL, lw=0.9, zorder=1)
        for h in hyps:
            if h.get("rival") in pos:
                (x0, y0), (x1, y1) = pos[h["rival"]], pos[h["id"]]
                xb = min(x0, x1) - 0.15
                ax.plot([x0 - 0.1, xb, xb, x1 - 0.1], [y0, y0, y1, y1], color=ps.REST, lw=1.2, ls=(0, (2, 2)), zorder=1)
        ax.plot([X0], [y], "D", ms=12, color=ps.TITLE, zorder=3)
        ax.text(X0 + 0.2, y, f"{s['system']}: {s.get('model', '').replace('gpt-6-', '')}, {s.get('protocol')}"
                + (f", gen {s['generation']}" if s.get("generation") is not None else ""), va="center", fontsize=13,
                color=ps.TITLE, fontweight="semibold")
        for hid, _ in order:
            (x, yy), h = pos[hid], H[hid]
            mark = _truth_mark(h, st)
            ax.plot([x], [yy], "s" if h["episode"] == 2 else "o", ms=16, mfc=FILL.get(h.get("status", "open"), "white"),
                    mec=ps.ACCENT if mark == "✓" else ps.INK, mew=1.8 if mark == "✓" else 0.9, zorder=3)
            ax.text(x, yy, hid[1:], ha="center", va="center", fontsize=11, zorder=4,
                    color="white" if h.get("status") == "supported" else ps.INK)
            t = [z for z in tests if z.get("hypothesis_id") == hid]
            verdict = " · ".join(v for v in (h.get("test_type"), t[-1].get("verdict")) if v) if t else "never tested"
            ax.text(x_claim, yy, _wrap(str(h.get("claim", "")), room - len(verdict), 1), va="center", fontsize=12,
                    color=ps.INK2)
            ax.text(x_verdict, yy, verdict, ha="right", va="center", fontsize=12, color=ps.PENCIL)
            if mark:
                ax.text(x_verdict + 0.08, yy, mark, va="center", fontsize=12, fontweight="semibold",
                        color=ps.ACCENT if mark == "✓" else ps.INK)
        y += (len(order) + 0.5) * ROW + SUB / 2
        for line in subs:
            ax.text(X0 - 0.12, y, line, va="center", fontsize=11, color=ps.LABEL)
            y += SUB
        y += 0.3 + ROW / 2 - SUB / 2
    path = root / "results" / "figures" / out_name
    fig.savefig(path)
    plt.close(fig)
    return path
