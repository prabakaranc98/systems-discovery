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


def tree(root: Path, campaign: str, runs, studies) -> Path:
    fig, axes = plt.subplots(len(runs), 1, figsize=(11, 1.55 * len(runs) + 0.6), squeeze=False)
    for ax, s in zip(axes[:, 0], runs):
        st = studies[s["system"]]
        hyps = [e for e in s["lab"] if e["kind"] == "hypothesis"]
        pos, depth = {}, {}
        for k, h in enumerate(hyps):
            depth[h["id"]] = depth.get(h.get("parent"), -1) + 1 if h.get("parent") in depth else 0
            pos[h["id"]] = (k, depth[h["id"]])
        for h in hyps:
            if h.get("parent") in pos:
                (x0, y0), (x1, y1) = pos[h["parent"]], pos[h["id"]]
                ax.plot([x0, x1], [y0, y1], color=ps.PENCIL, lw=0.8, zorder=1)
            if h.get("rival") in pos:
                (x0, y0), (x1, y1) = pos[h["rival"]], pos[h["id"]]
                ax.plot([x0, x1], [y0, y1], color=ps.REST, lw=0.8, ls=(0, (2, 2)), zorder=1)
        for h in hyps:
            x, y = pos[h["id"]]
            ax.plot([x], [y], "o", ms=11, mfc=FILL.get(h.get("status", "open"), "white"), mec=ps.INK, mew=0.9, zorder=2)
            ax.text(x, y + 0.42, h["id"], ha="center", va="top", fontsize=6.5, color=ps.PENCIL)
            mark = _truth_mark(h, st)
            if mark:
                ax.text(x + 0.2, y, mark, ha="left", va="center", fontsize=8,
                        color=ps.ACCENT if mark == "✓" else ps.INK, fontweight="semibold")
        ep2 = next((k for k, h in enumerate(hyps) if h["episode"] == 2), None)
        for ep in (1, 2):
            xs = [k for k, h in enumerate(hyps) if h["episode"] == ep]
            subs = [x for x in s["submissions"] if x["episode"] == ep]
            if xs and subs:
                best = max((x["val_r2"] for x in subs if x["val_r2"] is not None), default=None)
                t = max(((x.get("truth") or {}).get("graph_auroc") or 0 for x in subs), default=0)
                ax.text(max(xs) + 0.5, -0.9, f"submitted: val R² {best}, AUROC {t:.2f}", fontsize=6.5, color=ps.LABEL, ha="right")
        if ep2 is not None:
            ax.axvline(ep2 - 0.5, color=ps.RULE, lw=0.9)
        ax.set_xlim(-0.7, max(len(hyps), 1) - 0.3)
        ax.set_ylim(-1.1, max(depth.values(), default=0) + 0.8)
        ax.invert_yaxis()
        ax.axis("off")
        ax.set_title(f"{s['system']} · {s['protocol']} · {s['model']} · {len(hyps)} hypotheses", fontsize=8.5, loc="left")
    fig.suptitle(f"{campaign}: the path through the hypothesis tree (filled: supported; open: refuted; grey: inconclusive or "
                 "never tested; ✓ / ×: its edge claims true or not; rule: episode 2 starts)", x=0.01, ha="left",
                 color=ps.TITLE, fontsize=9, fontweight="semibold")
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    path = root / "results" / "figures" / f"tree_{campaign}.svg"
    fig.savefig(path)
    plt.close(fig)
    return path


def graphs(root: Path, campaign: str, runs, studies) -> Path:
    from .study import _graph_matrix
    fig, axes = plt.subplots(1, len(runs), figsize=(2.7 * len(runs), 3.1), squeeze=False)
    for ax, s in zip(axes[0], runs):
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
        ang = np.linspace(np.pi / 2, np.pi / 2 - 2 * np.pi, n, endpoint=False)
        pos = np.c_[np.cos(ang), np.sin(ang)] * 0.86
        tp = fp = fn = 0
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                true, lab, cl = st.truth[i, j], mask[i, j], claimed[i, j]
                style = None
                if cl and true and lab:
                    style, tp = dict(color=ps.INK, lw=1.0, ls="-"), tp + 1
                elif cl and lab and not true:
                    style, fp = dict(color=ps.ACCENT, lw=1.0, ls=(0, (3, 2))), fp + 1
                elif true and lab and not cl:
                    style, fn = dict(color=ps.REST, lw=0.8, ls=(0, (1, 2))), fn + 1
                if style:
                    ax.annotate("", pos[j], pos[i], arrowprops=dict(arrowstyle="-|>", shrinkA=5, shrinkB=5, mutation_scale=6,
                                                                     connectionstyle="arc3,rad=0.12", **style))
        for (x, y), name in zip(pos, st.names):
            ax.plot([x], [y], "o", ms=4.5, mfc="white", mec=ps.INK, mew=0.8, zorder=3)
            ax.text(x * 1.22, y * 1.22, name, ha="center", va="center", fontsize=6.3)
        ax.set_title(f"{s['system']}\nright {tp} · spurious {fp} · missed {fn}", fontsize=8.5)
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-1.35, 1.35)
        ax.set_aspect("equal")
        ax.axis("off")
    handles = [plt.Line2D([], [], color=ps.INK, lw=1, label="found and true"),
               plt.Line2D([], [], color=ps.ACCENT, lw=1, ls=(0, (3, 2)), label="found, not true"),
               plt.Line2D([], [], color=ps.REST, lw=1, ls=(0, (1, 2)), label="true, missed")]
    fig.legend(handles=handles, loc="upper right", ncol=3, fontsize=7.5)
    fig.suptitle(f"{campaign}: the identified graphs (edges scored at least half the top score; labeled pairs only)",
                 x=0.01, ha="left", color=ps.TITLE, fontsize=9.5, fontweight="semibold")
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    path = root / "results" / "figures" / f"graphs_{campaign}.svg"
    fig.savefig(path)
    plt.close(fig)
    return path


def sims(root: Path, campaign: str, runs, studies) -> Path:
    """Each identified system against its baselines. Top: what the model does. Bottom: the score that decides it."""
    from .implications import SUBSTEPS, model_rollout, model_trajectory, true_step
    from .systems import analysis as A
    from .systems import biology
    first = {}
    for s in runs:
        first.setdefault(s["system"], s)
    order = [k for k in ("particles", "grid", "climate", "biology", "ev") if k in first]
    fig, axes = plt.subplots(2, len(order), figsize=(3.4 * len(order), 5.8), squeeze=False)
    base_kw = dict(color=ps.PENCIL, lw=0.9, ls=(0, (3, 2)))
    for c, k in enumerate(order):
        top, bot = axes[0, c], axes[1, c]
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
            top.plot(t, T[:, j], color=ps.INK, lw=1.2, label="true (noise-free)")
            top.plot(t, V[:, j], label="VAR(1)", **base_kw)
            if M is not None:
                top.plot(t, np.clip(M[:, j], -10, 10), color=ps.ACCENT, lw=1.1, label="discovered")
            top.set_title(f"{k}: {st.names[j]}, run freely from a held-out state", fontsize=8)
            top.set_xlabel(f"time ({st.time_unit})", fontsize=8)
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
            bot.plot(hs, err["no change"], color=ps.REST, lw=0.9, label="no change")
            bot.plot(hs, err["VAR(1)"], label="VAR(1)", **base_kw)
            bot.plot(hs, err["discovered"], color=ps.ACCENT, lw=1.3, marker="o", ms=3, label="discovered")
            bot.set_xscale("log")
            bot.set_xlabel("steps ahead", fontsize=8)
            bot.set_ylabel("error vs truth (train SDs)", fontsize=8)
            i10 = hs.index(10)
            bot.set_title(f"at 10 steps: discovered {err['discovered'][i10]:.3f}, VAR(1) {err['VAR(1)'][i10]:.3f}", fontsize=8)
        elif k == "climate":
            H = st.heldout[0]
            P = model_rollout(code, H[:-6], 6) if code else None
            V = H[:-6]
            for _ in range(6):
                V = f(V)
            m = np.arange(6, len(H))
            top.plot(m, H[6:, 0], color=ps.INK, lw=1.2, label="observed")
            top.plot(m, V[:, 0], label="VAR(1)", **base_kw)
            if P is not None:
                top.plot(m, P[:, 0], color=ps.ACCENT, lw=1.1, label="discovered")
            top.set_title("climate: Niño 3.4, forecast 6 months ahead", fontsize=8)
            top.set_xlabel("months since Jan 2016", fontsize=8)
            corr = {}
            for lead in range(1, 13):
                Vl, Pl = H[:-lead], model_rollout(code, H[:-lead], lead) if code else None
                for _ in range(lead):
                    Vl = f(Vl)
                corr.setdefault("discovered", []).append(np.nan if Pl is None else np.corrcoef(Pl[:, 0], H[lead:, 0])[0, 1])
                corr.setdefault("VAR(1)", []).append(np.corrcoef(Vl[:, 0], H[lead:, 0])[0, 1])
                corr.setdefault("persistence", []).append(np.corrcoef(H[:-lead, 0], H[lead:, 0])[0, 1])
            leads = list(range(1, 13))
            bot.plot(leads, corr["persistence"], color=ps.REST, lw=0.9, label="persistence")
            bot.plot(leads, corr["VAR(1)"], label="VAR(1)", **base_kw)
            bot.plot(leads, corr["discovered"], color=ps.ACCENT, lw=1.3, marker="o", ms=3, label="discovered")
            bot.set_xlabel("lead (months)", fontsize=8)
            bot.set_ylabel("correlation with observed", fontsize=8)
            bot.set_title(f"at 6 months: discovered {corr['discovered'][5]:.2f}, VAR(1) {corr['VAR(1)'][5]:.2f}", fontsize=8)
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
            top.plot(meas, pv, "x", ms=3.5, color=ps.PENCIL, label="VAR(1)")
            if end is not None:
                pm = (end[:d] - end[d])[off]
                top.plot(meas, pm, "o", ms=3.5, mfc="none", mec=ps.ACCENT, label="discovered")
            top.set_xlabel("measured change after a knockout", fontsize=8)
            top.set_ylabel("predicted change", fontsize=8)
            top.set_title("biology: the 90 knockout effects", fontsize=8)
            cm = np.corrcoef(pm, meas)[0, 1] if end is not None and np.std(pm) > 0 else 0.0
            cv = np.corrcoef(pv, meas)[0, 1] if np.std(pv) > 0 else 0.0
            bot.bar([0, 1], [cm, cv], color=[ps.ACCENT, ps.PENCIL], width=0.5)
            bot.set_xticks([0, 1], ["discovered", "VAR(1)"])
            bot.set_ylim(-0.2, 1)
            bot.axhline(0, color=ps.PENCIL, lw=0.5)
            bot.set_ylabel("correlation with measured", fontsize=8)
            bot.set_title("discovered predicts no effect at all" if end is not None and np.std(pm) == 0
                          else f"correlation: discovered {cm:.2f}, VAR(1) {cv:.2f}", fontsize=8)
        elif k == "ev":
            Hs = max(st.heldout, key=len)
            H = Hs[:300]
            j = st.names.index("current_a")
            P = model_rollout(code, H[:-1], 1) if code else None
            V = f(H[:-1])
            dt_ = H[1:, j] - H[:-1, j]
            top.plot(np.arange(len(dt_)), dt_, color=ps.INK, lw=0.8, label="observed change")
            if P is not None:
                top.plot(np.arange(len(dt_)), P[:, j] - H[:-1, j], color=ps.ACCENT, lw=0.9, label="discovered")
            top.set_title("EV: change in current over the next second", fontsize=8)
            top.set_xlabel("seconds (held-out drive)", fontsize=8)
            Hall = np.vstack(st.heldout)
            Pa = model_rollout(code, Hall[:-1], 1) if code else None
            Va = f(Hall[:-1])
            da = Hall[1:, j] - Hall[:-1, j]
            r2 = lambda pred: 1 - np.sum((da - (pred[:, j] - Hall[:-1, j])) ** 2) / np.sum((da - da.mean()) ** 2)  # noqa: E731
            vals_ = [np.nan if Pa is None else r2(Pa), r2(Va), 0.0]
            bot.bar([0, 1, 2], vals_, color=[ps.ACCENT, ps.PENCIL, ps.REST], width=0.5)
            bot.set_xticks([0, 1, 2], ["discovered", "VAR(1)", "no change"])
            bot.set_ylim(min(-0.05, np.nanmin(vals_) - 0.05), max(0.3, np.nanmax(vals_) + 0.05))
            bot.set_ylabel("R² of the change, all held-out drives", fontsize=8)
            bot.set_title(f"discovered {vals_[0]:.2f} vs VAR(1) {vals_[1]:.2f}: levels look easy, changes are not", fontsize=7.5)
        for ax in (top, bot):
            if ax.get_legend_handles_labels()[0]:
                ax.legend(fontsize=6.5, loc="best")
    fig.suptitle(f"{campaign}: the identified systems against their baselines (replicate 0's chosen model). "
                 "Top: what the model does. Bottom: the score that decides it", x=0.01, ha="left", color=ps.TITLE,
                 fontsize=9.5, fontweight="semibold")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    path = root / "results" / "figures" / f"sims_{campaign}.svg"
    fig.savefig(path)
    plt.close(fig)
    return path


def episodes(root: Path, campaigns: list[str]) -> Path:
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.4))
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
                            lw=0.8, marker="o", ms=2.5, alpha=0.8)
    for ax, name in zip(axes, ("best validation R² so far (floor −0.5)", "graph AUROC of that submission")):
        ax.set_xticks([c * 3 + 0.5 for c in range(len(campaigns))], [c.replace("-five-systems", "").replace("-fresh", "")
                                                                     for c in campaigns], fontsize=7.5)
        ax.set_title(name, fontsize=9)
    axes[0].set_ylabel("episode 1 → episode 2")
    fig.suptitle("Episode over episode, per study (ink: improved; green: worse; grey: unchanged)", x=0.01, ha="left",
                 color=ps.TITLE, fontsize=10, fontweight="semibold")
    fig.tight_layout()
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
    """Each study's hypotheses as a tree: the question at the root, refinements under their parent, laid out so siblings
    spread and parents sit over their children. Fill: verdict. Ring and mark: were its edge claims true. Square: episode 2.
    Numbers: the order the agent created them (its traversal)."""
    from .study import build
    ps.use()
    fig, axes = plt.subplots(1, len(run_ids), figsize=(6.2 * len(run_ids), 6.4), squeeze=False)
    for ax, rid in zip(axes[0], run_ids):
        s = json.loads((root / "runs" / rid / "summary.json").read_text())
        st = build(s["system"], root)
        hyps = [e for e in s["lab"] if e["kind"] == "hypothesis"]
        tests = [e for e in s["lab"] if e["kind"] == "test"]
        kids = {}
        for h in hyps:
            kids.setdefault(h.get("parent") if h.get("parent") in {x["id"] for x in hyps} else "Q", []).append(h["id"])
        pos, nxt = {}, [0]

        def place(node, depth):
            ch = kids.get(node, [])
            if not ch:
                pos[node] = (nxt[0], depth)
                nxt[0] += 1
                return pos[node][0]
            xs = [place(c, depth + 1) for c in ch]
            pos[node] = ((min(xs) + max(xs)) / 2, depth)
            return pos[node][0]
        place("Q", 0)
        H = {h["id"]: h for h in hyps}
        for parent, ch in kids.items():
            for c in ch:
                (x0, y0), (x1, y1) = pos[parent], pos[c]
                ax.plot([x0, x0, x1, x1], [y0, (y0 + y1) / 2, (y0 + y1) / 2, y1], color=ps.PENCIL, lw=0.8, zorder=1)
        for h in hyps:
            if h.get("rival") in pos:
                (x0, y0), (x1, y1) = pos[h["rival"]], pos[h["id"]]
                ax.plot([x0, x1], [y0, y1], color=ps.REST, lw=0.9, ls=(0, (2, 2)), zorder=1)
        x, y = pos["Q"]
        ax.plot([x], [y], "D", ms=11, color=ps.TITLE, zorder=3)
        ax.text(x, y - 0.32, f"{s['system']}: {s.get('model', '').replace('gpt-6-', '')}, {s.get('protocol')}"
                + (f", gen {s['generation']}" if s.get("generation") is not None else ""), ha="center", fontsize=8.5,
                color=ps.TITLE, fontweight="semibold")
        for hid, h in H.items():
            x, y = pos[hid]
            mark = _truth_mark(h, st)
            ax.plot([x], [y], "s" if h["episode"] == 2 else "o", ms=13, mfc=FILL.get(h.get("status", "open"), "white"),
                    mec=ps.ACCENT if mark == "✓" else ps.INK, mew=1.8 if mark == "✓" else 0.9, zorder=3)
            ax.text(x, y, hid[1:], ha="center", va="center", fontsize=6.5, zorder=4,
                    color="white" if h.get("status") == "supported" else ps.INK)
            t = [z for z in tests if z.get("hypothesis_id") == hid]
            label = _wrap(str(h.get("claim", "")), 24) + (f"\n{h.get('test_type', '')} · {t[-1].get('verdict')}" if t else "\nnever tested")
            ax.text(x, y + 0.24, label + (f"  {mark}" if mark else ""), ha="center", va="top", fontsize=5.8, color=ps.INK2, zorder=4)
        subs = s.get("submissions", [])
        ax.text(0.0, -0.02, "submissions: " + "; ".join(
            f"#{x['id']} ep{x['episode']} val R² {x['val_r2']} AUROC {round((x.get('truth') or {}).get('graph_auroc') or 0, 2)}" for x in subs),
            transform=ax.transAxes, fontsize=6.5, color=ps.LABEL, va="top")
        ax.set_xlim(-0.8, max(nxt[0] - 0.2, 0.8))
        ax.set_ylim(max(p[1] for p in pos.values()) + 1.1, -0.6)
        ax.axis("off")
    fig.suptitle("Hypothesis trees: the question at the top, refinements below their parent; numbers are the order the agent made "
                 "them. Filled: supported; open: refuted; grey: inconclusive or untested; square: episode 2; green ring: its edge "
                 "claims were true", x=0.01, ha="left", color=ps.TITLE, fontsize=8.5, fontweight="semibold")
    fig.tight_layout(rect=(0, 0.02, 1, 0.95))
    path = root / "results" / "figures" / out_name
    fig.savefig(path)
    plt.close(fig)
    return path
