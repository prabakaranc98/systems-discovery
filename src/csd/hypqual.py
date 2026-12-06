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


HIDDEN_CAUSE = re.compile(r"hidden|latent|unobserved|unmeasured|common (cause|driver)|confound", re.I)


def _pairs(h: dict, idx: dict) -> list[tuple[int, int, bool]]:
    out = []
    for e in h.get("about") or []:
        i, j = idx.get(e.get("source")), idx.get(e.get("target"))
        if i is not None and j is not None and i != j:
            out.append((i, j, bool(e.get("present"))))
    return out


KINDS = ["indirect, through observed variables", "reversed", "shared observed cause", "no observed path"]


def _kind(T, reach, i: int, j: int) -> str:
    """How a wrong 'i drives j' claim relates to the true graph."""
    if T[j, i]:
        return "reversed"
    if reach[i, j]:
        return "indirect, through observed variables"
    if any((reach[c, i] or c == i) and reach[c, j] for c in range(len(T)) if c != j):
        return "shared observed cause"
    return "no observed path"


def study_quality(root: Path, run_dir: Path, st) -> dict | None:
    """Replays a study's lab notebook in the order it was written. Hypotheses are scored when made (generation);
    tests when decided (testing)."""
    s = json.loads((run_dir / "summary.json").read_text())
    lab = s.get("lab") or []
    H = {e["id"]: e for e in lab if e["kind"] == "hypothesis"}
    T = [e for e in lab if e["kind"] == "test"]
    if not H:
        return None
    idx = {n: i for i, n in enumerate(st.names)}
    n = len(st.names)
    mask = st.labeled if st.labeled is not None else ~np.eye(n, dtype=bool)
    base = float(st.truth[mask].mean()) if mask.any() else None
    Tr = st.truth.astype(bool)
    reach = Tr.copy()
    for _ in range(n):
        reach = reach | ((reach.astype(int) @ Tr.astype(int)) > 0)
    kinds = {"supported": {}, "refuted": {}}  # wrong "link exists" claims, by how they relate to the true graph
    # generation state
    seen, claims_on = set(), {}
    gen_right, gen_expect, repeats, settled, edge_bearing = [], [], 0, 0, 0
    # testing state
    decided, traj, right_seq = {}, [0], []
    sdt = {"tp": 0, "fn": 0, "fp": 0, "tn": 0}  # claim right/wrong (before the test) x verdict supported/refuted
    named_hidden, named_hidden_untested = 0, 0
    last: dict[str, list[bool]] = {}
    for e in lab:
        if e["kind"] == "hypothesis":
            ps = _pairs(e, idx)
            if not ps:
                continue
            edge_bearing += 1
            repeats += all(c in seen for c in ps)
            settled += all(decided.get((i, j)) == p for i, j, p in ps)
            for i, j, p in ps:
                seen.add((i, j, p))
                claims_on.setdefault((i, j), set()).add(p)
                if mask[i, j]:
                    gen_right.append(p == bool(st.truth[i, j]))
                    gen_expect.append(base if p else 1 - base)
            continue
        if e["kind"] != "test":
            continue
        h = H.get(e.get("hypothesis_id"), {})
        v = e.get("verdict")
        if v not in ("supported", "refuted"):
            traj.append(traj[-1])
            continue
        ps = _pairs(h, idx)
        if v == "supported" and HIDDEN_CAUSE.search(f"{e.get('alternatives') or ''} {h.get('alternatives') or ''}") and ps:
            named_hidden += 1
            named_hidden_untested += not any(len(claims_on.get((i, j), ())) > 1 for i, j, _ in ps)
        step, oks = 0, []
        for i, j, p in ps:
            claim_present = p if v == "supported" else not p
            decided[(i, j)] = claim_present
            if mask[i, j] and p and not Tr[i, j]:
                k = _kind(Tr, reach, i, j)
                kinds[v][k] = kinds[v].get(k, 0) + 1
            if mask[i, j]:
                right_claim = p == bool(st.truth[i, j])
                sdt[("tp" if v == "supported" else "fn") if right_claim else ("fp" if v == "supported" else "tn")] += 1
                ok = claim_present == bool(st.truth[i, j])
                right_seq.append(ok)
                oks.append(ok)
                step += 1 if ok else -1
        last[e.get("hypothesis_id")] = oks  # the hypothesis's latest decision, on the pairs that have truth
        traj.append(traj[-1] + step)
    tested = {t.get("hypothesis_id") for t in T}
    decisive = {t.get("hypothesis_id") for t in T if t.get("verdict") in ("supported", "refuted")}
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
    rivals = {h["id"] for h in H.values() if h.get("rival") in H} | {h["rival"] for h in H.values() if h.get("rival") in H}
    n_claims = sum(len(c) for c in claims_on.values())
    true_edges = {(i, j) for i, j in zip(*np.where(mask & st.truth.astype(bool)))}
    sens = sdt["tp"] / (sdt["tp"] + sdt["fn"]) if sdt["tp"] + sdt["fn"] else None
    spec = sdt["tn"] / (sdt["tn"] + sdt["fp"]) if sdt["tn"] + sdt["fp"] else None
    out = {"run_id": s["run_id"], "system": s["system"], "protocol": s.get("protocol"), "model": s.get("model"),
           "generation": s.get("generation"), "campaign": None, "hypotheses": len(H), "tests": len(T),
           # generation, truth-free
           "edge_bearing": edge_bearing / len(H),
           "falsifiable": float(np.mean(["threshold" in h for h in H.values()])),
           "never_tested": sum(1 for k in H if k not in tested) / len(H),
           "undecided": sum(1 for k in H if k in tested and k not in decisive) / len(H),
           "repeats": repeats / edge_bearing if edge_bearing else None,
           "already_settled": settled / edge_bearing if edge_bearing else None,
           "absent_claims": sum(1 for c in claims_on.values() for p in c if not p) / n_claims if n_claims else None,
           "rivals": len(rivals) / len(H),
           "competing_pairs": sum(1 for c in claims_on.values() if len(c) > 1) / len(claims_on) if claims_on else None,
           "named_hidden_untested": named_hidden_untested / named_hidden if named_hidden else None,
           # generation, against the truth
           "gen_precision": float(np.mean(gen_right)) if gen_right else None,
           "gen_chance": float(np.mean(gen_expect)) if gen_expect else None,
           "gen_claims": len(gen_right), "gen_right_n": int(sum(gen_right)), "gen_chance_sum": float(sum(gen_expect)),
           "gen_recall": len({(i, j) for (i, j), c in claims_on.items() if True in c} & true_edges) / len(true_edges)
           if true_edges else None,
           # testing
           "sdt": sdt, "wrong_kinds": kinds, "test_sensitivity": sens, "test_specificity": spec,
           "test_discrimination": sens + spec - 1 if sens is not None and spec is not None else None,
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
    out["gen_lift"] = out["gen_precision"] - out["gen_chance"] if gen_right else None
    # where each hypothesis ended: never tested, tested but undecided, decided with nothing to check, decided right or wrong
    out["outcomes"] = {"never tested": sum(1 for k in H if k not in tested),
                       "undecided": sum(1 for k in H if k in tested and k not in decisive),
                       "no truth to check": sum(1 for k in decisive if k in H and not last.get(k)),
                       "decided right": sum(1 for k in decisive if k in H and last.get(k) and np.mean(last[k]) >= 0.5),
                       "decided wrong": sum(1 for k in decisive if k in H and last.get(k) and np.mean(last[k]) < 0.5)}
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
            st = cache.setdefault(s["system"], build(s["system"], root, data=False))  # truth only: no simulation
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


OUTCOMES = ["decided right", "decided wrong", "no truth to check", "undecided", "never tested"]
FREE_SIGNALS = ["never_tested", "undecided", "repeats", "already_settled", "absent_claims", "rivals", "falsifiable",
                "coherence", "coverage", "tests_per_decision", "replicated", "out_of_sample", "refine_after_failure"]


def pooled(g: list[dict]) -> dict:
    """Totals over a group of studies (pairs and hypotheses pooled), so small studies do not dominate."""
    sdt = {k: sum(r["sdt"][k] for r in g) for k in ("tp", "fn", "fp", "tn")}
    dec = sum(sdt.values())
    claims = sum(r["gen_claims"] for r in g)
    hyps = sum(r["hypotheses"] for r in g)
    out = {"studies": len(g), "hypotheses": hyps, "claims": claims, "decided": dec,
           "gen_precision": sum(r["gen_right_n"] for r in g) / claims if claims else None,
           "gen_chance": sum(r["gen_chance_sum"] for r in g) / claims if claims else None,
           "claims_right_decided": (sdt["tp"] + sdt["fn"]) / dec if dec else None,
           "decisions_right": (sdt["tp"] + sdt["tn"]) / dec if dec else None,
           "testing_value": (sdt["tn"] - sdt["fn"]) / dec if dec else None,
           "sensitivity": sdt["tp"] / (sdt["tp"] + sdt["fn"]) if sdt["tp"] + sdt["fn"] else None,
           "specificity": sdt["tn"] / (sdt["tn"] + sdt["fp"]) if sdt["tn"] + sdt["fp"] else None, "sdt": sdt,
           "outcomes": {k: sum(r["outcomes"][k] for r in g) / hyps if hyps else None for k in OUTCOMES},
           "wrong_kinds": {v: {k: sum(r["wrong_kinds"][v].get(k, 0) for r in g) for k in KINDS} for v in ("supported", "refuted")}}
    for k in ("absent_claims", "rivals", "competing_pairs", "repeats", "already_settled", "never_tested", "undecided",
              "gen_recall", "named_hidden_untested"):
        v = [r[k] for r in g if r.get(k) is not None]
        out[k] = float(np.mean(v)) if v else None
    return out


def boot(g: list[dict], key: str, n: int = 1000):
    """95% interval of a pooled measure, resampling studies."""
    rng = np.random.default_rng(0)
    vals = [pooled([g[i] for i in rng.integers(0, len(g), len(g))])[key] for _ in range(n)]
    vals = [v for v in vals if v is not None]
    return (float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))) if len(vals) > n // 2 else (None, None)


def _groups(rows):
    for name, pred in GROUPS:
        for label, sysset in (("observed", lambda x: x not in HIDDEN), ("hidden", lambda x: x in HIDDEN)):
            g = [r for r in rows if pred(r) and sysset(r["system"])]
            if g:
                yield name, label, g
    yield "all setups", "observed", [r for r in rows if r["system"] not in HIDDEN]
    yield "all setups", "hidden", [r for r in rows if r["system"] in HIDDEN]


def _figures(root: Path, rows: list[dict]) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from . import plotstyle as ps
    ps.use()
    figs = root / "results" / "figures"
    groups = [(n, lab, g) for n, lab, g in _groups(rows) if len(g) >= 4]
    # 1. where hypotheses go
    colors = {"decided right": ps.RIGHT, "decided wrong": ps.WRONG, "no truth to check": "#9da293", "undecided": "#cfd3c7",
              "never tested": "#ffffff"}
    panels = [("Fully observed systems", "observed"), ("Hidden-variable systems", "hidden")]
    sizes = [sum(1 for _, lab, _ in groups if lab == p) for _, p in panels]
    fig, axes = plt.subplots(2, 1, figsize=(ps.WIDTH, 0.42 * sum(sizes) + 2.3), gridspec_kw={"height_ratios": sizes})
    for ax, (title, which) in zip(axes, panels):
        gs = [(n, g) for n, lab, g in groups if lab == which][::-1]
        for y, (n, g) in enumerate(gs):
            o, left = pooled(g)["outcomes"], 0.0
            for k in OUTCOMES:
                v = o[k] or 0
                ax.barh(y, v, left=left, height=0.62, color=colors[k], edgecolor="white" if k != "never tested" else ps.PENCIL,
                        linewidth=1.2 if k != "never tested" else 0.8, hatch="///" if k == "never tested" else None)
                if v >= 0.09 and k in ("decided right", "decided wrong"):
                    ax.text(left + v / 2, y, f"{v:.0%}", ha="center", va="center", fontsize=11,
                            color="white" if k == "decided right" else ps.INK)
                left += v
        ax.set_yticks(range(len(gs)), [f"{n} ({len(g)})" for n, g in gs], fontsize=12)
        for tl in ax.get_yticklabels():
            tl.set_fontweight("semibold" if tl.get_text().startswith("all setups") else "normal")
        ax.set_xlim(0, 1)
        ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))
        ax.set_title(title)
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y", length=0)
    axes[-1].set_xlabel("share of the hypotheses each setup generated")
    handles = [matplotlib.patches.Patch(facecolor=colors[k], edgecolor=ps.PENCIL if k == "never tested" else colors[k],
                                        hatch="///" if k == "never tested" else None, label=k) for k in OUTCOMES]
    top = ps.title(fig, "Where the hypotheses go")
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.01, top), ncol=3, fontsize=11, handlelength=1.2,
               columnspacing=1.2)
    fig.tight_layout(rect=(0, 0, 1, top - 0.55 / fig.get_figheight()))
    fig.savefig(figs / "hypothesis_outcomes.svg")
    plt.close(fig)
    # 2. does testing improve on the claims? claims right before testing -> decisions right after
    fig, axes = plt.subplots(2, 1, figsize=(ps.WIDTH, 0.42 * sum(sizes) + 1.9), gridspec_kw={"height_ratios": sizes}, sharex=True)
    for ax, (title, which) in zip(axes, panels):
        gs = [(n, g) for n, lab, g in groups if lab == which][::-1]
        for y, (n, g) in enumerate(gs):
            P = pooled(g)
            a, b = P["claims_right_decided"], P["decisions_right"]
            if a is None:
                continue
            c = ps.RIGHT if b >= a else ps.WRONG
            ax.annotate("", (b, y), (a, y), arrowprops={"arrowstyle": "-|>", "color": c, "lw": 2.2, "shrinkA": 5, "shrinkB": 3,
                                                         "mutation_scale": 14})
            ax.plot([a], [y], "o", ms=8, mfc="white", mec=ps.INK, mew=1.6, zorder=3)
            ax.text(max(a, b) + 0.025, y, f"{b - a:+.2f}", va="center", fontsize=11, color=ps.INK)
        ax.set_yticks(range(len(gs)), [f"{n} ({len(g)})" for n, g in gs], fontsize=12)
        for tl in ax.get_yticklabels():
            tl.set_fontweight("semibold" if tl.get_text().startswith("all setups") else "normal")
        ax.set_xlim(0.2, 1.08)
        ax.set_title(title)
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y", length=0)
    axes[-1].set_xlabel("share right: open circle, the claims before testing; arrow head, the decisions after")
    top = ps.title(fig, "Does testing improve on the claims?",
                   "Green: the decisions are more accurate than the untested claims. Orange: less accurate.")
    fig.tight_layout(rect=(0, 0, 1, top))
    fig.savefig(figs / "hypothesis_testing.svg")
    plt.close(fig)
    # 3. direction within a study, three setups highlighted
    fig, axes = plt.subplots(2, 1, figsize=(ps.WIDTH, 6.4), sharex=True)
    hi = dict(zip(["Sol 0.3/0.4", "meta gen-1", "0.4"], ps.HIGHLIGHT))
    for ax, (title, which) in zip(axes, panels):
        sysset = (lambda x: x not in HIDDEN) if which == "observed" else (lambda x: x in HIDDEN)
        for name, pred in GROUPS:
            g = [r["trajectory"] for r in rows if pred(r) and sysset(r["system"]) and len(r["trajectory"]) > 1]
            if len(g) < 2:
                continue
            L = 16
            M = np.array([(tr + [tr[-1]] * L)[:L] for tr in g], float).mean(axis=0)
            ax.plot(range(L), M, color=hi.get(name, ps.GREY), lw=2.2 if name in hi else 1.2, zorder=3 if name in hi else 2)
            if name in hi:
                ax.text(L - 0.6, M[-1], name, va="center", fontsize=11, color=hi[name])
        ax.axhline(0, color=ps.RULE, lw=1)
        ax.set_title(title)
        ax.set_xlim(0, 18.5)
        ax.set_ylabel("right − wrong")
    axes[-1].set_xlabel("tests so far, in the order the agent made them (grey: the other setups)")
    top = ps.title(fig, "Each test adds right decisions early, then little")
    fig.tight_layout(rect=(0, 0, 1, top))
    fig.savefig(figs / "hypothesis_direction.svg")
    plt.close(fig)


def _rho(rows, k, truth="decision_precision") -> str:
    v = within_system(rows, truth, k)
    return "too few" if v is None else f"{v[0]:+.2f} [{v[1]:+.2f}, {v[2]:+.2f}]"


def build(root: Path) -> Path:
    rows = all_quality(root)
    f = lambda v: "–" if v is None else f"{v:.2f}"  # noqa: E731
    pc = lambda v: "–" if v is None else f"{v:.0%}"  # noqa: E731
    ci = lambda g, k: (lambda lo, hi: "" if lo is None else f" [{lo:.2f}, {hi:.2f}]")(*boot(g, k))  # noqa: E731
    _figures(root, rows)
    obs = [r for r in rows if r["system"] not in HIDDEN]
    hid = [r for r in rows if r["system"] in HIDDEN]
    Ob, Hd = pooled(obs), pooled(hid)
    ow0 = Ob["wrong_kinds"]["supported"]
    md = ["# How the agent generates and tests hypotheses", "",
          "Generated by `uv run csd hypotheses` from every lab notebook (free; definitions in `src/csd/hypqual.py`). Each "
          "hypothesis is scored when it is made, before any test (generation), and each test when it decides (testing). "
          f"{len(rows)} studies: {len(obs)} on fully observed systems, {len(hid)} on systems with a hidden variable. "
          "Intervals are 95%, resampling studies.", "",
          "![How each hypothesis is checked](../docs/figures/hypothesis_checks.svg)", "",
          "## 1. In short", "",
          f"- **Generation is informed on fully observed systems, near chance with a hidden variable.** "
          f"{Ob['gen_precision']:.0%} of edge claims are right before any test{ci(obs, 'gen_precision')} (chance "
          f"{Ob['gen_chance']:.0%}); with a hidden variable {Hd['gen_precision']:.0%}{ci(hid, 'gen_precision')} (chance "
          f"{Hd['gen_chance']:.0%}).",
          f"- **Generation is one-sided.** {1 - Ob['absent_claims']:.0%} of claims say a link exists; a rival is recorded for "
          f"{Ob['rivals']:.0%} of hypotheses, and {Ob['competing_pairs']:.0%} of pairs are ever claimed both ways. Platt's "
          "strong inference asks for the opposite: alternatives first, then a test that separates them.",
          f"- **Tests support almost everything.** Of the wrong claims tested, {1 - Ob['specificity']:.0%} were supported "
          f"(fully observed); of the right ones, {1 - Ob['sensitivity']:.0%} were refuted. A test that supports most claims "
          "whatever their truth carries little information.",
          f"- **So testing adds nothing on fully observed systems, and helps with a hidden variable.** Decisions are right "
          f"{Ob['decisions_right']:.0%} of the time against {Ob['claims_right_decided']:.0%} for the same claims untested "
          f"({Ob['testing_value']:+.2f}{ci(obs, 'testing_value')}). With a hidden variable: {Hd['decisions_right']:.0%} against "
          f"{Hd['claims_right_decided']:.0%} ({Hd['testing_value']:+.2f}{ci(hid, 'testing_value')}).",
          f"- **Most wrong claims that pass are indirect links.** {ow0[KINDS[0]] / max(sum(ow0.values()), 1):.0%} of the wrong "
          "'link exists' claims supported on fully observed systems run through another observed variable: the test asks "
          "whether the source helps predict the target, a weaker question than the direct link the claim asserts.",
          f"- **Two-sided generation goes with better decisions; recorded rivals do not.** Within systems, studies that also "
          f"claim absence decide more accurately ({_rho(rows, 'absent_claims')}); studies with more hypotheses marked as "
          f"rivals, less ({_rho(rows, 'rivals')}). The rivals it records rarely compete on the same pair: only "
          f"{Ob['competing_pairs']:.0%} of pairs are ever claimed both ways.",
          f"- **Waste is moderate.** {Ob['never_tested']:.0%} of hypotheses are never tested and {Ob['undecided']:.0%} never "
          f"decided ({Hd['undecided']:.0%} with a hidden variable); {Ob['already_settled']:.0%} of edge hypotheses re-claim a "
          "pair already decided.", "",
          "## 2. Where the hypotheses go", "",
          "![Where the hypotheses go](figures/hypothesis_outcomes.svg)", "",
          "| setup | systems | studies | hypotheses per study | decided right | decided wrong | no truth to check | undecided | never tested |",
          "|---|---|---|---|---|---|---|---|---|"]
    for name, lab, g in _groups(rows):
        P = pooled(g)
        md.append(f"| {name} | {lab} | {len(g)} | {P['hypotheses'] / len(g):.1f} | " +
                  " | ".join(pc(P["outcomes"][k]) for k in OUTCOMES) + " |")
    md += ["", "*No truth to check:* a decided hypothesis that names no pair with a known truth (a prediction claim, or a "
           "pair the labels do not cover).", "",
           "## 3. Generation: are the hypotheses worth testing?", "",
           "Scored when each hypothesis is made. *Right before testing* compares each edge claim with the truth; *chance* is what "
           "random claims with the same mix of 'link' and 'no link' would score. *True links proposed* is the share of true "
           "links the agent ever claimed.", "",
           "| setup | systems | claims per study | right before testing | chance | true links proposed | claim absence | "
           "with a rival | re-claims a settled pair |", "|---|---|---|---|---|---|---|---|---|"]
    for name, lab, g in _groups(rows):
        P = pooled(g)
        md.append(f"| {name} | {lab} | {P['claims'] / len(g):.1f} | {f(P['gen_precision'])}{ci(g, 'gen_precision') if len(g) >= 8 else ''} | "
                  f"{f(P['gen_chance'])} | {f(P['gen_recall'])} | {pc(P['absent_claims'])} | {pc(P['rivals'])} | {pc(P['already_settled'])} |")
    md += ["", "## 4. Testing: do the tests separate right claims from wrong?", "",
           "![Does testing improve on the claims?](figures/hypothesis_testing.svg)", "",
           "Each decided claim is either right or wrong before its test, and the test either supports or refutes it. "
           "*Right claims supported* and *wrong claims refuted* are the test's sensitivity and specificity. *Testing adds* is "
           "decisions right minus the same claims right untested: positive when tests catch more wrong claims than they "
           "throw out right ones.", "",
           "| setup | systems | decided claims | right claims supported | wrong claims refuted | decisions right | testing adds |",
           "|---|---|---|---|---|---|---|"]
    for name, lab, g in _groups(rows):
        P = pooled(g)
        sd = P["sdt"]
        tv = "–" if P["testing_value"] is None else f"{P['testing_value']:+.2f}"
        md.append(f"| {name} | {lab} | {P['decided']} | {f(P['sensitivity'])} ({sd['tp']}/{sd['tp'] + sd['fn']}) | "
                  f"{f(P['specificity'])} ({sd['tn']}/{sd['tn'] + sd['fp']}) | {f(P['decisions_right'])} | "
                  f"{tv}{ci(g, 'testing_value') if len(g) >= 8 else ''} |")
    md += ["", "**Which wrong claims pass their tests.** Each wrong 'link exists' claim, by how it relates to the true graph:", "",
           "| systems | verdict | wrong claims | " + " | ".join(KINDS) + " |", "|---|---|---|" + "---|" * len(KINDS)]
    for lab, P in (("observed", Ob), ("hidden", Hd)):
        for v in ("supported", "refuted"):
            c = P["wrong_kinds"][v]
            tot = sum(c.values())
            md.append(f"| {lab} | {v} | {tot} | " + " | ".join(f"{c[k]} ({c[k] / tot:.0%})" if tot else "–" for k in KINDS) + " |")
    ow = Ob["wrong_kinds"]["supported"]
    md += ["", f"On fully observed systems most wrongly supported links are **indirect** ({ow[KINDS[0]] / max(sum(ow.values()), 1):.0%}): "
           "the source does help predict the target, through another observed variable, so a test of prediction passes while "
           "the claim (a direct link) is false. The test answers a weaker question than the claim asks."]
    nh = pooled(hid)["named_hidden_untested"]
    md += ["", f"With a hidden variable, the agent's own alternatives name an unobserved cause in most supported tests, and in "
           f"{pc(nh)} of those it never records the competing claim (no direct link) to test.", "",
           "## 5. Which signals without truth track the truth", "",
           "Spearman correlation **within systems** (ranks taken inside each system, so system difficulty does not count), "
           "with 95% bootstrap intervals. A signal that tracks the truth here can judge a setup, in the meta-loop, on tasks "
           "with no truth at all.", "",
           "| signal without truth | tracks decisions right | tracks graph AUROC |", "|---|---|---|"]
    for k in FREE_SIGNALS:
        cells = []
        for tk in ("decision_precision", "graph_auroc"):
            v = within_system(rows, tk, k)
            cells.append("too few" if v is None else f"{v[0]:+.2f} [{v[1]:+.2f}, {v[2]:+.2f}] (n {v[3]})")
        md.append(f"| {k.replace('_', ' ')} | {cells[0]} | {cells[1]} |")
    pairs = [(r["early_precision"], r["late_precision"]) for r in rows if r["early_precision"] is not None and r["late_precision"] is not None]
    e, l_ = np.array(pairs).T
    md += ["", "## 6. Direction within a study", "",
           f"Decisions right in the first half of a study's tests against the second half (n = {len(pairs)}): "
           f"{e.mean():.2f} → {l_.mean():.2f}; later better in {int((l_ > e + 1e-9).sum())}, worse in {int((l_ < e - 1e-9).sum())}, "
           f"unchanged in {int((np.abs(l_ - e) <= 1e-9).sum())}. The agent does not get more accurate as a study goes on.", "",
           "![direction](figures/hypothesis_direction.svg)", "",
           "## 7. How these are used", "",
           "- **The meta-loop** reads each training study's generation and testing lines in its evidence pack, and tracks "
           "*right claims supported*, *wrong claims refuted* and *testing adds* when it scores its own predictions.",
           "- **The agent** could be given the signals without truth that track the truth (coherence first; issue #22).",
           "- **No single number is a target** (Goodhart): every proxy here is weak to moderate, so they are diagnostics, "
           "checked again on held-out systems.", ""]
    path = root / "results" / "HYPOTHESES.md"
    path.write_text("\n".join(md))
    (root / "results" / "studies" / "hypothesis_quality.json").write_text(json.dumps(rows, indent=1, default=float))
    return path
