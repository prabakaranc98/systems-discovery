"""Audit of the whole setup, component by component: tasks, tools, protocol rules, prompts, runtime, evaluation, and
the meta-loop itself. Deterministic, from the code and the run records. Writes results/HARNESS_AUDIT.md.

The study audit (`audit.py`) asks how one agent worked. This asks what the setup does to every agent: which task
texts leak, which tools are used or fail, which rules cause friction or never fire, how the turn budget is spent,
how wide the evaluation's intervals are, and how often the meta-loop's own predictions held.
"""
from __future__ import annotations

import json
import re
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

SYSTEMS = ["particles", "grid", "ev", "biology", "climate"]
CAUSAL = re.compile(r"\b(drives?|causes?|affects?|leads?|controls?|regulates?|forces?|depends? on)\b", re.I)
RULES = [("data report first", "data report"), ("pre-registered criterion", "pre-register"),
         ("verdict follows the criterion", "pre-registered criterion"), ("alternatives before supported", "alternatives"),
         ("scripts reproduce", "did not reproduce"), ("existence needs error control", "error control"),
         ("test type given", "give test_type"), ("cite supported only", "only supported"),
         ("script in the workspace", "workspace script"), ("unknown hypothesis", "Unknown hypothesis"),
         ("unknown variable in about", "unknown variable")]


def _tasks(root: Path) -> list[str]:
    from . import taskspec
    from .study import BUILTIN, _write_workspace, build
    md = ["## 1. Task definitions", "",
          "| system | description words | variables named in it | time step stated | causal sentences naming a true edge (text leak) | held-out data in the workspace |",
          "|---|---|---|---|---|---|"]
    for k in BUILTIN + taskspec.all_ids(root):
        st = build(k, root)
        desc = st.description
        named = sum(1 for n in st.names if re.search(rf"\b{re.escape(n)}\b", desc))
        leaks = []
        for sent in re.split(r"(?<=[.;:])\s+", desc):
            if not CAUSAL.search(sent):
                continue
            for i, a in enumerate(st.names):
                for j, b in enumerate(st.names):
                    if i != j and st.truth[i, j] and re.search(rf"\b{re.escape(a)}\b", sent) and re.search(rf"\b{re.escape(b)}\b", sent):
                        leaks.append(f"{a}→{b}")
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            _write_workspace(ws, st)
            if st.raw is not None:
                years = [int(y) for f in (ws / "data" / "raw").iterdir() for y in re.findall(r"^\s*(\d{4})", f.read_text(errors="replace"), re.M)
                         if 1900 < int(y) < 2100]
                held = f"latest year {max(years)} (held-out starts 2016)" + (" **LEAK**" if max(years) >= 2016 else ": none")
            else:
                rows = sum(1 for f in (ws / "data").glob("*.csv") for _ in f.open()) - 2
                expect = sum(len(x) for x in st.train) + sum(len(x) for x in st.validation)
                held = "none" if rows == expect else f"**{rows - expect} extra rows**"
        md.append(f"| {k} | {len(desc.split())} | {named} of {len(st.names)} | {'yes' if st.dt else 'no'} "
                  f"({st.dt} {st.time_unit}, in the brief) | {', '.join(sorted(set(leaks))) or 'none'} | {held} |")
    md += ["", "Not yet checked by code (see [TASKS.md](../docs/TASKS.md)): units per variable, an anonymized twin for the recall "
           "control, and whether each scored item is identifiable from the data ([IDENTIFIABILITY.md](../docs/IDENTIFIABILITY.md)).", ""]
    return md


def _traced(root: Path) -> list[tuple[dict, list[dict]]]:
    out = []
    for f in sorted((root / "runs").glob("*-study-*/trace.jsonl")):
        s_f = f.parent / "summary.json"
        if s_f.exists():
            out.append((json.loads(s_f.read_text()), [json.loads(x) for x in f.read_text().splitlines()]))
    return out


def _tools(traced) -> list[str]:
    from .study import CHECK_TOOL, RECORD_TOOL, RECORD_TOOL_02, RECORD_TOOL_04
    use, fail = Counter(), Counter()
    fields = Counter()
    for s, ev in traced:
        for e in ev:
            if e["type"] != "call":
                continue
            key = e["tool"] if e["tool"] != "record" else f"record:{e.get('kind')}"
            use[key] += 1
            fail[key] += not e["ok"]
        for h in s.get("lab", []):
            for k in ("parent", "rival", "about", "test_type", "alternatives"):
                if h.get(k):
                    fields[f"{h['kind']}.{k}"] += 1
    total = sum(use.values())
    md = ["## 2. Tools", "", f"From {len(traced)} studies with a turn-level trace (C004 onwards).", "",
          "| tool / entry | share of calls | failed or refused |", "|---|---|---|"]
    md += [f"| {k} | {v / total:.0%} | {fail[k] / v:.0%} |" for k, v in use.most_common()]
    md += ["", "Schema sizes (fields): record 0.2 "
           f"{len(RECORD_TOOL_02['function']['parameters']['properties'])}, 0.3 {len(RECORD_TOOL['function']['parameters']['properties'])}, "
           f"0.4 {len(RECORD_TOOL_04['function']['parameters']['properties'])}; check {len(CHECK_TOOL['function']['parameters']['properties'])}.",
           "One `record` tool serves four entry kinds, so the model fills fields that do not belong to the kind (seen in C001).", "",
           "Optional fields actually used: " + ", ".join(f"{k} {v}" for k, v in sorted(fields.items())), ""]
    return md


def _rules(root: Path) -> list[str]:
    per = defaultdict(Counter)
    studies = Counter()
    for f in sorted((root / "runs").glob("*-study-*/summary.json")):
        s = json.loads(f.read_text())
        p = s.get("protocol", "free")
        if p == "structured" and str(s.get("harness_version", "")).startswith("0.2"):
            p = "structured-0.2"
        studies[p] += 1
        for r in s.get("refusals") or []:
            name = next((n for n, key in RULES if key in r["reason"]), "other")
            per[p][name] += 1
    md = ["## 3. Protocol rules: how often each fires (refusals per study)", "",
          "| rule | " + " | ".join(f"{p} ({studies[p]})" for p in sorted(per)) + " |", "|---|" + "---|" * len(per)]
    for name in [n for n, _ in RULES] + ["other"]:
        md.append(f"| {name} | " + " | ".join(f"{per[p][name] / studies[p]:.2f}" for p in sorted(per)) + " |")
    md += ["", "A rule at 0.00 everywhere never binds: either the agent complies or the rule is dead. A rule well above 1 per "
           "study is friction: each refusal costs a turn of 20.", ""]
    return md


def _prompts(root: Path) -> list[str]:
    files = sorted((root / "prompts").glob("study_*.md")) + sorted((root / "results" / "generations").glob("gen-*/prompt.md"))
    md = ["## 4. Prompts", "", "| prompt | words | placeholders |", "|---|---|---|"]
    for f in files:
        t = f.read_text()
        md.append(f"| `{f.relative_to(root)}` | {len(t.split())} | {', '.join(sorted(set(re.findall(r'(?<!{){(\w+)}(?!})', t)))) or '–'} |")
    return md + [""]


def _runtime(traced) -> list[str]:
    by = defaultdict(lambda: defaultdict(list))
    for s, ev in traced:
        key = f"{s.get('model')} · {s.get('protocol')}" + (f" · gen {s['generation']}" if s.get("generation") is not None else "")
        st = [e for e in ev if e["type"] == "step"]
        b = by[key]
        b["turns"].append(len(st))
        for ep in sorted({e["episode"] for e in st}):
            es = [e for e in st if e["episode"] == ep]
            b["full episodes"].append(len(es) >= 20)
            b["context growth"].append(es[-1]["tokens_in"] / max(es[0]["tokens_in"], 1))
        b["seconds per turn"].append(st[-1]["t"] / len(st) if st else np.nan)
        b["cost"].append(s.get("spent_usd") or 0)
        calls = [e for e in ev if e["type"] == "call"]
        b["turns lost to refusals"].append(sum(1 for c in calls if c["tool"] == "record" and not c["ok"]))
        b["bash failure rate"].append(np.mean([not c["ok"] for c in calls if c["tool"] == "bash"]) if calls else np.nan)
        b["harness errors"].append(len(s.get("harness_errors") or []))
    md = ["## 5. Runtime: how the turn budget is spent", "",
          "| arm | studies | turns per study | episodes using all 20 turns | context growth within an episode (last / first turn tokens) | "
          "seconds per turn | turns lost to refusals | bash failure rate | harness errors | $ per study |", "|---|---|---|---|---|---|---|---|---|---|"]
    for k, b in by.items():
        md.append(f"| {k} | {len(b['turns'])} | {np.mean(b['turns']):.1f} | {np.mean(b['full episodes']):.0%} | "
                  f"{np.mean(b['context growth']):.1f}× | {np.nanmean(b['seconds per turn']):.1f} | {np.mean(b['turns lost to refusals']):.1f} | "
                  f"{np.nanmean(b['bash failure rate']):.0%} | {np.sum(b['harness errors'])} | {np.mean(b['cost']):.3f} |")
    return md + ["", "Every episode that uses all 20 turns ended on the step limit: the budget, not the agent, decided when to stop.", ""]


def _evaluation(root: Path) -> list[str]:
    from .study import build
    md = ["## 6. Evaluation: how much truth, how much precision", "", "| system | truth | pairs scored | causal check |", "|---|---|---|---|"]
    kinds = {"particles": ("full (simulator)", "interventions"), "grid": ("full (simulator)", "interventions"),
             "ev": ("partial: physics labels", "none yet"), "biology": ("gold-standard graph", "knockouts (measured)"),
             "climate": ("partial: theory labels, recall-prone", "lead-6 forecast")}
    for k in SYSTEMS:
        st = build(k, root)
        mask = st.labeled if st.labeled is not None else ~np.eye(len(st.names), dtype=bool)
        md.append(f"| {k} | {kinds[k][0]} | {int(mask.sum())} | {kinds[k][1]} |")
    ev = root / "results" / "EVALUATION.md"
    md += ["", "Replicates: 2 per system per condition (1 for Sol). Interval widths, from "
           f"[EVALUATION.md](EVALUATION.md){'' if ev.exists() else ' (not built)'}: held-out graph AUROC about ±0.15; "
           "pooled claim shares ±0.1 to ±0.3. Differences smaller than that are not established.", ""]
    return md


def _meta(root: Path) -> list[str]:
    md = ["## 7. The meta-loop", "", "| generation | analyst | cost | evidence pack (chars) | prompt problems | changes (prompt / code) |",
          "|---|---|---|---|---|---|"]
    for d in sorted((root / "results" / "generations").glob("*/analysis.json")):
        a = json.loads(d.read_text())
        ev = d.parent / "evidence.md"
        ch = (a.get("proposal") or {}).get("changes", [])
        md.append(f"| {d.parent.name} | {a.get('model')} | ${a.get('spent_usd', 0):.3f} | {len(ev.read_text()) if ev.exists() else '–'} | "
                  f"{'; '.join(a.get('prompt_problems') or []) or 'none'} | {sum(c.get('kind') == 'prompt' for c in ch)} / "
                  f"{sum(c.get('kind') != 'prompt' for c in ch)} |")
    sb = root / "results" / "generations" / "predictions.json"
    if sb.exists():
        preds = json.loads(sb.read_text())
        held = Counter(p["outcome"] for p in preds)
        md += ["", f"**The analyst's track record** ([predictions.json](generations/predictions.json)): {len(preds)} predicted effects scored; "
               + ", ".join(f"{k} {v}" for k, v in held.most_common()) + ". Fact checks of cited evidence: see "
               "[META-LOOP.md §5](../docs/META-LOOP.md#5-reviews-of-the-analysts-feedback).", ""]
    md += ["Known failure modes of the meta-loop so far: evidence-pack fidelity (numbers cut, refusals truncated) misled the "
           "analyst twice; no selection, so a worse generation became the parent; the prompt grows each generation.", ""]
    return md


METHODS = [
    ("least squares", r"lstsq|LinearRegression|\bOLS\b|np\.linalg\.solve|pinv"),
    ("ridge / lasso / sparse regression", r"ridge|lasso|STLSQ|sparse|threshold(ed)?[ _]?(least|regress)|elastic"),
    ("term libraries (SINDy-like)", r"library|PolynomialFeatures|poly(nomial)?_?(features|terms|lib)|candidate terms|itertools\.combinations"),
    ("nonlinear / curve fitting", r"curve_fit|least_squares|minimize\(|scipy\.optimize"),
    ("finite differences", r"np\.diff|np\.gradient|\[1:\]\s*-\s*\w+\[:-1\]"),
    ("simulation / rollout", r"solve_ivp|odeint|rollout|simulate|integrat"),
    ("F-test / Wald / likelihood ratio", r"f[_ ]?test|f_stat|fstat|wald|likelihood|chi2|scipy\.stats\.f\b|stats\.f\."),
    ("p-values / t-tests", r"p[_ ]?val|ttest|t_test|stats\.t\.|norm\.sf|sf\("),
    ("HAC / robust standard errors", r"\bHAC\b|newey|robust|sandwich|cluster"),
    ("bootstrap / permutation", r"bootstrap|permut|shuffle|resampl"),
    ("cross-validation / held-out", r"leave[_-]?one|LOO|KFold|GroupKFold|cross[_-]?val|holdout|held[_-]?out"),
    ("correlation / lagged correlation", r"corrcoef|correlat|xcorr|autocorr"),
    ("conditional independence / partial correlation", r"partial[_ ]corr|conditional[_ ]indep|pcmci|\bCI test"),
    ("transfer entropy / mutual information / CCM", r"transfer[_ ]entropy|mutual[_ ]info|convergent cross|\bccm\b"),
    ("spectral / Fourier", r"fft|periodogram|welch|spectr"),
    ("kernels / trees / neural / GP", r"kernel|RandomForest|GradientBoost|MLP|neural|GaussianProcess|\brbf\b"),
    ("symbolic regression / equation search", r"sympy|symbolic|gplearn|pysr|genetic programming|expression tree"),
]


def _methods(root: Path) -> list[str]:
    """Which techniques the agents' recorded scripts use, per arm: what emerges, and what the prompts induce."""
    arms = defaultdict(lambda: [Counter(), 0])
    for f in sorted((root / "runs").glob("*-study-*/summary.json")):
        s = json.loads(f.read_text())
        progs = list((f.parent / "lab_programs").glob("*.py"))
        if not progs:
            continue
        p = s.get("protocol", "free")
        if p == "structured" and str(s.get("harness_version", "")).startswith("0.2"):
            p = "structured-0.2"
        key = f"{s.get('model')} · {p}" + (f" · gen {s['generation']}" if s.get("generation") is not None else "")
        text = "\n".join(x.read_text(errors="replace") for x in progs)
        arms[key][1] += 1
        for name, pat in METHODS:
            if re.search(pat, text, re.I):
                arms[key][0][name] += 1
    keys = sorted(arms)
    md = ["## 8. Methods the agents used (from the scripts behind their recorded claims)", "",
          "Share of studies whose recorded scripts use each technique. Nothing here was given as code: the agents wrote it. "
          "A method that rises after a prompt names it is induced; one that appears unprompted is emergent.", "",
          "| method | " + " | ".join(f"{k} ({arms[k][1]})" for k in keys) + " |", "|---|" + "---|" * len(keys)]
    for name, _ in METHODS:
        md.append(f"| {name} | " + " | ".join(f"{arms[k][0][name] / arms[k][1]:.0%}" for k in keys) + " |")
    return md + [""]


def build(root: Path) -> Path:
    traced = _traced(root)
    md = ["# Audit of the setup: tasks, tools, rules, prompts, runtime, evaluation, meta-loop", "",
          "Generated by `uv run csd harness-audit`, from the code and the run records. The study audits ask how one agent "
          "worked; this asks what the setup does to every agent. Findings feed the meta-loop's evidence pack.", ""]
    md += _tasks(root) + _tools(traced) + _rules(root) + _prompts(root) + _runtime(traced) + _evaluation(root) + _meta(root) + _methods(root)
    path = root / "results" / "HARNESS_AUDIT.md"
    path.write_text("\n".join(md))
    return path
