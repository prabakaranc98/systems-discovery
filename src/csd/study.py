"""System studies (harness agent-study 0.1): an agent with a sandboxed shell discovers ONE system's
causal graph and dynamics, with any program it likes (fitting, simulation, a new method).

Integrity: the agent never sees the truth. During the run its only feedback is truth-free: the
one-step R^2 of its model on validation data, and whether its files parse. The submission with the
best validation R^2 is then scored against the truth it never saw (graph AUROC, equation terms,
held-out R^2), next to the E004 baselines. Every submission is also scored afterwards, to see
whether truth-free feedback tracks the truth.

The agent writes, in its workspace:
  graph.json      {"edges": [{"source": "x1", "target": "v2", "score": 0.9}, ...]}   higher = more confident
  equations.json  {"v2": {"x2^3": -4.0, "x2": 3.4, "sin(phi2 - phi3)": -2.0, "1": 0.1}, ...}   optional for EV
  model.py        def predict(X): rows are states at t (columns in variable order) -> states at t + dt
"""
from __future__ import annotations

import json
import os
import re
import time
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from .llm import LLM
from .metrics import auroc
from .sandbox import ALLOWED_IMPORTS, run_candidate, run_shell, static_check
from .systems import analysis as A

TOOLS = [
    {"type": "function", "function": {
        "name": "bash", "description": "Run one bash command in the workspace.",
        "parameters": {"type": "object", "properties": {"command": {"type": "string"},
                                                        "timeout": {"type": "integer"}}, "required": ["command"]}}},
    {"type": "function", "function": {
        "name": "submit", "description": "Submit graph.json, equations.json and model.py from the workspace. "
                                         "Returns the model's one-step R^2 on the validation data.",
        "parameters": {"type": "object", "properties": {"hypothesis": {"type": "string",
                       "description": "what you believe about the system's structure and dynamics, and why"}},
                       "required": ["hypothesis"]}}},
]


RECORD_TOOL = {"type": "function", "function": {
    "name": "record", "description": "Write one entry to the lab notebook (lab.jsonl). kind: observation, hypothesis, test, or decision.",
    "parameters": {"type": "object", "properties": {
        "kind": {"type": "string", "enum": ["observation", "hypothesis", "test", "decision"]},
        "text": {"type": "string", "description": "observation or decision: what you saw or decided, and why"},
        "claim": {"type": "string", "description": "hypothesis: what you believe about the system"},
        "prediction": {"type": "string", "description": "hypothesis: a measurable consequence that would hold if it is true"},
        "test_plan": {"type": "string", "description": "hypothesis: how you will test it"},
        "parent": {"type": "string", "description": "hypothesis: id of the hypothesis this refines (e.g. H2), if any"},
        "rival": {"type": "string", "description": "hypothesis: id of a hypothesis this one competes with, if any"},
        "statistic": {"type": "string", "description": "hypothesis: the number the test will compute (pre-registered), e.g. 'Granger F for x1 -> v2'"},
        "op": {"type": "string", "enum": [">", "<"], "description": "hypothesis: the claim holds if statistic op threshold"},
        "threshold": {"type": "number", "description": "hypothesis: the pre-registered threshold"},
        "about": {"type": "array", "description": "hypothesis: the edges the claim asserts, if it is about the graph",
                  "items": {"type": "object", "properties": {"source": {"type": "string"}, "target": {"type": "string"},
                                                              "present": {"type": "boolean"}}, "required": ["source", "target", "present"]}},
        "program": {"type": "string", "description": "observation (data report) or test: the workspace script that produced it"},
        "hypothesis_id": {"type": "string", "description": "test: the hypothesis tested (e.g. H1)"},
        "result": {"type": "string", "description": "test: the numbers it produced"},
        "value": {"type": "number", "description": "test: the value of the hypothesis's pre-registered statistic, as the script prints it"},
        "alternatives": {"type": "string", "description": "test: what else could produce this result (confounding, autocorrelation, "
                                                          "a shared trend, over-fitting, too little data) and how this test rules it out, or does not"},
        "verdict": {"type": "string", "enum": ["supported", "refuted", "inconclusive"]}},
        "required": ["kind"]}}}
V03_FIELDS = {"rival", "statistic", "op", "threshold", "about", "value", "alternatives"}
RECORD_TOOL_02 = {"type": "function", "function": {**RECORD_TOOL["function"], "parameters": {
    **RECORD_TOOL["function"]["parameters"],
    "properties": {k: v for k, v in RECORD_TOOL["function"]["parameters"]["properties"].items() if k not in V03_FIELDS}}}}
RECORD_TOOL_04 = {"type": "function", "function": {**RECORD_TOOL["function"], "parameters": {
    **RECORD_TOOL["function"]["parameters"],
    "properties": {**RECORD_TOOL["function"]["parameters"]["properties"],
                   "test_type": {"type": "string", "enum": ["existence", "magnitude", "prediction"],
                                 "description": "hypothesis: existence (is there an effect at all), magnitude (how large), or "
                                                "prediction (does a model predict better)"}}}}}
CHECK_TOOL = {"type": "function", "function": {
    "name": "check", "description": "Truth-free checks of the workspace model.py, equations.json and graph.json on the training "
                                    "data: multi-step rollout R², stability under 1 and 3 SD pushes, number of terms, graph "
                                    "coverage. Uses no validation data. Costs a step.",
    "parameters": {"type": "object", "properties": {}}}}
ERROR_CONTROL = re.compile(r"p[- ]?val|\bp\b|interval|\bci\b|bound|e[- ]?value|t[- ]?stat|z[- ]?stat|f[- ]?test|likelihood|"
                           r"permutation|bootstrap|standard error|\bse\b|significan", re.I)
SUBMIT_STRUCTURED = {"type": "function", "function": {
    "name": "submit", "description": "Submit graph.json, equations.json and model.py. Cite the tested hypotheses they rest on. "
                                     "Returns the model's one-step R^2 on the validation data.",
    "parameters": {"type": "object", "properties": {
        "hypothesis": {"type": "string", "description": "your current account of the system"},
        "supported_by": {"type": "array", "items": {"type": "string"}, "description": "ids of tested hypotheses, e.g. [\"H1\", \"H3\"]"}},
        "required": ["hypothesis", "supported_by"]}}}


class LabNotebook:
    """The structured protocol: observations, hypotheses (with predictions and test plans), tests
    (a program, its result and a verdict) and decisions, each with an id, in lab.jsonl."""

    def __init__(self, ws: Path, run_dir: Path, strict: bool = True, names: list[str] | None = None, typed: bool = False,
                 max_open: int | None = None, edge_refutation: bool = False):
        self.ws, self.run_dir, self.entries, self.strict, self.names = ws, run_dir, [], strict, names
        self.max_open = max_open                # 0.5 (#6): finish before branching
        self.edge_refutation = edge_refutation  # 0.5 (#2): refuting an edge claim needs an existence test, whatever the label
        self.typed = typed  # 0.4: every hypothesis says what it tests; existence claims need error control
        self.refusals: list[dict] = []
        self.count = {"observation": 0, "hypothesis": 0, "test": 0, "decision": 0}
        (run_dir / "lab_programs").mkdir(exist_ok=True)

    def hypotheses(self) -> dict[str, dict]:
        return {e["id"]: e for e in self.entries if e["kind"] == "hypothesis"}

    def record(self, args: dict, episode: int) -> str:
        msg = self._record(args, episode)
        if not msg.startswith("Recorded"):
            self.refusals.append({"episode": episode, "kind": args.get("kind"), "hypothesis_id": args.get("hypothesis_id"),
                                  "verdict": args.get("verdict"), "reason": msg[:240]})
        return msg

    def _record(self, args: dict, episode: int) -> str:
        kind = args.get("kind")
        if kind not in self.count:
            return "Unknown kind; use observation, hypothesis, test or decision."
        hyps = self.hypotheses()
        obs = [e for e in self.entries if e["kind"] == "observation"]
        if self.strict and kind == "observation" and not obs and not args.get("program"):
            return ("Protocol: the first observation is a data report. Name the workspace script (program=...) that "
                    "summarizes the data: lengths, ranges and units, missing values, autocorrelation, lagged correlations.")
        if self.strict and kind == "hypothesis" and not any(e.get("program") for e in obs):
            return "Protocol: record a data report (an observation with its script) before any hypothesis."
        if kind == "hypothesis" and not (args.get("claim") and args.get("prediction") and args.get("test_plan")):
            return "A hypothesis needs a claim, a measurable prediction and a test plan."
        if kind == "hypothesis" and self.max_open:
            open_ = [h["id"] for h in hyps.values() if h.get("status") == "open"]
            if len(open_) >= self.max_open:
                return (f"Protocol (finish before branching): {len(open_)} hypotheses are still untested ({', '.join(open_)}). "
                        "Test one first; a test may close it as inconclusive.")
        if kind == "hypothesis":
            for k in ("parent", "rival"):
                if args.get(k) and args[k] not in hyps:
                    return f"Unknown {k} {args[k]}."
            if self.strict and not (args.get("statistic") and args.get("op") in (">", "<") and isinstance(args.get("threshold"), (int, float))):
                return ("Protocol: pre-register the criterion. Give statistic (the number your test will compute), "
                        "op ('>' or '<') and threshold: the claim holds if statistic op threshold.")
            if self.typed and args.get("test_type") not in ("existence", "magnitude", "prediction"):
                return "Protocol: give test_type: existence, magnitude or prediction."
            if self.typed and args["test_type"] == "existence" and not ERROR_CONTROL.search(str(args.get("statistic", ""))):
                return ("Protocol: an existence claim needs a test with error control. Make the statistic a p-value "
                        "(op '<', e.g. 0.01), a confidence-interval bound (op '>', 0 for a positive effect), or an e-value. "
                        "A small effect that is reliably non-zero is an effect; size goes in a separate magnitude hypothesis.")
            for e in args.get("about") or []:
                if self.names and (e.get("source") not in self.names or e.get("target") not in self.names):
                    return f"about: unknown variable in {e}; use the variable names {self.names}."
        if kind == "test":
            if args.get("hypothesis_id") not in hyps:
                return f"Unknown hypothesis {args.get('hypothesis_id')}; record the hypothesis first."
            if args.get("verdict") not in ("supported", "refuted", "inconclusive") or not args.get("result"):
                return "A test needs a result and a verdict: supported, refuted or inconclusive."
            h = hyps[args["hypothesis_id"]]
            if (self.edge_refutation and args.get("verdict") == "refuted" and h.get("test_type") != "existence"
                    and any(e.get("present") for e in (h.get("about") or []))):
                return ("Protocol: this refutation would mean the edges this hypothesis asserts are absent. Refuting an edge "
                        "needs an existence test with error control, whatever the hypothesis type. Record it as inconclusive, "
                        "or test existence in a new hypothesis.")
            if self.strict and "threshold" in h:
                if not isinstance(args.get("value"), (int, float)):
                    return f"Protocol: give value, the computed {h['statistic']!r}, so the verdict can be checked against {h['op']} {h['threshold']}."
                holds = args["value"] > h["threshold"] if h["op"] == ">" else args["value"] < h["threshold"]
                if args["verdict"] != "inconclusive" and (args["verdict"] == "supported") != holds:
                    return (f"Protocol: by your pre-registered criterion ({h['statistic']} {h['op']} {h['threshold']}), value "
                            f"{args['value']} means {'supported' if holds else 'refuted'}. Record that verdict, or inconclusive "
                            "with the reason the test cannot decide; do not move the threshold after seeing the result.")
            if self.strict and args["verdict"] == "supported" and len(str(args.get("alternatives") or "")) < 20:
                return ("Protocol: before calling it supported, say what else could produce this result "
                        "(alternatives) and how the test rules it out, or does not.")
        prog = str(args.get("program") or "")
        path = (self.ws / prog).resolve()
        traced = kind == "test" or (self.strict and kind == "observation" and bool(prog))
        if traced:
            if not prog or not path.is_file() or self.ws.resolve() not in path.parents:
                return f"The {kind} must name the workspace script that produced it, so it can be traced."
            if self.strict:  # reproduce on record: the script must run and print the numbers the entry reports
                from .audit import _numbers
                recorded = _numbers(str(args.get("result") or args.get("text") or ""))
                code, out, _ = run_shell(f"python {prog}", self.ws, 120, 20000)
                got = _numbers(out)
                value_missing = isinstance(args.get("value"), (int, float)) and args["value"] != 0 and f"{args['value']:.2g}" not in got
                if code != 0 or value_missing or (recorded and len(recorded & got) / len(recorded) < 0.5):
                    return (f"Protocol: re-running {prog} (exit {code}) did not reproduce the numbers you recorded. "
                            "Record what the script actually prints, or fix the script.")
        self.count[kind] += 1
        eid = {"observation": "O", "hypothesis": "H", "test": "T", "decision": "D"}[kind] + str(self.count[kind])
        keep = {"about", "value", "threshold"}  # test_type stays a string  # structured fields stay structured; the rest is text
        entry = {"id": eid, "kind": kind, "episode": episode,
                 **{k: (v if k in keep else str(v)[:1200]) for k, v in args.items() if k != "kind" and v not in (None, "", [])}}
        if kind == "hypothesis":
            entry["status"] = "open"
        if traced:  # snapshot the script as it was when recorded; agents keep editing their scripts
            (self.run_dir / "lab_programs" / f"{eid}-{path.name}").write_text(path.read_text())
        if kind == "test":
            hyps[args["hypothesis_id"]]["status"] = args["verdict"]
        self.entries.append(entry)
        with (self.ws / "lab.jsonl").open("a") as f:
            f.write(json.dumps(entry) + "\n")
        return f"Recorded {eid}." + (f" {args['hypothesis_id']} is now {args['verdict']}." if kind == "test" else "")

    def can_submit(self, cited: list) -> str:
        tested = [e for e in self.entries if e["kind"] == "test"]
        if not tested:
            return "Protocol: record a hypothesis and test it (record kind=test, with its script and verdict) before submitting."
        hyps = self.hypotheses()
        unknown = [c for c in cited if c not in hyps]
        if not cited or unknown:
            return "Protocol: cite the tested hypotheses this submission rests on" + (f" (unknown: {unknown})" if unknown else "") + "."
        weak = [c for c in cited if hyps[c]["status"] != "supported"]
        if self.strict and weak:
            return f"Protocol: cite only supported hypotheses; {', '.join(weak)} are not supported."
        return ""

    def summary(self) -> dict:
        h = list(self.hypotheses().values())
        return {"observations": self.count["observation"], "hypotheses": len(h), "tests": self.count["test"],
                "decisions": self.count["decision"], "refusals": len(self.refusals),
                "status": {k: sum(1 for x in h if x["status"] == k) for k in ("open", "supported", "refuted", "inconclusive")}}


@dataclass
class Study:
    name: str
    names: list[str]
    dt: float
    description: str
    train: list[np.ndarray]
    validation: list[np.ndarray]
    heldout: list[np.ndarray]
    truth: np.ndarray                       # graph, G[i, j] = i drives j
    labeled: np.ndarray | None = None       # partial truth: which pairs are labeled
    terms: dict | None = None               # true equations, if known
    max_lag: int = 3                        # lags for the Granger baseline
    raw: object = None                      # callable(dest): write original-format files instead of CSVs
    time_unit: str = "s"
    baselines: dict = field(default_factory=dict)


BUILTIN = ["particles", "grid", "ev", "biology", "climate", "chain3", "fhn2", "lorenz3"]


def build(system: str, root: Path, data: bool = True) -> Study:
    """The study for a system. data=False skips simulating recordings (names and truth only, for scoring records)."""
    from . import taskspec
    from .systems import ev, grid, odes, particles
    if system not in BUILTIN and taskspec.exists(system, root):  # any task written as a file (configs/tasks/<id>.toml)
        return taskspec.to_study(system, root, data=data)
    if system in odes.SPECS:  # tier 1b: neutral names, recall-free
        spec = odes.SPECS[system]
        sim = (lambda s: odes.simulate(system, s)[0]) if data else (lambda s: np.empty((0, len(spec["names"]))))  # noqa: E731
        dt = spec["dt"] * spec["every"]
        desc = (spec["description"] + f" Sampled every {dt:g} time units. Each recording is an independent run of the same "
                "system, with noise. Nothing else is known about it.")
        return Study(system, spec["names"], dt, desc, [sim(s) for s in (0, 1, 2)], [sim(s) for s in (50, 51)],
                     [sim(s) for s in (100, 101)], odes.truth_graph(system), terms=spec["terms"], time_unit="time units")
    if system == "particles":
        sim = (lambda s: particles.simulate(s)[0]) if data else (lambda s: np.empty((0, 8)))  # noqa: E731
        names = particles.names(4)
        desc = ("A physical system: 4 particles. x1..x4 are positions, v1..v4 velocities. Sampled every 0.05 s. "
                "Each recording is an independent run of the same system, with thermal noise.")
        return Study("particles", names, 0.05, desc, [sim(s) for s in (0, 1, 2)], [sim(s) for s in (50, 51)],
                     [sim(s) for s in (100, 101)], particles.truth_graph(4), terms=particles.truth_terms(4))
    if system == "grid":
        sim = (lambda s: grid.simulate(s)[0]) if data else (lambda s: np.empty((0, len(grid.names()))))  # noqa: E731
        desc = ("A power network of 5 buses. w1..w5 are frequency deviations at each bus; phi2..phi5 are voltage phase "
                "angles relative to bus 1 (radians). Sampled every 0.05 s, with load noise. Which buses are connected is unknown.")
        return Study("grid", grid.names(), 0.05, desc, [sim(s) for s in (0, 1, 2)], [sim(s) for s in (50, 51)],
                     [sim(s) for s in (100, 101)], grid.truth_graph(), terms=grid.truth_terms())
    if system == "biology":
        from .systems import biology
        ts = biology.time_series(root, 1)
        desc = ("A gene regulatory network of 10 genes (G1..G10), simulated with realistic noise (the DREAM4 in-silico "
                "challenge). Values are normalized expression levels, sampled every 50 time units, 21 points per recording. "
                "In each recording a perturbation acts on some genes from t = 0 and is removed at t = 500.")
        return Study("biology", biology.names(), biology.DT, desc, ts[:3], ts[3:4], ts[4:5], biology.truth_graph(root, 1), max_lag=1)
    if system == "climate":
        from .systems import climate as C
        X, months = C.load(root)
        idx = {v: i for i, v in enumerate(C.NAMES)}
        truth = np.zeros((4, 4), bool)
        labeled = np.zeros_like(truth)
        for a, b in C.EXPECTED:
            truth[idx[a], idx[b]] = labeled[idx[a], idx[b]] = True
        for a, b in C.NONEDGES:
            labeled[idx[a], idx[b]] = True
        desc = ("The El Niño–Southern Oscillation, from four monthly NOAA indices, given as the original files in data/raw/ "
                "(their native formats; missing values are coded, e.g. -99.99 or -999.9; read each file's layout carefully). "
                "nina34.anom.data: Niño 3.4 sea-surface temperature anomaly (°C). wwv.dat: equatorial Pacific warm water volume; "
                "use the anomaly column, divided by 1e14. wpac850.txt: west Pacific 850 hPa trade-wind index; use its ANOMALY section "
                "(m/s). soi.data: Southern Oscillation Index. Use the months 1980 onwards where all four exist. Train on 1980–2009 and "
                "validate on 2010–2015; later years are held out and not in the files. Your model works on rows "
                "[nino34, wwv, wind850, soi], one row per month.")
        return Study("climate", C.NAMES, 1.0, desc, [C.split(X, months, "search")], [C.split(X, months, "validation")],
                     [C.split(X, months, "heldout")], truth, labeled=labeled, max_lag=12,
                     raw=lambda dest: C.write_raw_until(root, dest, 2015), time_unit="month")
    if system == "ev":
        df = ev.load(root)
        search, val, held = ev.split_trips(df)
        V = ev.VARIABLES
        segs = lambda keys: [g[V].to_numpy(dtype=float) for k, g in df.groupby(["veh", "trip"]) if k in keys]  # noqa: E731
        idx = {v: i for i, v in enumerate(V)}
        truth = np.zeros((len(V), len(V)), bool)
        labeled = np.zeros_like(truth)
        for a, b in ev.EXPECTED:
            truth[idx[a], idx[b]] = labeled[idx[a], idx[b]] = True
        for a, b in ev.FORBIDDEN:
            labeled[idx[a], idx[b]] = True
        units = ", ".join(f"{v} ({ev.UNITS[v]})" for v in V)
        desc = (f"Real telemetry from electric cars, one row per second, one recording per drive: {units}. "
                "Battery current is negative when the battery discharges.")
        return Study("ev", V, 1.0, desc, segs(search), segs(val), segs(held), truth, labeled=labeled)
    raise ValueError(system)


# ------------------------------------------------------------------ term canonicalisation

def canonical(term: str, coef: float, names: list[str]) -> tuple[str, float]:
    """'x2*x1^2' -> 'x1^2*x2'; 'sin(phi3 - phi2)' -> ('sin(phi2 - phi3)', -coef); spaces removed."""
    t = term.replace(" ", "")
    m = re.fullmatch(r"sin\((\w+)-(\w+)\)", t)
    if m:
        a, b = m.groups()
        order = {v: i for i, v in enumerate(names)}
        if b != "0" and a in order and b in order and order[a] > order[b]:
            return f"sin({b}-{a})", -coef
        return f"sin({a}-{b})", coef
    if t == "1":
        return t, coef
    powers: dict[str, int] = {}
    for f in t.split("*"):
        v, _, p = f.partition("^")
        powers[v] = powers.get(v, 0) + (int(p) if p else 1)
    order = {v: i for i, v in enumerate(names)}
    parts = sorted(powers.items(), key=lambda kv: order.get(kv[0], 99))
    return "*".join(f"{v}^{p}" if p > 1 else v for v, p in parts), coef


def term_scores(eqs: dict, truth: dict, names: list[str]) -> dict:
    found, true_set, errs = set(), set(), []
    for target, tt in truth.items():
        canon_t = dict(canonical(k, v, names) for k, v in tt.items())
        true_set |= {(target, k) for k in canon_t}
        for k, v in (eqs.get(target) or {}).items():
            ck, cv = canonical(k, float(v), names)
            if cv != 0:
                found.add((target, ck))
                if ck in canon_t:
                    errs.append(abs(cv - canon_t[ck]) / abs(canon_t[ck]))
    hit = len(found & true_set)
    return {"precision": hit / max(len(found), 1), "recall": hit / max(len(true_set), 1), "terms_found": len(found),
            "terms_true": len(true_set), "median_rel_error": float(np.median(errs)) if errs else float("nan")}


# ------------------------------------------------------------------ scoring

def _graph_matrix(path: Path, names: list[str]) -> np.ndarray:
    S = np.zeros((len(names), len(names)))
    idx = {v: i for i, v in enumerate(names)}
    for e in json.loads(path.read_text()).get("edges", []):
        if e.get("source") in idx and e.get("target") in idx and e["source"] != e["target"]:
            S[idx[e["source"]], idx[e["target"]]] = float(e.get("score", 1.0))
    return S


def macro_r2(y: np.ndarray, p: np.ndarray) -> float:
    """Mean over variables of the R^2 of predicted changes: each variable counts equally, whatever its units."""
    sse = np.sum((y - p) ** 2, axis=0)
    sst = np.sum((y - y.mean(axis=0)) ** 2, axis=0)
    return float(np.mean(1 - sse / np.where(sst > 0, sst, 1.0)))


def var1_r2(train: list[np.ndarray], segments: list[np.ndarray]) -> float:
    f = A.var1(train)
    return macro_r2(np.vstack([s[1:] - s[:-1] for s in segments]), np.vstack([f(s[:-1]) - s[:-1] for s in segments]))


def model_r2(code: str, segments: list[np.ndarray]) -> tuple[float | None, str]:
    reason = static_check(code, required="predict")
    if reason:
        return None, reason
    inputs = {f"s{k}": s[:-1] for k, s in enumerate(segments)}
    out, errors, _, fatal = run_candidate(code, inputs, 0, timeout=300, fn="predict")
    if fatal or errors:
        return None, fatal or next(iter(errors.values()))
    y, p = [], []
    for k, s in enumerate(segments):
        pred = out.get(f"s{k}")
        if pred is None or pred.shape != s[:-1].shape or not np.all(np.isfinite(pred)):
            return None, f"predict must return finite values of shape {s[:-1].shape}"
        y.append(s[1:] - s[:-1])
        p.append(pred - s[:-1])
    return macro_r2(np.vstack(y), np.vstack(p)), ""


def lead_forecast(code: str, X: np.ndarray, lead: int = 6) -> float | None:
    """Correlation between Niño 3.4 predicted `lead` steps ahead (iterating predict) and observed."""
    state = X[:-lead]
    for _ in range(lead):
        out, errors, _, fatal = run_candidate(code, {"s": state}, 0, timeout=120, fn="predict")
        if fatal or errors or "s" not in out or out["s"].shape != state.shape:
            return None
        state = out["s"]
    return float(np.corrcoef(state[:, 0], X[lead:, 0])[0, 1])


def truth_scores(sub: Path, st: Study) -> dict:
    out = {}
    try:
        S = _graph_matrix(sub / "graph.json", st.names)
        mask = st.labeled if st.labeled is not None else ~np.eye(len(st.names), dtype=bool)
        out["graph_auroc"] = auroc(S[mask], st.truth[mask])
    except Exception as e:  # noqa: BLE001
        out["graph_error"] = str(e)[:200]
    if st.terms is not None:
        try:
            out["terms"] = term_scores(json.loads((sub / "equations.json").read_text()), st.terms, st.names)
        except Exception as e:  # noqa: BLE001
            out["terms_error"] = str(e)[:200]
    out["heldout_r2"], out["model_error"] = model_r2((sub / "model.py").read_text(), st.heldout)
    if st.name == "climate" and out["heldout_r2"] is not None:
        out["nino34_lead6_corr"] = lead_forecast((sub / "model.py").read_text(), st.heldout[0])
    return out


# ------------------------------------------------------------------ the agent

def _write_workspace(ws: Path, st: Study) -> None:
    (ws / "data").mkdir(parents=True, exist_ok=True)
    if st.raw is not None:  # real data in its native formats: reading and cleaning are part of the task
        st.raw(ws / "data" / "raw")
        (ws / "notes.md").write_text("# Notes\n")
        return
    for split, segs in (("train", st.train), ("validation", st.validation)):
        rows = [np.column_stack([np.full(len(s), k), np.arange(len(s)) * st.dt, s]) for k, s in enumerate(segs)]
        np.savetxt(ws / "data" / f"{split}.csv", np.vstack(rows), delimiter=",", fmt="%.6g",
                   header=",".join(["recording", "t"] + st.names), comments="")
    (ws / "notes.md").write_text("# Notes\n")


def _ok(tool: str, result: str) -> bool:
    if result.startswith("Harness error"):
        return False
    if tool == "bash":
        return result.startswith("exit 0")
    if tool == "record":
        return result.startswith("Recorded")
    if tool == "submit":
        return result.startswith("Submission #") and "model failed" not in result
    if tool == "check":
        return "fails" not in result and "rejected" not in result and "missing" not in result
    return False


def _summary(tool: str, args: dict) -> str:
    if tool == "bash":
        return str(args.get("command", ""))[:160]
    if tool == "record":
        return str(args.get("claim") or args.get("text") or args.get("result") or "")[:160]
    return str(args.get("hypothesis", ""))[:160]


def inherit(playbook: Path, system: str, mode: str) -> str:
    """The playbook a run starts from. Findings are cut at the '## Findings' heading unless mode is 'full'."""
    empty = f"# Playbook: {system}\n\nNo runs yet. Strategies that worked, and those that did not, go here.\n"
    if mode == "none" or not playbook.exists():
        return empty
    text = playbook.read_text()
    if mode == "full":
        return text
    cut = text.find("## Findings")
    if cut < 0:  # an unsplit playbook (before 0.3.2) mixes strategy and answers: it cannot be passed on safely
        return empty
    return text[:cut].rstrip() + "\n\n(Findings from earlier runs are withheld: test everything yourself.)\n"


def run_study(system: str, root: Path, llm: LLM, runs_dir: Path, episodes: int, submissions: int, budget: float,
              max_steps: int = 20, experiment: str | None = None, protocol: str = "structured",
              update_playbook: bool = True, tag: str = "", playbook_mode: str = "strategy",
              prompt_path: Path | None = None, generation: int | None = None, refs: bool = False) -> dict:
    """protocol="free" is agent-study 0.1 (bash and submit only); "structured-0.2" adds the lab notebook,
    tested hypotheses before submitting, method cards and a playbook carried across runs; "structured" (0.3)
    adds the hygiene checks: a data report first, tests that reproduce when recorded, citing supported
    hypotheses only. update_playbook=False writes the run's playbook to history only (parallel campaigns).
    playbook_mode is what the run inherits from earlier runs: "none" (a fresh start: measures discovery),
    "strategy" (methods and cautions only) or "full" (also the findings: cumulative knowledge, which
    measures re-confirmation, not discovery). C002 found full playbooks carrying the true graph."""
    st = build(system, root)
    run_id = (f"{time.strftime('%Y%m%d-%H%M%S')}-study-{system}-{protocol}-{os.getpid()}"  # unique even for parallel starts
              + (f"-{tag}" if tag else ""))
    run_dir = runs_dir / run_id
    ws = run_dir / "workspace"
    _write_workspace(ws, st)
    (run_dir / "submissions").mkdir(parents=True)
    (run_dir / "sessions").mkdir()
    var1_val = var1_r2(st.train, st.validation)
    structured = protocol in ("structured", "structured-0.2", "structured-0.4", "structured-0.5")
    v04 = protocol in ("structured-0.4", "structured-0.5")      # 0.5 = 0.4 + the rules below + submission choice by checks
    v05 = protocol == "structured-0.5"
    lab = LabNotebook(ws, run_dir, strict=(protocol in ("structured", "structured-0.4", "structured-0.5")), names=st.names,
                      typed=v04, max_open=2 if v05 else None, edge_refutation=v05)
    playbook = Path(root) / "results" / "playbooks" / f"{system}.md"
    if structured and refs:  # hand-written method cards: a method library, off by default (D-017)
        (ws / "refs").mkdir()
        for card in sorted((Path(root) / "refs").glob("*.md")):
            (ws / "refs" / card.name).write_text(card.read_text())
        (ws / "playbook.md").write_text(inherit(playbook, system, playbook_mode))
    tools = ([TOOLS[0], RECORD_TOOL_04, CHECK_TOOL, SUBMIT_STRUCTURED] if v04 else
             [TOOLS[0], RECORD_TOOL if protocol == "structured" else RECORD_TOOL_02, SUBMIT_STRUCTURED] if structured else TOOLS)
    prompt_file = {"free": "study_system.md", "structured-0.2": "study_structured_0.2.md", "structured": "study_structured.md",
                   "structured-0.4": "study_structured_0.4.md", "structured-0.5": "study_structured_0.5.md"}[protocol]
    system_prompt = (Path(prompt_path) if prompt_path else Path(root) / "prompts" / prompt_file).read_text().format(
        allowed_imports=", ".join(sorted(ALLOWED_IMPORTS - {"__future__", "typing"})), submissions=submissions)
    if not refs:  # no method cards in the workspace: drop the prompt's lines about them
        system_prompt = "\n".join(line for line in system_prompt.splitlines() if "refs/" not in line)
    spent, subs_all, stop, t0, harness_errors = 0.0, [], "episodes done", time.perf_counter(), []
    args: dict = {}

    def trace(event: dict) -> None:  # the loop step by step, for timelines and cost per step (recording only)
        with (run_dir / "trace.jsonl").open("a") as fh:
            fh.write(json.dumps(event, default=str) + "\n")
    for ep in range(1, episodes + 1):
        brief = (f"Episode {ep} of {episodes}.\n\nThe system: {st.description}\n\nVariables, in column order: {', '.join(st.names)}. "
                 f"Time step {st.dt} {st.time_unit}. "
                 + ("Files: the original data files in data/raw/ (see the system description).\n\n" if st.raw is not None else
                    f"Files: data/train.csv ({len(st.train)} recordings) and data/validation.csv "
                    f"({len(st.validation)} recordings); columns recording, t, then the variables.\n\n")
                 + f"Score: one-step R^2 of predicted changes, averaged over variables (each counts equally). Reference on the "
                 f"validation data: persistence (no change) scores 0; a linear VAR(1) fitted to train scores {var1_val:.3f}."
                 f"\n\nYour submissions so far: "
                 + ("none." if not subs_all else "; ".join(f"#{s['id']} validation R^2 {s['val_r2']}" for s in subs_all)))
        if v04 and ep > 1:  # self-reference: the record, rendered back as the agent's working state
            from .selfref import state_brief
            brief += "\n\n" + state_brief(lab.entries, subs_all, st.names)
        session = llm.session(system_prompt, tools)
        transcript, pending, sent, used = [f"# Session {ep}", "", brief, ""], None, False, 0
        for step in range(1, max_steps + 1):
            if spent + llm.worst_case_cost(session.chars) > budget:
                stop = "budget"
                break
            try:
                text, calls, cost, tin, tout = session.send(None if sent else brief, pending)
            except Exception as exc:  # noqa: BLE001
                stop = f"api error: {type(exc).__name__}: {str(exc)[:200]}"
                break
            sent, pending, spent = True, [], spent + cost
            trace({"type": "step", "episode": ep, "step": step, "tokens_in": tin, "tokens_out": tout, "cost": round(cost, 6),
                   "spent": round(spent, 6), "t": round(time.perf_counter() - t0, 1), "calls": len(calls), "text_chars": len(text or "")})
            if text:
                transcript += [f"## Step {step}", "", text, ""]
            if not calls:
                break
            for c in calls:
                args = {}
                try:
                    args = json.loads(c["arguments"] or "{}")
                    if c["name"] == "bash":
                        code, out, secs = run_shell(str(args.get("command", "")), ws, min(int(args.get("timeout", 60) or 60), 120), 4000)
                        result = f"exit {code} · {secs:.1f} s\n{out}"
                        transcript += ["```bash", str(args.get("command", "")), "```", "```", result[:2500], "```", ""]
                    elif c["name"] == "record" and structured:
                        result = lab.record(args, ep)
                        transcript += [f"**record {args.get('kind')}:** " + "; ".join(f"{k}: {v}" for k, v in args.items() if k != "kind"),
                                       "", f"> {result}", ""]
                    elif c["name"] == "check" and v04:
                        from .selfref import self_check
                        result = self_check(ws, st)
                        transcript += ["**check**", "", "```", result, "```", ""]
                    elif c["name"] == "submit" and structured and (why := lab.can_submit(list(args.get("supported_by") or []))):
                        result = why
                        transcript += [f"> {why}", ""]
                    elif c["name"] == "submit" and used < submissions:
                        used += 1
                        sid = len(subs_all) + 1
                        dest = run_dir / "submissions" / f"s{sid:02d}"
                        dest.mkdir()
                        missing = [f for f in ("graph.json", "model.py") if not (ws / f).exists()]
                        for f in ("graph.json", "equations.json", "model.py"):
                            if (ws / f).exists():
                                (dest / f).write_text((ws / f).read_text())
                        if missing:
                            val, why = None, f"missing {', '.join(missing)}"
                        else:
                            val, why = model_r2((dest / "model.py").read_text(), st.validation)
                            try:
                                _graph_matrix(dest / "graph.json", st.names)
                            except Exception as e:  # noqa: BLE001
                                why += f" graph.json does not parse: {e}"
                        subs_all.append({"id": sid, "episode": ep, "val_r2": None if val is None else round(val, 4),
                                         "error": why, "hypothesis": str(args.get("hypothesis", ""))[:800],
                                         "supported_by": list(args.get("supported_by") or [])})
                        result = (f"Submission #{sid}: " + (f"validation one-step R^2 = {val:.4f} (VAR(1) reference {var1_val:.4f})"
                                                           if val is not None else f"model failed: {why}")
                                  + (f" Note: {why}" if val is not None and why else ""))
                        transcript += [f"**submit #{sid}:** {args.get('hypothesis', '')}", "", f"> {result}", ""]
                    else:
                        result = "No submissions left in this episode." if c["name"] == "submit" else f"Unknown tool {c['name']}"
                except Exception as exc:  # noqa: BLE001  a harness error in one call must not end the study
                    result = f"Harness error in {c['name']}: {type(exc).__name__}: {str(exc)[:200]}. Fix the arguments and retry."
                    harness_errors.append({"episode": ep, "step": step, "tool": c["name"], "error": result})
                    transcript += [f"> {result}", ""]
                trace({"type": "call", "episode": ep, "step": step, "tool": c["name"], "kind": args.get("kind") if c["name"] == "record" else None,
                       "ok": _ok(c["name"], result), "summary": _summary(c["name"], args), "result": result[:300]})
                meter = (f"\n[meter] episode {ep}/{episodes} · step {step}/{max_steps} · submissions {used}/{submissions} · "
                         f"spent ${spent:.4f} of ${budget:.2f} · {time.perf_counter() - t0:.0f} s")
                if used == 0 and max_steps - step <= 2:  # C001: climate built its files, then ran out of steps unsubmitted
                    meter += (f" · {max_steps - step} step(s) left in this episode and nothing submitted: "
                              "submit now (the workspace files are taken as they are)")
                pending.append((c["id"], result + meter))
            if used >= submissions:
                break
        if stop == "episodes done" and pending is not None:
            try:
                reflect = ("The episode is ending. Update notes.md with what you learned and what to try next."
                           + (" Then update playbook.md for the next run, in two sections. '## Strategy': methods, checks and "
                              "cautions that worked or failed, and why; no conclusions about this system's graph, equations or "
                              "coefficients. '## Findings': your conclusions about this system, each with its evidence. The next "
                              "run may get only the Strategy section." if structured else ""))
                text, calls, cost, _, _ = session.send(reflect, pending or None)
                spent += cost
                for c in calls:
                    if c["name"] == "bash":
                        run_shell(str(json.loads(c["arguments"] or "{}").get("command", "")), ws, 30)
            except Exception:  # noqa: BLE001
                pass
        (run_dir / "sessions" / f"s{ep:02d}.md").write_text("\n".join(transcript) + "\n")
        print(f"[{system}] session {ep}: {len([s for s in subs_all if s['episode'] == ep])} submissions, spent ${spent:.4f}", flush=True)
        if stop != "episodes done":
            break
    # selection is truth-free (best validation R^2); every submission is then scored against the truth
    for s in subs_all:
        s["truth"] = truth_scores(run_dir / "submissions" / f"s{s['id']:02d}", st) if s["val_r2"] is not None else {}
    valid = [s for s in subs_all if s["val_r2"] is not None]
    # truth-free checks of every valid submission (#5): stability under a push (training data) and number of terms
    from .selection import choose, stability, terms
    for s_ in valid:
        d_ = run_dir / "submissions" / f"s{s_['id']:02d}"
        s_["growth"] = stability((d_ / "model.py").read_text(), st)
        s_["n_terms"] = terms(d_ / "equations.json")
    by_r2, by_checks = choose(valid, "r2"), choose(valid, "checks")
    chosen = by_checks if v05 else by_r2
    if structured and (ws / "playbook.md").exists():
        hist = Path(root) / "results" / "playbooks" / "history"
        hist.mkdir(parents=True, exist_ok=True)
        text = (ws / "playbook.md").read_text()
        if update_playbook:
            playbook.write_text(text)
        (hist / f"{system}-{run_id}.md").write_text(text)
    progress = {"episodes_run": ep, "submissions": len(subs_all), "spent_usd": round(spent, 5),
                "seconds": round(time.perf_counter() - t0), **(lab.summary() if structured else {})}
    (run_dir / "progress.json").write_text(json.dumps(progress, indent=1))
    summary = {"run_id": run_id, "kind": "study", "system": system, "experiment": experiment, "model": llm.model,
               "harness": "agent-study", "harness_version": {"free": "0.1.1", "structured-0.2": "0.2.2", "structured": "0.3.2", "structured-0.4": "0.4.0", "structured-0.5": "0.5.0"}[protocol],
               "protocol": protocol, "tag": tag, "playbook_mode": playbook_mode, "generation": generation, "refs": refs,
               "prompt": str(prompt_path) if prompt_path else f"prompts/{prompt_file}",
               "progress": progress, "lab": lab.entries, "refusals": lab.refusals, "harness_errors": harness_errors, "spent_usd": round(spent, 5), "stop": stop,
               "episodes": episodes, "submissions": subs_all, "chosen": chosen["id"] if chosen else None,
               "chosen_r2": by_r2["id"] if by_r2 else None, "chosen_checks": by_checks["id"] if by_checks else None,
               "selection_rule": "checks" if v05 else "r2",
               "reference": {"var1_validation_r2": var1_val}, "notes": (ws / "notes.md").read_text()[-4000:]}
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=1, default=float))
    return summary


# ------------------------------------------------------------------ report

def baselines(st: Study) -> dict:
    """The E004 baselines, recomputed on the same held-out data with the same metrics."""
    out = {"var1_heldout_r2": var1_r2(st.train, st.heldout)}
    if st.name == "climate":
        H = st.heldout[0]
        out["persistence_lead6_corr"] = float(np.corrcoef(H[:-6, 0], H[6:, 0])[0, 1])
        f, state = A.var1(st.train), H[:-6]
        for _ in range(6):
            state = f(state)
        out["var1_lead6_corr"] = float(np.corrcoef(state[:, 0], H[6:, 0])[0, 1])
    S = A.granger(st.train, st.max_lag)
    mask = st.labeled if st.labeled is not None else ~np.eye(len(st.names), dtype=bool)
    out["granger_auroc"] = auroc(S[mask], st.truth[mask])
    if st.terms is not None:
        X, dX = A.derivatives(st.train, st.dt)
        if st.name == "grid":
            angles = [n for n in st.names if n.startswith("phi")]
            lib = lambda Z: A.trig_library(Z, st.names, angles)  # noqa: E731
        else:
            lib = lambda Z: A.poly_library(Z, st.names, 3)  # noqa: E731
        Th, lab = lib(X)
        Xi = A.stlsq(Th, dX, 0.1)
        eqs = {st.names[k]: {lab[r]: float(Xi[r, k]) for r in range(len(lab)) if Xi[r, k] != 0} for k in range(len(st.names))}
        out["sindy_terms"] = term_scores(eqs, st.terms, st.names)
        pred = [s[:-1] + (lib(s[:-1])[0] @ Xi) * st.dt for s in st.heldout]
        out["sindy_heldout_r2"] = macro_r2(np.vstack([s[1:] - s[:-1] for s in st.heldout]),
                                           np.vstack([p - s[:-1] for p, s in zip(pred, st.heldout)]))
    return out


def report(summary: dict, root: Path, out_dir: Path) -> Path:
    from .paths import scrub
    st = build(summary["system"], root)
    b = baselines(st)
    rid = summary["run_id"]
    subs = summary["submissions"]
    ch = next((s for s in subs if s["id"] == summary["chosen"]), None)
    f = lambda v: "–" if v is None or (isinstance(v, float) and v != v) else f"{v:.3f}"  # noqa: E731
    md = [f"# Study: {summary['system']} · `{rid}`", "",
          f"Experiment {summary.get('experiment') or '–'} · harness agent-study {summary['harness_version']} · model `{summary['model']}` · "
          f"{summary['episodes']} episodes · ${summary['spent_usd']:.4f} · stop: {summary['stop']}", "",
          "The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; "
          "it is scored here against the truth it never saw, next to the baselines on the same held-out data.", "",
          "## Chosen submission against the baselines", "",
          "| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |", "|---|---|---|---|"]
    if ch:
        t = ch["truth"]
        terms = t.get("terms")
        md.append(f"| **agent, submission #{ch['id']}** | {f(t.get('graph_auroc'))} | "
                  + (f"{terms['recall']:.0%} / {terms['precision']:.0%}" if terms else "–") + f" | {f(t.get('heldout_r2'))} |")
    else:
        md.append("| agent | no valid submission | – | – |")
    sterms = b.get("sindy_terms")
    md.append(f"| Granger (graph) · VAR(1) (model) | {f(b['granger_auroc'])} | – | {f(b['var1_heldout_r2'])} |")
    if sterms:
        md.append(f"| SINDy (equations, model) | – | {sterms['recall']:.0%} / {sterms['precision']:.0%} | {f(b.get('sindy_heldout_r2'))} |")
    md += ["", "## Every submission: does truth-free feedback track the truth?", "",
           "| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |",
           "|---|---|---|---|---|---|---|"]
    for s in subs:
        t = s.get("truth") or {}
        terms = t.get("terms")
        md.append(f"| {s['id']}{' (chosen)' if ch and s['id'] == ch['id'] else ''} | {s['episode']} | {f(s['val_r2'])} | {f(t.get('heldout_r2'))} | "
                  f"{f(t.get('graph_auroc'))} | " + (f"{terms['recall']:.0%} / {terms['precision']:.0%}" if terms else "–")
                  + f" | {(s['hypothesis'] or s.get('error', ''))[:220]} |")
    prog, lab = summary.get("progress") or {}, summary.get("lab") or []
    if lab:
        md += ["", "## Discovery trace (lab notebook)", "",
               f"{prog.get('observations', 0)} observations, {prog.get('hypotheses', 0)} hypotheses "
               f"({', '.join(f'{v} {k}' for k, v in (prog.get('status') or {}).items() if v)}), {prog.get('tests', 0)} tests, "
               f"{prog.get('decisions', 0)} decisions; {prog.get('seconds', 0)} s.", "",
               "| id | episode | kind | content | verdict / status |", "|---|---|---|---|---|"]
        for e in lab:
            content = (e.get("claim") or e.get("text") or f"tests {e.get('hypothesis_id')} with `{e.get('program')}`: {e.get('result', '')}")
            if e["kind"] == "hypothesis":
                content += f" · predicts: {e.get('prediction', '')}" + (f" · refines {e['parent']}" if e.get("parent") else "")
            md.append(f"| {e['id']} | {e['episode']} | {e['kind']} | {content[:300].replace('|', '/')} | {e.get('verdict') or e.get('status') or ''} |")
    md += ["", "Sessions: " + " · ".join(f"[s{e:02d}]({rid}/s{e:02d}.md)" for e in range(1, summary['episodes'] + 1)
                                          if (root / 'runs' / rid / 'sessions' / f's{e:02d}.md').exists()),
           "", "## The agent's notes at the end", "", "```", summary.get("notes", "").strip()[-3000:], "```"]
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / rid
    dest.mkdir(exist_ok=True)
    for sess in sorted((root / "runs" / rid / "sessions").glob("s*.md")):
        (dest / sess.name).write_text(scrub(sess.read_text()))
    path = out_dir / f"{rid}.md"
    path.write_text(scrub("\n".join(md) + "\n"))
    with (out_dir / "studies.jsonl").open("a") as fh:
        fh.write(scrub(json.dumps({**{k: v for k, v in summary.items() if k != "notes"}, "baselines": b}, default=float)) + "\n")
    return path
