"""Self-reference for agent-study 0.4: the harness reads its own record and hands it back to the agent.

  state_brief   at the start of each episode after the first: the data report that stands, the hypothesis tree so
                far (criteria, values, verdicts), the submissions and their scores, and an agenda computed from the
                record: hypotheses never tested, refutations made without an existence test, supported claims tested
                only once, pairs no hypothesis has addressed. C003/C004 traces: episodes restarted instead of building.
  self_check    the `check` tool: truth-free checks of the agent's current files on the TRAINING data (so validation
                gets no extra exposure): multi-step rollout R², stability under pushes, parsimony, graph coverage.
                C003: a chosen model diverged under a push and one-step validation R² could not see it.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from .implications import model_rollout
from .sandbox import static_check


def _macro_r2(pred_change: np.ndarray, true_change: np.ndarray) -> float:
    out = []
    for j in range(true_change.shape[1]):
        v = np.sum((true_change[:, j] - true_change[:, j].mean()) ** 2)
        if v > 0:
            out.append(1 - np.sum((true_change[:, j] - pred_change[:, j]) ** 2) / v)
    return float(np.mean(out)) if out else float("nan")


def self_check(ws: Path, st) -> str:
    lines = ["check (truth-free; training data only):"]
    model = ws / "model.py"
    if not model.exists():
        lines.append("- model.py: missing")
    elif (err := static_check(model.read_text(), required="predict")):
        lines.append(f"- model.py rejected: {err}")
    else:
        code = model.read_text()
        for h in (1, 10):
            S0, T = [], []
            for seg in st.train:
                if len(seg) <= h:
                    continue
                idx = np.arange(0, len(seg) - h, max(1, (len(seg) - h) // 150))
                S0.append(seg[idx])
                T.append(seg[idx + h])
            S0, T = np.vstack(S0), np.vstack(T)
            P = model_rollout(code, S0, h)
            lines.append(f"- rollout {h} step(s): " + ("the model fails or returns non-finite values" if P is None else
                         f"R² of the change, mean over variables = {_macro_r2(P - S0, T - S0):.3f}"))
        X = np.vstack(st.train)
        sd, span = X.std(axis=0), np.ptp(X, axis=0)
        sd[sd == 0], span[span == 0] = 1.0, 1.0
        base = X[np.linspace(0, len(X) - 1, 40).astype(int)]
        for push in (1.0, 3.0):
            d = X.shape[1]
            batch = np.vstack([base + push * sd[i] * np.eye(d)[i] for i in range(d)])
            P = model_rollout(code, batch, 10)
            if P is None:
                lines.append(f"- push of {push:g} SD on each variable, 10 steps: the model fails or diverges (non-finite)")
            else:
                growth = float(np.max(np.abs(P - batch) / span))
                lines.append(f"- push of {push:g} SD on each variable, 10 steps: largest move {growth:.2f} × the data range"
                             + (" (diverging)" if growth > 5 else ""))
    eq = ws / "equations.json"
    if eq.exists():
        try:
            eqs = json.loads(eq.read_text())
            lines.append(f"- equations.json: {sum(len(v) for v in eqs.values())} terms over {len(eqs)} equations")
        except Exception as e:  # noqa: BLE001
            lines.append(f"- equations.json does not parse: {e}")
    g = ws / "graph.json"
    if g.exists():
        try:
            edges = json.loads(g.read_text())["edges"]
            n = len(st.names)
            scores = {round(float(e.get("score", 0)), 3) for e in edges}
            lines.append(f"- graph.json: {len(edges)} of {n * (n - 1)} ordered pairs listed, {len(scores)} distinct scores "
                         "(pairs left out are claimed absent)")
        except Exception as e:  # noqa: BLE001
            lines.append(f"- graph.json does not parse: {e}")
    return "\n".join(lines)


def state_brief(lab: list[dict], subs: list[dict], names: list[str]) -> str:
    hyps = [e for e in lab if e["kind"] == "hypothesis"]
    tests = [e for e in lab if e["kind"] == "test"]
    out = ["State of this study, from your lab notebook and submissions (rendered by the harness):"]
    rep = next((e for e in lab if e["kind"] == "observation" and e.get("program")), None)
    if rep:
        out.append(f"- Data report {rep['id']} (`{rep['program']}`) stands for the whole study; do not redo it. "
                   f"It said: {str(rep.get('text', ''))[:300]}")
    if hyps:
        out.append("- Hypotheses (indented: refinements):")
        children = {}
        for h in hyps:
            children.setdefault(h.get("parent"), []).append(h)

        def walk(parent, depth):
            for h in children.get(parent, []):
                ts = [t for t in tests if t.get("hypothesis_id") == h["id"]]
                crit = f"{h['statistic'][:60]} {h['op']} {h['threshold']}" if "threshold" in h else "no criterion"
                out.append(f"  {'  ' * depth}{h['id']} [{h.get('status', 'open')}, {h.get('test_type', 'type not given')}] "
                           f"{str(h.get('claim', ''))[:140]} | {crit} | tests: "
                           + ("; ".join(f"{t.get('value', '?')} → {t.get('verdict')}" for t in ts) or "none"))
                walk(h["id"], depth + 1)
        walk(None, 0)
        orphans = [h for h in hyps if h.get("parent") and h["parent"] not in {x["id"] for x in hyps}]
        for h in orphans:
            out.append(f"  {h['id']} [{h.get('status')}] {str(h.get('claim', ''))[:140]}")
    if subs:
        out.append("- Submissions: " + "; ".join(f"#{s['id']} (episode {s['episode']}) validation R² {s['val_r2']}"
                                                 + (f", cites {', '.join(s.get('supported_by') or [])}" if s.get("supported_by") else "")
                                                 for s in subs))
    agenda = []
    never = [h["id"] for h in hyps if h.get("status") == "open"]
    if never:
        agenda.append(f"hypotheses never tested: {', '.join(never)}")
    weak_refutes = [h["id"] for h in hyps if h.get("status") == "refuted" and h.get("about")
                    and h.get("test_type") != "existence"]
    if weak_refutes:
        agenda.append(f"edge claims refuted without an existence test (a small effect is still an effect): {', '.join(weak_refutes)}")
    once = [h["id"] for h in hyps if h.get("status") == "supported"
            and sum(1 for t in tests if t.get("hypothesis_id") == h["id"]) == 1]
    if once:
        agenda.append(f"supported but tested once (replicate on other recordings or a second method): {', '.join(once)}")
    addressed = {(e.get("source"), e.get("target")) for h in hyps for e in (h.get("about") or [])}
    pairs = [(a, b) for a in names for b in names if a != b]
    untouched = [p for p in pairs if p not in addressed]
    if untouched:
        agenda.append(f"ordered pairs no hypothesis has addressed: {len(untouched)} of {len(pairs)}, e.g. "
                      + ", ".join(f"{a}→{b}" for a, b in untouched[:10]))
    if agenda:
        out.append("- Agenda (computed from the record; your choice what to take up):")
        out += [f"  - {a}" for a in agenda]
    return "\n".join(out)
