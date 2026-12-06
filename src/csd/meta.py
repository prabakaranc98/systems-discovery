"""The meta-loop: an analyst agent reads a generation's record and proposes the next generation's setup.

  discovery loop   an agent studies one system over episodes (study.run_study)
  generation       a setup (protocol + the agent's system prompt) run as a campaign over the five systems
  meta-loop        after a generation, the analyst reads its evidence pack and writes a diagnosis and changes;
                   prompt changes are applied to make the next generation; rule and tool changes need code and are
                   listed for a person to approve

Guards (Goodhart, and the bitter lesson):
  - the analyst sees full diagnostics only for TRAINING systems; EV and climate are held out and judge each
    generation on systems the analyst never studied
  - the evidence pack is raw records, not conclusions
  - an added prompt line that names any system's variables or domain is rejected (method changes only)
  - analyst spend is recorded and counts against the model ledger (configs/budgets.toml)
"""
from __future__ import annotations

import difflib
import json
import re
import time
from pathlib import Path

TRAINING = ["particles", "grid", "biology"]
HELD_OUT = ["ev", "climate"]
DOMAIN_WORDS = ["niño", "nino", "enso", "el niño", "la niña", "dream4", "swing", "double well", "double-well", "duffing", "phase angle",
                "battery", "vehicle", "gene", "knockout", "warm water", "trade wind", "southern oscillation", "bus", "grid", "particle"]

ANALYST = """You are the analyst of a discovery system. A discovery agent studies one dynamical system at a time from its time
series. Over two episodes it writes scripts in a sandbox, records observations, hypotheses (with pre-registered criteria)
and tests in a lab notebook, and submits a causal graph, equations and a model. It sees only validation R². Its setup is
the system prompt below plus fixed protocol rules.

You get the evidence pack of one generation: raw records from the training systems, with the truth the agent never saw.
Your job is to improve the SETUP, so that the next generation discovers more and verifies itself better on systems you
have not seen.

What to chase. Not validation R²: it rewarded curve fits (a biology model with per-gene thresholds and no causal
structure). In order:
  (a) decided, verified claims: pairs whose status was settled by a severe test (an existence test with error control,
      replicated or checked on unseen data), with supported claims true and refuted claims false;
  (b) a model whose consequences hold: it rolls out, stays stable when pushed, responds to interventions like the system;
  (c) breadth: how much of the system's structure was examined at all (hypothesis trees have been shallow: about 3
      branches, few refinements);
  (d) prediction, last.
The next generation is judged on held-out systems by these, not by any single score.

Work like a scientist:
1. Diagnose failure modes from the evidence. Cite run ids, hypothesis ids and numbers. Separate what the evidence shows
   from what you guess.
2. For each failure, find the cause in the agent's reasoning: how it chose criteria, what it tested, what it never tested,
   how it moved between episodes, how it turned evidence into graphs and equations.
3. Propose changes to the setup. Each needs a measurable predicted effect on the next generation.

Evaluate the whole setup, not only the agent's reasoning. The pack includes an audit of the setup (task definitions,
tools, protocol rules, prompts, runtime budget, evaluation), the archive of earlier generations with their scores on the
training systems, and your own track record: earlier predicted effects and whether they held. For each component, say
whether it limits the next generation, with evidence, and whether a prompt change can fix it or it needs code. Learn from
the track record: say which of your earlier predictions failed and why, before proposing more.

Choose the parent: the generation from the archive whose prompt you will edit. You need not edit the latest; choose by
the training measures and the trade-offs, and say why.

Rules:
- Method changes only. Never add facts about any particular system: no variable names, equations, edges, coefficients
  or domain knowledge. The changes must help on systems neither you nor the agent has seen.
- Prefer few, general, testable changes over many.
- Kinds of change: "prompt" (edits to the agent's system prompt; applied automatically), "rule" (a protocol check the
  harness should enforce), "tool" (a new or changed tool), "budget" (episodes, steps). Rules, tools and budget need
  code and a person's approval.

- Every change names one measure it should move and the direction, from: "supported claims true", "refuted claims false",
  "graph AUROC, training", "causal check, training", "roots per study", "hypotheses per study", "refusals per study",
  "submissions per study". The next generation scores it automatically.
- Prompt length is a cost: the prompt has grown each generation while hypotheses per study fell. Prefer replacing text to
  adding it.

Return only JSON:
{"component_assessment": [{"component": "tasks|tools|rules|prompt|runtime|evaluation|meta-loop", "limiting": true,
                           "evidence": "...", "fix": "prompt|code|none"}],
 "track_record": "what your earlier predictions show about your own judgment",
 "parent": <generation number>, "parent_reason": "...",
 "diagnosis": [{"failure": "...", "evidence": "...", "cause": "..."}],
 "changes": [{"kind": "prompt|rule|tool|budget", "change": "...", "why": "...", "metric": "...", "direction": "up|down",
              "predicted_effect": "..."}],
 "revised_prompt": "the agent's full system prompt for the next generation, edited from the parent's"}

The revised prompt must keep the tokens <<submissions>> and <<allowed_imports>> exactly once each, and keep every
section the agent needs (protocol, tools, workspace, files to submit with their formats)."""


def _raw(prompt: str) -> str:
    """Agent prompt as stored (format-escaped) to the form the analyst edits: single braces, <<placeholders>>."""
    return (prompt.replace("{submissions}", "<<submissions>>").replace("{allowed_imports}", "<<allowed_imports>>")
            .replace("{{", "{").replace("}}", "}"))


def _cooked(raw: str) -> str:
    return (raw.replace("{", "{{").replace("}", "}}").replace("<<submissions>>", "{submissions}")
            .replace("<<allowed_imports>>", "{allowed_imports}"))


def _leaks(parent_raw: str, child_raw: str, names: set[str]) -> list[str]:
    added = [line[1:] for line in difflib.ndiff(parent_raw.splitlines(), child_raw.splitlines()) if line.startswith("+ ")]
    bad = []
    for line in added:
        low = line.lower()
        hits = [w for w in DOMAIN_WORDS if w in low] + [n for n in names if re.search(rf"\b{re.escape(n)}\b", line)]
        if hits:
            bad.append(f"{line.strip()[:120]}  (names: {', '.join(sorted(set(hits)))})")
    return bad


def _num(v) -> str:
    """Numbers for the analyst: 3 significant figures, exponent kept. (gen-1, first try: cutting strings to 8 characters
    turned 1.0e-12 into "1.008348" and the analyst diagnosed impossible p-values that did not exist.)"""
    try:
        return f"{float(v):.3g}"
    except (TypeError, ValueError):
        return "?"


def _refusals(refusals: list[dict]) -> str:
    """All refusals, counted by kind and reason. (gen-2 review: listing the first six made the analyst report 5 refusals
    where the agent had 13.)"""
    if not refusals:
        return "none"
    counts: dict[str, int] = {}
    for x in refusals:
        key = f"[{x.get('kind')}] {str(x.get('reason', ''))[:80]}"
        counts[key] = counts.get(key, 0) + 1
    return f"{len(refusals)} in all: " + "; ".join(f"{n}× {k}" for k, n in sorted(counts.items(), key=lambda kv: -kv[1]))


def evidence(root: Path, campaign: str, training: list[str] | None = None) -> str:
    from .study import build
    rec = json.loads((root / "results" / "campaigns" / f"{campaign}.json").read_text())
    imp_f = root / "results" / "studies" / "implications.json"
    imp = {r["run_id"]: r for r in json.loads(imp_f.read_text())} if imp_f.exists() else {}
    md = [f"# Evidence pack: {campaign}", "",
          "Training systems only. Held-out systems are not shown. Scores: graph AUROC against the true graph; equation term "
          "precision/recall; causal check: interventional R² under a 3 SD push (particles, grid; 1 = perfect, VAR(1) gets "
          "0.30 on particles and 0.99 on grid) or correlation with measured knockouts (biology; VAR(1) 0.02).", ""]
    for r in rec["rows"]:
        if r["system"] not in (training or TRAINING) or r.get("error"):
            continue
        s = json.loads((root / "runs" / r["run_id"] / "summary.json").read_text())
        st = build(s["system"], root)
        idx = {n: i for i, n in enumerate(st.names)}
        hyps_ = [e for e in s["lab"] if e["kind"] == "hypothesis"]
        depth = {}
        for h in hyps_:
            depth[h["id"]] = depth.get(h.get("parent"), -1) + 1 if h.get("parent") in depth else 0
        tr = root / "runs" / r["run_id"] / "trace.jsonl"
        calls = [json.loads(x) for x in tr.read_text().splitlines() if '"type": "call"' in x] if tr.exists() else []
        from .hypqual import study_quality
        q = study_quality(root, root / "runs" / r["run_id"], st) or {}
        md += [f"## {s['system']}, replicate {r['rep']} (`{s['run_id']}`)", "",
               f"Testing quality: decision precision {_num(q.get('decision_precision'))}, coherence (graph agrees with "
               f"verdicts) {_num(q.get('coherence'))}, coverage {_num(q.get('coverage'))}, right minus wrong decisions "
               f"{q.get('net_correct')}, by test: {q.get('trajectory')}.", "",
               f"Generation: {q.get('hypotheses')} hypotheses; edge claims right before testing {_num(q.get('gen_precision'))} "
               f"(chance {_num(q.get('gen_chance'))}); claims asserting absence {_num(q.get('absent_claims'))}; with a rival "
               f"{_num(q.get('rivals'))}; re-claim a settled pair {_num(q.get('already_settled'))}; never tested "
               f"{_num(q.get('never_tested'))}; tested but undecided {_num(q.get('undecided'))}. Tests: right claims supported "
               f"{_num(q.get('test_sensitivity'))}, wrong claims refuted {_num(q.get('test_specificity'))} (counts {q.get('sdt')}).", "",
               f"Tree: {len(hyps_)} hypotheses, {sum(1 for h in hyps_ if not h.get('parent'))} roots, max depth "
               f"{max(depth.values(), default=0)}; calls: {len(calls)} ({sum(1 for c in calls if c['tool'] == 'bash')} bash, "
               f"{sum(1 for c in calls if c['tool'] == 'check')} check, {sum(1 for c in calls if c['tool'] == 'submit')} submit).", "",
               f"Spent ${s['spent_usd']:.3f}; {len(s['submissions'])} submissions; refusals: {_refusals(s.get('refusals', []))}", ""]
        md += ["| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |", "|---|---|---|---|---|---|---|---|---|"]
        tests = [e for e in s["lab"] if e["kind"] == "test"]
        for h in [e for e in s["lab"] if e["kind"] == "hypothesis"]:
            t = [x for x in tests if x.get("hypothesis_id") == h["id"]]
            ok = n = 0
            for e in h.get("about") or []:
                i, j = idx.get(e.get("source")), idx.get(e.get("target"))
                if i is None or j is None or i == j or h.get("status") not in ("supported", "refuted"):
                    continue
                right = bool(e["present"]) == bool(st.truth[i, j])
                ok, n = ok + (right if h["status"] == "supported" else not right), n + 1
            crit = f"{h.get('statistic', '')[:70]} {h.get('op', '')} {_num(h.get('threshold'))}"
            md.append(f"| {h['id']} | {h['episode']} | {h.get('parent') or ''} | {h.get('test_type', '')} | {str(h.get('claim', ''))[:130]} | "
                      f"{crit} | {'; '.join(_num(x.get('value')) for x in t) or '–'} | {h.get('status')} | {f'{ok}/{n}' if n else '–'} |")
        m = imp.get(s["run_id"]) or {}
        md += ["", "| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |", "|---|---|---|---|---|---|---|"]
        for x in s["submissions"]:
            t = x.get("truth") or {}
            im = next((y for y in m.get("submissions", []) if y["id"] == x["id"]), {})
            causal = im.get("h10_push3sd", im.get("ko_corr"))
            terms = t.get("terms") or {}
            md.append(f"| #{x['id']}{' (chosen)' if x['id'] == s.get('chosen') else ''} | {x['episode']} | {x['val_r2']} | "
                      f"{_num(t.get('graph_auroc'))} | "
                      f"{'–' if not terms else f'{terms.get('precision', 0):.2f} / {terms.get('recall', 0):.2f}'} | {causal} | "
                      f"{str(x.get('hypothesis', ''))[:160]} |")
        md.append("")
    return "\n".join(md)


def archive(root: Path) -> str:
    """Earlier generations with their TRAINING measures only (held-out columns are never shown to the analyst)."""
    from .generations import _campaigns, _metrics
    md = ["## Archive of generations (training systems only)", "",
          "| gen | supported claims true | refuted claims false | graph AUROC | causal check | hypotheses · roots · depth | prompt words |",
          "|---|---|---|---|---|---|---|"]
    for g, camp in _campaigns(root).items():
        m = _metrics(root, camp)
        pf = root / ("prompts/study_structured_0.4.md" if g == 0 else f"results/generations/gen-{g}/prompt.md")
        f = lambda v: "–" if v is None else f"{v:.2f}"  # noqa: E731
        md.append(f"| {g} | {f(m['supported true'])} | {f(m['refuted false'])} | {f(m['AUROC train'])} | {f(m['causal train'])} | "
                  f"{f(m['hypotheses'])} · {f(m['roots'])} · {f(m['max depth'])} | {len(pf.read_text().split()) if pf.exists() else '–'} |")
    return "\n".join(md) + "\n"


def setup_and_record(root: Path) -> str:
    out = []
    ha = root / "results" / "HARNESS_AUDIT.md"
    if ha.exists():
        out.append("## Setup audit\n\n" + ha.read_text().split("\n", 2)[2])
    sb = root / "results" / "generations" / "predictions.json"
    if sb.exists():
        out.append("## Your track record: predicted effects and outcomes\n\n" + "\n".join(
            f"- gen {p['generation']}: {p['change']} → {p['metric']} {p['direction']}: {p['before']} → {p['after']} ({p['outcome']})"
            for p in json.loads(sb.read_text())))
    return "\n\n".join(out)


def analyze(root: Path, campaign: str, gen: int, llm, parent_prompt: Path, candidates: dict[int, Path] | None = None) -> Path:
    from .study import build
    out = root / "results" / "generations" / f"gen-{gen}"
    out.mkdir(parents=True, exist_ok=True)
    ev = evidence(root, campaign)
    (out / "evidence.md").write_text(ev)
    candidates = candidates or {gen - 1: parent_prompt}
    prompts = "\n\n".join(f"## Prompt of generation {g}\n\n{_raw(p.read_text())}" for g, p in sorted(candidates.items()))
    extra = archive(root) + "\n" + setup_and_record(root)
    (out / "evidence.md").write_text(ev + "\n\n" + extra)
    user = f"{prompts}\n\n---\n\n{ev}\n\n---\n\n{extra}"
    t0 = time.perf_counter()
    reply = llm.complete(ANALYST, user)
    text = reply.text.strip()
    (out / "analyst_raw.txt").write_text(text)  # saved before any parsing: a paid call is never lost
    m = re.search(r"\{.*\}", text, flags=re.S)
    record = {"generation": gen, "parent_prompt": str(parent_prompt.relative_to(root)), "evidence_from": campaign,
              "model": llm.model, "spent_usd": round(reply.cost_usd, 5), "tokens_in": reply.input_tokens,
              "tokens_out": reply.output_tokens, "seconds": round(time.perf_counter() - t0, 1)}
    try:
        prop = json.loads(m.group(0)) if m else {}
    except json.JSONDecodeError as e:
        prop = {}
        record["error"] = f"analyst output is not JSON: {e}"
    chosen = prop.get("parent")
    if chosen in candidates:
        parent_prompt = candidates[chosen]
    parent_raw = _raw(parent_prompt.read_text())
    record["parent_generation"], record["parent_reason"] = chosen, prop.get("parent_reason")
    record["parent_prompt"] = str(parent_prompt.relative_to(root))
    child_raw = prop.get("revised_prompt") or ""
    names = {n for k in ("particles", "grid", "ev", "biology", "climate") for n in build(k, root).names}
    problems = []
    if not child_raw:
        problems.append("no revised prompt")
    else:
        for tok in ("<<submissions>>", "<<allowed_imports>>"):
            if child_raw.count(tok) != 1:
                problems.append(f"{tok} must appear exactly once")
        problems += [f"leak: {x}" for x in _leaks(parent_raw, child_raw, names)]
    record["prompt_problems"] = problems
    if child_raw and not problems:
        (out / "prompt.md").write_text(_cooked(child_raw))
        record["prompt"] = str((out / "prompt.md").relative_to(root))
        diff = "\n".join(difflib.unified_diff(parent_raw.splitlines(), child_raw.splitlines(), "parent", f"gen-{gen}", lineterm=""))
        (out / "prompt.diff").write_text(diff)
    (out / "analysis.json").write_text(json.dumps({**record, "proposal": {k: v for k, v in prop.items() if k != "revised_prompt"}},
                                                  indent=1))
    render_feedback(out)
    return out


def render_feedback(out: Path) -> Path:
    """feedback.md from analysis.json alone, so a generation's feedback can be re-rendered without a new analyst call."""
    a = json.loads((out / "analysis.json").read_text())
    prop, problems, gen = a.get("proposal") or {}, a.get("prompt_problems") or [], a.get("generation")
    fb = [f"# Generation {gen}: the analyst's feedback", "",
          f"Analyst `{a.get('model')}` read the evidence pack of `{a.get('evidence_from')}` ([evidence.md](evidence.md); training "
          f"systems only). Cost ${a.get('spent_usd', 0):.3f}. Prompt changes: "
          + ("applied: [prompt.md](prompt.md), [prompt.diff](prompt.diff)." if not problems else "**not applied**: " + "; ".join(problems)), ""]
    if prop.get("component_assessment"):
        fb += ["## The setup, component by component", "", "| component | limiting | evidence | fix |", "|---|---|---|---|"]
        fb += [f"| {c.get('component')} | {'**yes**' if c.get('limiting') else 'no'} | {c.get('evidence', '')} | {c.get('fix', '')} |"
               for c in prop["component_assessment"]]
        fb.append("")
    if prop.get("track_record"):
        fb += ["## Its own track record", "", prop["track_record"], ""]
    if "parent" in prop:
        fb += [f"**Parent:** generation {prop.get('parent')}. {prop.get('parent_reason', '')}", ""]
    fb += ["## Diagnosis", ""]
    for d in prop.get("diagnosis", []):
        fb += [f"- **{d.get('failure', '')}**", f"  - evidence: {d.get('evidence', '')}", f"  - cause: {d.get('cause', '')}"]
    fb += ["", "## Changes", "", "| kind | change | why | measure, direction | predicted effect | applied |", "|---|---|---|---|---|---|"]
    for c in prop.get("changes", []):
        applied = ("yes (prompt)" if not problems else "no") if c.get("kind") == "prompt" else "needs code and your approval"
        fb.append(f"| {c.get('kind')} | {c.get('change', '')} | {c.get('why', '')} | {c.get('metric', '–')}, {c.get('direction', '–')} | "
                  f"{c.get('predicted_effect', '')} | {applied} |")
    path = out / "feedback.md"
    path.write_text("\n".join(fb) + "\n")
    return path
