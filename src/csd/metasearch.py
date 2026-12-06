"""Meta-search v2: the meta-loop rebuilt around the gaps found in v1 (docs/META-LOOP-SPEC.md).

  archive      every setup ever evaluated is kept with its scores; nothing is lost when a child is worse (v1 lost gen-1's gains)
  splits       training systems (the analyst sees their evidence), selection systems (only the algorithm sees their scores),
               test systems (used once, at the end): v1 judged and reported on the same two coarse held-out systems
  noise        a setup beats another only by more than the replicate noise floor (measured: two runs of one setup differ by
               0.12 AUROC on average); v1 compared single numbers
  selection    parents are drawn from the noise-aware Pareto front on the selection systems, preferring those with fewer
               children (after the Darwin Gödel Machine); v1 always took the latest
  variation    the analyst proposes K children, each ONE change, so effects can be attributed; v1 bundled 3-4 changes
  guards       placeholders, leak check, a length budget (a child may not exceed its parent by more than 15%), and an
               automatic fact check of the numbers the analyst cites
  scoring      each child's predicted effect is held / failed / undetermined by a bootstrap interval of child minus parent
  test         at the end, the root and the front are run on the test systems: does selection transfer?
"""
from __future__ import annotations

import json
import re
import time
import tomllib
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

PRESCRIPTION = re.compile(r"p-value|\bHAC\b|bootstrap|regression|ridge|lasso|granger|equivalence|bonferroni|multiplicit|"
                          r"confidence[- ]interval|permutation|cross-validat|leave-one|e-value|\bSINDy\b|screen|omnibus|holm|"
                          r"false discovery|power(ed)?\b|nested model|information criterion", re.I)


def prescription(text: str) -> float:
    """Method terms per 1000 words: how much the prompt tells the agent HOW to work rather than what to achieve."""
    return round(1000 * len(PRESCRIPTION.findall(text)) / max(len(text.split()), 1), 1)


MEASURES = ["graph AUROC", "supported claims true", "refuted claims false", "causal check", "decision precision"]
# tracked for scoring the analyst's predictions (issue #10), not used for selection
TRACKED = {"hypotheses per study": "hyps", "roots per study": "roots", "never tested per study": "never",
           "decided pairs per study": "decided", "submissions per study": "subs",
           # hypothesis-testing quality (results/HYPOTHESES.md): coherence is truth-free and tracks verdict accuracy
           "coherence": "coh", "net correct decisions per study": "net",
           # hypothesis generation and the tests' discrimination (results/HYPOTHESES.md §3-4)
           "claims right before testing": "genp", "wrong claims refuted": "spec", "testing adds": "tadd",
           "claims asserting absence": "absent"}
NOISE = {"graph AUROC": 0.06, "supported claims true": 0.05, "refuted claims false": 0.10, "causal check": 0.10,
         "decision precision": 0.10}  # half the mean replicate difference (decision precision: 0.198 over 72 pairs)  # half the replicate spread


@dataclass
class Spec:
    name: str
    training: list[str]
    selection: list[str]
    test: list[str]
    root_prompt: str
    seeds: dict = field(default_factory=dict)          # {"gen-1": {"prompt": ..., "training_campaign": ...}}
    root_training_campaign: str | None = None
    replicates: int = 2
    children: int = 2
    generations: int = 2
    budget_usd: float = 6.0
    analyst: str = "gpt-6-luna"   # D-018: Luna for both loops for now
    model: str | None = None
    workers: int = 10
    budget_per_study: float = 0.12   # Luna studies: mean $0.055, max $0.11 (n = 177); the harness stops a study at this cap
    test_replicates: int | None = None


def load_spec(path: Path) -> Spec:
    return Spec(**tomllib.loads(path.read_text())["metasearch"])


# ---------------------------------------------------------------- measures

def _implications(root: Path, run_ids: list[str]) -> dict:
    from .implications import score_run
    f = root / "results" / "studies" / "implications.json"
    rows = json.loads(f.read_text()) if f.exists() else []
    have = {r["run_id"] for r in rows}
    for rid in run_ids:
        if rid not in have and (r := score_run(root / "runs" / rid, root)):
            rows.append(r)
    f.write_text(json.dumps(rows, indent=1, default=float))
    return {r["run_id"]: r for r in rows}


def studies(root: Path, campaigns: list[str]) -> list[dict]:
    rows = []
    for c in campaigns:
        rows += [r for r in json.loads((root / "results" / "campaigns" / f"{c}.json").read_text())["rows"] if not r.get("error")]
    imp = _implications(root, [r["run_id"] for r in rows])
    from .hypqual import study_quality
    from .study import build
    cache, out = {}, []
    for r in rows:
        a_f = root / "results" / "studies" / f"{r['run_id']}.audit.json"
        a = (json.loads(a_f.read_text()).get("reasoning") or {}) if a_f.exists() else {}
        m = imp.get(r["run_id"])
        ch = next((x for x in m["submissions"] if x["id"] == m["chosen"]), None) if m else None
        causal = None if ch is None else ch.get("ko_corr" if r["system"] == "biology" else "h10_push3sd")
        s_f = root / "runs" / r["run_id"] / "summary.json"
        lab = json.loads(s_f.read_text()).get("lab", []) if s_f.exists() else []
        hyps = [e for e in lab if e["kind"] == "hypothesis"]
        decided = {(e.get("source"), e.get("target")) for h in hyps if h.get("status") in ("supported", "refuted")
                   for e in (h.get("about") or [])}
        out.append({"hyps": len(hyps), "roots": sum(1 for h in hyps if not h.get("parent")),
                    "never": sum(1 for h in hyps if h.get("status") == "open"), "decided": len(decided),
                    "subs": len(json.loads(s_f.read_text()).get("submissions", [])) if s_f.exists() else None})
        try:
            q = study_quality(root, root / "runs" / r["run_id"], cache.setdefault(r["system"], build(r["system"], root))) or {}
        except Exception:  # noqa: BLE001
            q = {}
        sd = q.get("sdt") or {}
        n_dec = sum(sd.values())
        out[-1].update({"dprec": q.get("decision_precision"), "coh": q.get("coherence"), "net": q.get("net_correct"),
                        "genp": q.get("gen_precision"), "spec": q.get("test_specificity"), "absent": q.get("absent_claims"),
                        "tadd": (sd["tn"] - sd["fn"]) / n_dec if n_dec else None})
        out[-1].update({"system": r["system"], "auroc": r.get("graph_auroc"), "causal": None if causal is None else max(causal, -1.0),
                    "sup": (a.get("supported_claims_correct") or 0, a.get("supported_claims") or 0),
                    "ref": (a.get("refuted_claims_correct") or 0, a.get("refuted_claims") or 0), "cost": r.get("spent_usd") or 0})
    return out


def stat(st: list[dict], measure: str, systems: list[str]) -> float | None:
    st = [s for s in st if s["system"] in systems]
    if measure in ("supported claims true", "refuted claims false"):
        k = "sup" if measure.startswith("supported") else "ref"
        ok, n = sum(s[k][0] for s in st), sum(s[k][1] for s in st)
        return ok / n if n else None
    key = TRACKED.get(measure) or {"graph AUROC": "auroc", "decision precision": "dprec"}.get(measure, "causal")
    v = [s.get(key) for s in st if s.get(key) is not None]
    return float(np.mean(v)) if v else None


def boot(st: list[dict], measure: str, systems: list[str], n: int = 1000, seed: int = 0) -> tuple:
    st = [s for s in st if s["system"] in systems]
    rng = np.random.default_rng(seed)
    vals = [v for _ in range(n) if (v := stat([st[i] for i in rng.integers(0, len(st), len(st))], measure, systems)) is not None]
    return (round(float(np.percentile(vals, 2.5)), 3), round(float(np.percentile(vals, 97.5)), 3)) if vals else (None, None)


def diff_ci(a: list[dict], b: list[dict], measure: str, systems: list[str], n: int = 1000, seed: int = 0):
    """Bootstrap interval of stat(a) - stat(b): resampling each setup's studies independently."""
    a = [s for s in a if s["system"] in systems]
    b = [s for s in b if s["system"] in systems]
    rng = np.random.default_rng(seed)
    d = []
    for _ in range(n):
        x = stat([a[i] for i in rng.integers(0, len(a), len(a))], measure, systems)
        y = stat([b[i] for i in rng.integers(0, len(b), len(b))], measure, systems)
        if x is not None and y is not None:
            d.append(x - y)
    return (float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))) if d else (None, None)


# ---------------------------------------------------------------- archive

def dominates(a: dict, b: dict) -> bool:
    """a beats b beyond noise on at least one selection measure and is not worse beyond noise on any."""
    better = False
    for m in MEASURES:
        x, y = a["selection"].get(m), b["selection"].get(m)
        if x is None or y is None:
            continue
        if x < y - NOISE[m]:
            return False
        if x > y + NOISE[m]:
            better = True
    return better


def front(nodes: list[dict]) -> list[dict]:
    return [n for n in nodes if not any(dominates(o, n) for o in nodes if o is not n)]


def _campaign(root: Path, spec: Spec, name: str, prompt: str, systems: list[str]) -> str:
    from .campaign import Campaign, run
    reps = spec.test_replicates if name.endswith("-test") and spec.test_replicates else spec.replicates
    c = Campaign(name=name, systems=systems, protocols=["structured-0.4"], replicates=reps, episodes=2, submissions=2,
                 budget_per_study=spec.budget_per_study, budget_total=spec.budget_per_study * len(systems) * reps, workers=spec.workers,
                 model=spec.model, experiment=f"meta:{spec.name}", playbook="none", prompt=prompt)
    run(root, c)
    return name


def _score(root: Path, spec: Spec, node: dict) -> dict:
    st = studies(root, node["campaigns"])
    node["selection"] = {m: stat(st, m, spec.selection) for m in MEASURES}
    node["selection_ci"] = {m: boot(st, m, spec.selection) for m in MEASURES}
    node["training"] = {m: stat(st, m, spec.training) for m in MEASURES}
    node["breadth"] = {m: stat(st, m, spec.training + spec.selection) for m in TRACKED}
    node["cost"] = round(sum(s["cost"] for s in st), 3)
    node["words"] = len((root / node["prompt"]).read_text().split())
    node["prescription"] = prescription((root / node["prompt"]).read_text())
    return node


# ---------------------------------------------------------------- the analyst

CHILDREN = """
Goals, not recipes (the bitter lesson). The agent should find its own methods. A change may state goals, constraints,
what counts as evidence, or how claims are evaluated. It may not name a statistical test, estimator, algorithm or library
for the agent to use (for example a specific test, regression type, correction or search procedure). Prompts have
drifted from 4.6 to 10.2 method terms per 1000 words across generations; a child may not be more prescriptive than its
parent, and removing prescriptions is a valid change.

This round you do not choose the parent: the search chose it from the archive. Propose exactly {k} children of the parent,
each ONE change to the parent's prompt (single changes, so each child's effect can be measured on its own). Make the
children different from each other. A child may not be more than 15% longer than the parent: prefer replacing text.

Return only JSON:
{{"component_assessment": [{{"component": "...", "limiting": true, "evidence": "...", "fix": "prompt|code|none"}}],
 "track_record": "...",
 "diagnosis": [{{"failure": "...", "evidence": "...", "cause": "..."}}],
 "children": [{{"change": "...", "why": "...", "metric": "...", "direction": "up|down", "predicted_effect": "...",
               "revised_prompt": "the parent's full prompt with this one change"}}],
 "code_changes": [{{"kind": "rule|tool|budget", "change": "...", "why": "..."}}]}}
"""


def _fact_check(text: str, evidence: str) -> tuple[int, int, list[str]]:
    """Numbers the analyst cites (3+ significant characters) that do not occur in the evidence it was given."""
    nums = set(re.findall(r"(?<![\w.])-?\d+\.\d+(?:e-?\d+)?", text))
    ev_nums = {f"{float(x):.3g}" for x in re.findall(r"-?\d+\.\d+(?:e-?\d+)?", evidence)}
    missing = [x for x in nums if f"{float(x):.3g}" not in ev_nums]
    return len(nums) - len(missing), len(nums), missing[:10]


def propose(root: Path, spec: Spec, parent: dict, archive: list[dict], out: Path, llm) -> list[dict]:
    from .meta import ANALYST, _cooked, _leaks, _raw, evidence, setup_and_record
    from .study import build
    out.mkdir(parents=True, exist_ok=True)
    train_campaign = next(c for c in parent["campaigns"] if c in parent.get("training_campaigns", parent["campaigns"]))
    ev = evidence(root, train_campaign, spec.training)
    table = ["## Archive (training systems only; selection and test scores are hidden from you)", "",
             "| node | parent | change | prompt words | " + " | ".join(MEASURES) + " |", "|---|---|---|---|" + "---|" * len(MEASURES)]
    for n in archive:
        table.append(f"| {n['id']} | {n.get('parent') or '–'} | {(n.get('change') or 'root')[:80]} | {n['words']} | "
                     + " | ".join("–" if n["training"].get(m) is None else f"{n['training'][m]:.2f}" for m in MEASURES) + " |")
    pack = ev + "\n\n" + "\n".join(table) + "\n\n" + setup_and_record(root)
    (out / "evidence.md").write_text(pack)
    parent_raw = _raw((root / parent["prompt"]).read_text())
    base_text = ANALYST.split("Return only JSON:")[0]
    base_text = re.sub(r"Choose the parent:.*?say why\.\n\n", "", base_text, flags=re.S)  # the search chooses parents in v2
    base_text = re.sub(r"- Every change names one measure.*?automatically\.\n", "", base_text, flags=re.S)
    pst = studies(root, parent["campaigns"])
    usable = [m for m in MEASURES + list(TRACKED) if stat(pst, m, spec.selection) is not None]
    base_text += ("\nEvery child names ONE measure it should move, chosen from exactly this list (the only ones the search can "
                  f"score on the selection systems): {', '.join(usable)}. Name it exactly as written.\n")
    system = base_text + CHILDREN.format(k=spec.children)
    reply = llm.complete(system, f"## The parent's prompt (node {parent['id']})\n\n{parent_raw}\n\n---\n\n{pack}")
    (out / "analyst_raw.txt").write_text(reply.text)
    m = re.search(r"\{.*\}", reply.text, flags=re.S)
    prop = json.loads(m.group(0)) if m else {}
    ok, n_cited, missing = _fact_check(json.dumps(prop.get("diagnosis", [])), pack)
    names = {x for k in spec.training + spec.selection + spec.test for x in build(k, root).names}
    kids = []
    for i, ch in enumerate(prop.get("children", [])[: spec.children]):
        child_raw = ch.get("revised_prompt") or ""
        problems = [f"{tok} must appear once" for tok in ("<<submissions>>", "<<allowed_imports>>") if child_raw.count(tok) != 1]
        problems += [f"leak: {x}" for x in _leaks(parent_raw, child_raw, names)]
        if len(child_raw.split()) > 1.15 * len(parent_raw.split()):
            problems.append(f"too long: {len(child_raw.split())} words against the parent's {len(parent_raw.split())}")
        if child_raw and prescription(child_raw) > prescription(parent_raw) + 0.5:
            problems.append(f"more prescriptive: {prescription(child_raw)} method terms per 1000 words against the parent's "
                            f"{prescription(parent_raw)}")
        kid = {"change": ch.get("change"), "why": ch.get("why"), "metric": ch.get("metric"), "direction": ch.get("direction"),
               "predicted_effect": ch.get("predicted_effect"), "problems": problems}
        if not problems:
            path = out / f"child-{i + 1}.md"
            path.write_text(_cooked(child_raw))
            kid["prompt"] = str(path.relative_to(root))
        kids.append(kid)
    (out / "analysis.json").write_text(json.dumps({
        "parent": parent["id"], "model": llm.model, "spent_usd": round(reply.cost_usd, 5), "tokens_in": reply.input_tokens,
        "tokens_out": reply.output_tokens, "fact_check": {"cited": n_cited, "found_in_evidence": ok, "not_found": missing},
        "children": kids, **{k: prop.get(k) for k in ("component_assessment", "track_record", "diagnosis", "code_changes")}}, indent=1))
    return kids


# ---------------------------------------------------------------- the search

def run_search(root: Path, spec: Spec, llm) -> Path:
    base = root / "results" / "metasearch" / spec.name
    base.mkdir(parents=True, exist_ok=True)
    arc_f = base / "archive.json"
    archive = json.loads(arc_f.read_text()) if arc_f.exists() else []
    t0 = time.perf_counter()

    def save():
        arc_f.write_text(json.dumps(archive, indent=1, default=float))

    if not archive:  # root and seeds: reuse their training campaigns, add the selection systems
        seeds = [("root", spec.root_prompt, spec.root_training_campaign)] + [(k, v["prompt"], v.get("training_campaign"))
                                                                              for k, v in spec.seeds.items()]
        with ThreadPoolExecutor(len(seeds)) as pool:
            sel = list(pool.map(lambda s: _campaign(root, spec, f"{spec.name}-{s[0]}-sel", s[1],
                                                    spec.selection if s[2] else spec.training + spec.selection), seeds))
        for (nid, prompt, train_c), sel_c in zip(seeds, sel):
            camps = ([train_c] if train_c else []) + [sel_c]
            archive.append(_score(root, spec, {"id": nid, "parent": None, "change": None, "prompt": prompt, "campaigns": camps,
                                               "training_campaigns": [train_c] if train_c else [sel_c], "children": 0,
                                               "generation": 0}))
        save()
    spent = sum(n["cost"] for n in archive)
    rng = np.random.default_rng(len(archive))
    for g in range(1, spec.generations + 1):
        if spent > spec.budget_usd:
            break
        fr = front(archive)
        w = np.array([1.0 / (1 + n["children"]) for n in fr])
        parent = fr[int(rng.choice(len(fr), p=w / w.sum()))]
        out = base / f"gen-{g}"
        kids = propose(root, spec, parent, archive, out, llm)
        parent["children"] += len(kids)
        todo = [(i, k) for i, k in enumerate(kids) if k.get("prompt")]
        with ThreadPoolExecutor(max(1, len(todo))) as pool:
            # the last generation's children are scored on the selection systems only: their training evidence would
            # feed only a next generation that does not exist
            systems = spec.training + spec.selection if g < spec.generations else spec.selection
            camps = list(pool.map(lambda ik: _campaign(root, spec, f"{spec.name}-g{g}c{ik[0] + 1}", ik[1]["prompt"], systems), todo))
        for (i, k), c in zip(todo, camps):
            node = _score(root, spec, {"id": f"g{g}c{i + 1}", "parent": parent["id"], "change": k["change"], "prompt": k["prompt"],
                                       "campaigns": [c], "training_campaigns": [c], "children": 0, "generation": g,
                                       "prediction": {"metric": k["metric"], "direction": k["direction"]}})
            node["prediction"]["outcome"] = _judge(root, spec, node, parent, k, spec.selection if g == spec.generations else None)
            archive.append(node)
        spent = sum(n["cost"] for n in archive)
        save()
    # test: the root and the front, once, on systems never used for selection
    fr = front(archive)
    tested = [n for n in archive if n["id"] == "root"] + [n for n in fr if n["id"] != "root"]
    with ThreadPoolExecutor(len(tested)) as pool:
        camps = list(pool.map(lambda n: _campaign(root, spec, f"{spec.name}-{n['id']}-test", n["prompt"], spec.test), tested))
    for n, c in zip(tested, camps):
        st = studies(root, [c])
        n["test"] = {m: stat(st, m, spec.test) for m in MEASURES}
        n["test_ci"] = {m: boot(st, m, spec.test) for m in MEASURES}
        n["test_campaign"] = c
        n["cost"] = round(n["cost"] + sum(s["cost"] for s in st), 3)
    save()
    return report(root, spec, archive, time.perf_counter() - t0)


def _judge(root: Path, spec: Spec, child: dict, parent: dict, k: dict, systems: list[str] | None = None) -> str:
    """held / failed / undetermined: the bootstrap interval of child minus parent on the named measure."""
    name = (k.get("metric") or "").replace(", training", "").strip().lower()
    measure = next((m for m in MEASURES + list(TRACKED) if m.lower() == name), None) or next(
        (m for m in MEASURES + list(TRACKED) if m.lower() in name), None)
    if measure is None:
        return "not scoreable (measure not tracked by the search)"
    lo, hi = diff_ci(studies(root, child["campaigns"]), studies(root, parent["campaigns"]), measure, systems or spec.training + spec.selection)
    if lo is None:
        return "undetermined (no data)"
    up = k.get("direction") == "up"
    if (lo > 0 and up) or (hi < 0 and not up):
        return f"held [{lo:+.2f}, {hi:+.2f}]"
    if (hi < 0 and up) or (lo > 0 and not up):
        return f"failed [{lo:+.2f}, {hi:+.2f}]"
    return f"undetermined [{lo:+.2f}, {hi:+.2f}]"


# ---------------------------------------------------------------- report: the properties a meta-loop should have

def report(root: Path, spec: Spec, archive: list[dict], seconds: float) -> Path:
    base = root / "results" / "metasearch" / spec.name
    f = lambda v: "–" if v is None else f"{v:.2f}"  # noqa: E731
    fr = {n["id"] for n in front(archive)}
    md = [f"# Meta-search {spec.name}", "",
          f"Training (the analyst sees them): {', '.join(spec.training)}. Selection (only the algorithm sees them): "
          f"{', '.join(spec.selection)}. Test (once, at the end): {', '.join(spec.test)}. {spec.replicates} replicates; "
          f"{spec.children} single-change children per generation; analyst `{spec.analyst}`. Noise margins: "
          + ", ".join(f"{m} ±{v}" for m, v in NOISE.items()) + f". Wall time {seconds / 60:.0f} min.", "",
          "## Archive", "", "| node | parent | change | words | method terms /1000 | front | " + " | ".join(f"selection: {m}" for m in MEASURES)
          + " | predicted | outcome | $ |", "|---|---|---|---|---|---|" + "---|" * len(MEASURES) + "---|---|---|"]
    for n in archive:
        sel = [f"{f(n['selection'][m])} [{f(n['selection_ci'][m][0])}, {f(n['selection_ci'][m][1])}]" for m in MEASURES]
        p = n.get("prediction") or {}
        md.append(f"| {n['id']} | {n.get('parent') or '–'} | {(n.get('change') or 'root')[:90]} | {n['words']} | {n.get('prescription')} | "
                  f"{'**yes**' if n['id'] in fr else 'no'} | " + " | ".join(sel)
                  + f" | {p.get('metric', '–')} {p.get('direction', '')} | {p.get('outcome', '–')} | {n['cost']:.2f} |")
    md += ["", "## Test systems (never used for selection)", "", "| node | " + " | ".join(MEASURES) + " |", "|---|" + "---|" * len(MEASURES)]
    for n in [x for x in archive if "test" in x]:
        md.append(f"| {n['id']} | " + " | ".join(f"{f(n['test'][m])} [{f(n['test_ci'][m][0])}, {f(n['test_ci'][m][1])}]" for m in MEASURES) + " |")
    md += ["", "Property checks against [META-LOOP-SPEC.md](../../../docs/META-LOOP-SPEC.md) are written by hand from these tables."]
    path = base / "REPORT.md"
    path.write_text("\n".join(md) + "\n")
    return path
