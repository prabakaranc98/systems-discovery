"""Tasks as files: any dataset and question becomes a task for the discovery loop and the meta-loop, without code.

A task lives in configs/tasks/<id>.toml:

    [task]
    question    = "Which variables drive which, and by what equations?"     # what the agent is asked to discover
    description = "..."                                                     # what the agent is told; no answers
    time_step   = 0.1
    time_unit   = "s"
    variables   = [{ name = "x1", meaning = "...", units = "..." }, ...]    # observed variables, in column order

    [data]                       # either a CSV of recordings ...
    kind = "csv"
    path = "data/tasks/<id>/data.csv"         # columns: recording, t, then the variables
    train = [0, 1, 2]                         # recording ids per split
    validation = [3]
    heldout = [4]

    [data]                       # ... or equations to simulate (synthetic tasks, e.g. selection systems with headroom)
    kind = "simulate"
    hidden = ["s2"]                           # simulated but not observed: an unobserved common cause or mediator
    x0 = [...]; x0_spread = 0.3; sigma = 0.1; dt = 0.01; every = 10; T = 2500; floor = 0.001 (optional)
    seeds = { train = [0, 1, 2], validation = [50, 51], heldout = [100, 101] }
    [data.terms]                              # right-hand sides over ALL variables, hidden included
    s1 = { "s1" = 1.0, "s1*s2" = -0.5 }

    [truth]                      # optional. Simulated tasks derive it from the terms (direct edges among observed variables)
    edges = [["x1", "x2"]]                    # source drives target
    non_edges = [["x2", "x1"]]                # labeled absences; if given, only labeled pairs are scored
    equations = { x2 = { "x1" = 0.5 } }       # optional: scores equation terms

Without truth a task still runs: it is scored on truth-free measures only (validation R², the check tool's
rollout and stability). `csd task lint` checks a task before any run (docs/TASKS.md): completeness, leakage in the text,
leakage in the workspace, and whether hidden variables make some scored pairs undecidable.
"""
from __future__ import annotations

import csv
import re
import tempfile
import tomllib
from pathlib import Path

import numpy as np

CAUSAL = re.compile(r"\b(drives?|causes?|affects?|leads?|controls?|regulates?|forces?|depends? on|influences?)\b", re.I)


def path(task_id: str, root: Path) -> Path:
    return root / "configs" / "tasks" / f"{task_id}.toml"


def exists(task_id: str, root: Path) -> bool:
    return path(task_id, root).exists()


def load(task_id: str, root: Path) -> dict:
    return tomllib.loads(path(task_id, root).read_text())


def all_ids(root: Path) -> list[str]:
    return sorted(p.stem for p in (root / "configs" / "tasks").glob("*.toml"))


def _simulate(spec: dict, seed: int) -> np.ndarray:
    from .systems.odes import _rhs
    names = list(spec["terms"])
    rng = np.random.default_rng(seed)
    x = np.array(spec["x0"], float) + spec.get("x0_spread", 0.0) * rng.standard_normal(len(names))
    if "floor" in spec:
        x = np.maximum(x, 0.2)
    out = np.empty((spec["T"], len(names)))
    burn = spec.get("burn", 500)
    for step in range(burn + spec["T"] * spec["every"]):
        x = x + spec["dt"] * _rhs(x[None, :], names, spec["terms"])[0] + spec["sigma"] * np.sqrt(spec["dt"]) * rng.standard_normal(len(x))
        if "floor" in spec:
            x = np.maximum(x, spec["floor"])
        if step >= burn and (step - burn) % spec["every"] == 0:
            out[(step - burn) // spec["every"]] = x
    return out


def _graph_from_terms(terms: dict, names: list[str]) -> np.ndarray:
    G = np.zeros((len(names), len(names)), bool)
    for j, target in enumerate(names):
        for term in terms.get(target, {}):
            for i, n in enumerate(names):
                if n in term.replace("^", "*").split("*"):
                    G[i, j] = True
    np.fill_diagonal(G, False)
    return G


def _csv_recordings(file: Path, names: list[str]) -> dict[int, np.ndarray]:
    rows: dict[int, list] = {}
    with file.open() as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.setdefault(int(float(r["recording"])), []).append([float(r[n]) for n in names])
    return {k: np.array(v) for k, v in rows.items()}


def to_study(task_id: str, root: Path, data: bool = True):
    from .study import Study
    spec = load(task_id, root)
    t, d, truth_spec = spec["task"], spec["data"], spec.get("truth", {})
    observed = [v["name"] for v in t["variables"]]
    idx = {n: i for i, n in enumerate(observed)}
    terms = None
    if d["kind"] == "simulate":
        everyone = list(d["terms"])
        keep = [everyone.index(n) for n in observed]
        sim = (lambda s: _simulate(d, s)[:, keep]) if data else (lambda s: np.empty((0, len(keep))))  # noqa: E731
        splits = {k: [sim(s) for s in d["seeds"][k]] for k in ("train", "validation", "heldout")}
        full = _graph_from_terms(d["terms"], everyone)
        truth = full[np.ix_(keep, keep)]                  # direct edges among observed variables only
        labeled = None
        if not d.get("hidden"):
            terms = {n: d["terms"][n] for n in observed}  # equations are scorable only when nothing is hidden
    elif d["kind"] == "csv":
        recs = _csv_recordings(root / d["path"], observed)
        splits = {k: [recs[i] for i in d[k]] for k in ("train", "validation", "heldout")}
        truth = np.zeros((len(observed), len(observed)), bool)
        for a, b in truth_spec.get("edges", []):
            truth[idx[a], idx[b]] = True
        labeled = None
        if truth_spec.get("non_edges"):
            labeled = truth.copy()
            for a, b in truth_spec["non_edges"]:
                labeled[idx[a], idx[b]] = True
        elif not truth_spec.get("edges"):
            labeled = np.zeros_like(truth)              # no truth: nothing is scored against a graph
        if truth_spec.get("equations"):
            terms = truth_spec["equations"]
    else:
        raise ValueError(f"unknown data kind {d['kind']!r} in task {task_id}")
    var_lines = "; ".join(f"{v['name']}: {v.get('meaning', '')}" + (f" ({v['units']})" if v.get("units") else "") for v in t["variables"])
    desc = f"{t['description']} Variables: {var_lines}. Question: {t['question']}"
    st = Study(task_id, observed, float(t["time_step"]), desc, splits["train"], splits["validation"], splits["heldout"],
               truth, labeled=labeled, terms=terms, time_unit=t.get("time_unit", "s"))
    if d["kind"] == "simulate":
        st.substeps = d["every"]  # for the evaluator's interventions
    return st


def lint(task_id: str, root: Path) -> list[str]:
    """Checks before any run (docs/TASKS.md). Each line: 'ok', 'warn' or 'FAIL', then the finding."""
    from .study import _write_workspace
    spec, out = load(task_id, root), []
    t, d = spec["task"], spec["data"]
    for key in ("question", "description", "time_step", "variables"):
        out.append(("ok" if t.get(key) else "FAIL") + f": task.{key} " + ("given" if t.get(key) else "missing"))
    no_units = [v["name"] for v in t.get("variables", []) if not v.get("units")]
    no_meaning = [v["name"] for v in t.get("variables", []) if not v.get("meaning")]
    out.append(("warn" if no_units else "ok") + f": units {'missing for ' + ', '.join(no_units) if no_units else 'given for every variable'}")
    out.append(("warn" if no_meaning else "ok") + f": meaning {'missing for ' + ', '.join(no_meaning) if no_meaning else 'given for every variable'}")
    st = to_study(task_id, root)
    text = t["description"] + " " + t["question"] + " " + " ".join(v.get("meaning", "") for v in t["variables"])
    leaks = []
    for sent in re.split(r"(?<=[.;:])\s+", text):
        if CAUSAL.search(sent):
            for i, a in enumerate(st.names):
                for j, b in enumerate(st.names):
                    if i != j and st.truth[i, j] and re.search(rf"\b{re.escape(a)}\b", sent) and re.search(rf"\b{re.escape(b)}\b", sent):
                        leaks.append(f"{a}→{b}")
    out.append(("FAIL" if leaks else "ok") + f": text leakage {'(a sentence names a true edge with a causal verb: ' + ', '.join(sorted(set(leaks))) + ')' if leaks else 'none'}")
    with tempfile.TemporaryDirectory() as tmp:
        ws = Path(tmp)
        _write_workspace(ws, st)
        rows = sum(1 for f in (ws / "data").glob("*.csv") for _ in f.open()) - 2
        expect = sum(len(x) for x in st.train) + sum(len(x) for x in st.validation)
        out.append(("ok" if rows == expect else "FAIL") + f": held-out data in the workspace: {'none' if rows == expect else rows - expect}")
    n = len(st.names)
    scored = int((st.labeled if st.labeled is not None else ~np.eye(n, dtype=bool)).sum())
    out.append(("ok" if scored else "warn") + f": truth: {int(st.truth.sum())} edges, {scored} pairs scored"
               + ("" if scored else " (truth-free task: scored on validation R² and the check tool only)"))
    if d.get("hidden"):
        out.append(f"warn: hidden variables {', '.join(d['hidden'])}: paths through them are not edges, so a method that "
                   "conditions only on observed variables can report spurious ones (that is the test); equations are not scored")
    lens = [len(x) for x in st.train]
    out.append(("ok" if min(lens) >= 50 else "warn") + f": training recordings: {len(lens)}, lengths {min(lens)}–{max(lens)}")
    return out


def scaffold(csv_file: Path, task_id: str, root: Path) -> Path:
    """A task file from a CSV with columns recording, t, then the variables. Meanings, units and the question to fill in."""
    with Path(csv_file).open() as f:
        header = next(csv.reader(f))
    if header[:2] != ["recording", "t"]:
        raise ValueError("the CSV needs columns recording, t, then the variables")
    recs = sorted({int(float(r[0])) for r in csv.reader(Path(csv_file).open()) if r and r[0] != "recording"})
    k = len(recs)
    tr, va, ho = recs[: max(1, k - 2)], recs[max(1, k - 2): max(1, k - 1)], recs[max(1, k - 1):]
    var_lines = "\n".join(f'  {{ name = "{n}", meaning = "TODO", units = "TODO" }},' for n in header[2:])
    rel = Path(csv_file).resolve()
    try:
        rel = rel.relative_to(root.resolve())
    except ValueError:
        pass
    text = (f'[task]\nquestion = "Which variables drive which, and by what equations?"\n'
            f'description = "TODO: what the data is, how it was recorded. Say nothing about the answer."\n'
            f'time_step = TODO\ntime_unit = "s"\nvariables = [\n{var_lines}\n]\n\n'
            f'[data]\nkind = "csv"\npath = "{rel}"\ntrain = {tr}\nvalidation = {va}\nheldout = {ho}\n\n'
            f'# [truth]\n# edges = [["a", "b"]]\n# non_edges = [["b", "a"]]\n')
    out = path(task_id, root)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text)
    return out
