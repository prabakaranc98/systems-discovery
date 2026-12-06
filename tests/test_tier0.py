from pathlib import Path

import numpy as np
import pytest

from csd.config import load_experiment
from csd.evaluate import evaluate_code
from csd.figures import motifs_svg, progress_svg
from csd.metrics import auroc
from csd.sandbox import static_check
from csd.simulate import sample_coefficients, spectral_radius
from csd.tasks import make_tasks

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def exp():
    return load_experiment(ROOT / "configs" / "tier0.toml")


@pytest.fixture(scope="module")
def tasks(exp):
    return make_tasks(exp, "search")[::2]  # a subset keeps the tests fast


def test_config_and_truth_graphs(exp):
    assert {m.name: int(m.truth().sum()) for m in exp.motifs} == {
        "chain": 2, "fork": 2, "collider": 2, "backdoor": 3, "mediation": 3, "frontdoor": 2}
    front = next(m for m in exp.motifs if m.name == "frontdoor")
    assert front.observed == ("X", "M", "Y")  # U is hidden


def test_every_config_loads_and_simulates_stably():
    for path in (ROOT / "configs").glob("*.toml"):
        if path.name in ("prices.toml", "tasks.toml", "budgets.toml"):
            continue
        ex = load_experiment(path)
        for k, m in enumerate(ex.motifs):
            assert spectral_radius(sample_coefficients(m, ex.data, np.random.default_rng([0, k]))) < 0.95
        X = make_tasks(ex, "search")[0].X
        assert X.shape[0] == ex.data.T
        assert np.allclose(X.mean(0), 0, atol=1e-10) and np.allclose(X.std(0), 1)


def test_auroc():
    assert auroc([0.9, 0.8, 0.1, 0.2], [1, 1, 0, 0]) == 1.0
    assert auroc([0.1, 0.2, 0.9, 0.8], [1, 1, 0, 0]) == 0.0
    assert auroc([0.5, 0.5, 0.5, 0.5], [1, 1, 0, 0]) == 0.5


def test_static_check():
    assert static_check("import os\ndef discover(X, max_lag): return X") == "import not allowed: os"
    assert static_check("import numpy as np\ndef f(): pass").startswith("no top-level function")
    assert static_check("import numpy as np\ndef discover(X, max_lag):\n    return open('x')").startswith("name not allowed")


def test_seed_is_valid_and_recovers_simple_motifs(exp, tasks):
    r = evaluate_code((ROOT / "programs" / "granger.py").read_text(), tasks, exp)
    assert r.valid, r.reason
    assert r.per_motif["chain"] > 0.9 and r.per_motif["fork"] > 0.9
    assert abs(r.control_auroc - 0.5) < 0.15


def test_order_dependent_program_is_rejected(exp, tasks):
    code = "import numpy as np\ndef discover(X, max_lag):\n    n = X.shape[1]\n    return np.arange(n * n, dtype=float).reshape(n, n)\n"
    r = evaluate_code(code, tasks, exp)
    assert not r.valid and "column-order" in r.reason


def test_nondeterministic_program_is_rejected(exp, tasks):
    code = "import numpy as np\ndef discover(X, max_lag):\n    return np.random.default_rng().random((X.shape[1], X.shape[1]))\n"
    r = evaluate_code(code, tasks, exp)
    assert not r.valid and "deterministic" in r.reason


def test_figures_render(exp):
    assert motifs_svg(exp.motifs).startswith("<svg")
    trace = [{"id": 0, "parent": None, "valid": True, "score": 0.8},
             {"id": 1, "parent": 0, "valid": False, "score": 0.0},
             {"id": 2, "parent": 0, "valid": True, "score": 0.85}]
    assert "<polyline" in progress_svg(trace, "t", "s", 0.84)


def test_identifiability_follows_the_config(exp):
    from csd.assess import bootstrap, identifiability
    ident = {m.name: identifiability(m)[0] for m in exp.motifs}
    assert ident == {"chain": True, "fork": True, "collider": True, "backdoor": True, "mediation": True, "frontdoor": False}
    mean, lo, hi = bootstrap([0.1, 0.2, 0.3, 0.4])
    assert lo <= mean <= hi


def test_evaluation_keeps_per_task_scores_for_intervals(exp, tasks):
    r = evaluate_code((ROOT / "programs" / "granger.py").read_text(), tasks, exp)
    assert len(r.per_task) == len(tasks) and {"motif", "seed", "auroc", "errors_at_k"} <= set(r.per_task[0])


def test_gate_screens_out_a_program_that_does_not_beat_its_parent(exp, tasks):
    from csd.accept import Gate, tree_stats
    code = (ROOT / "programs" / "granger.py").read_text()
    r = evaluate_code(code, tasks, exp)
    gate = Gate(exp, tasks)
    status, val, _ = gate.judge(code, r, r, gate.validate(code))
    assert status == "rejected: screen" and val is None
    rows = [{"id": 0, "parent": None, "status": "seed"}, {"id": 1, "parent": 0, "status": "accepted"},
            {"id": 2, "parent": 1, "status": "rejected: screen"}, {"id": 3, "parent": 1, "status": "invalid"}]
    t = tree_stats(rows)
    assert (t["hypotheses"], t["accepted"], t["max_depth"], t["first_accept"]) == (3, 1, 2, 1)


def test_tuned_baseline_template_is_a_valid_program(exp, tasks):
    from csd.tune import TEMPLATE
    code = TEMPLATE.format(lags=2, ridge=1.0, score="logp", config="test", fit=0.0)
    assert evaluate_code(code, tasks, exp).valid


def test_lab_notebook_enforces_the_protocol(tmp_path):
    from csd.study import LabNotebook
    ws, run = tmp_path / "ws", tmp_path / "run"
    ws.mkdir(); run.mkdir()
    lab = LabNotebook(ws, run, strict=False)  # structured-0.2
    assert "test it" in lab.can_submit(["H1"])
    assert "needs a claim" in lab.record({"kind": "hypothesis", "claim": "x drives y"}, 1)
    assert lab.record({"kind": "hypothesis", "claim": "x drives y", "prediction": "F > 10", "test_plan": "granger"}, 1) == "Recorded H1."
    assert "name the workspace script" in lab.record({"kind": "test", "hypothesis_id": "H1", "result": "F=40", "verdict": "supported"}, 1)
    assert "Unknown hypothesis" in lab.record({"kind": "test", "hypothesis_id": "H7", "program": "t.py", "result": "F=40", "verdict": "supported"}, 1)
    (ws / "t.py").write_text("print(1)")
    assert "now supported" in lab.record({"kind": "test", "hypothesis_id": "H1", "program": "t.py", "result": "F=40", "verdict": "supported"}, 1)
    assert lab.can_submit(["H1"]) == "" and "unknown" in lab.can_submit(["H9"])
    assert lab.summary()["status"]["supported"] == 1 and (run / "lab_programs" / "T1-t.py").exists()
    # C001 crash: several scripts named on a decision must not raise
    assert lab.record({"kind": "decision", "text": "ablate", "program": "a.py; b.py; c.py"}, 1).startswith("Recorded")


def test_lab_notebook_strict_hygiene(tmp_path):
    """agent-study 0.3: data report first, pre-registered criteria, verdicts that follow from them,
    alternatives before 'supported', tests that reproduce when recorded, submissions cite supported only."""
    from csd.study import LabNotebook
    ws, run = tmp_path / "ws", tmp_path / "run"
    ws.mkdir(); run.mkdir()
    lab = LabNotebook(ws, run, names=["x", "y"])
    h = {"kind": "hypothesis", "claim": "x drives y", "prediction": "F > 10", "test_plan": "granger",
         "statistic": "F x->y", "op": ">", "threshold": 10, "about": [{"source": "x", "target": "y", "present": True}]}
    assert "data report" in lab.record(h, 1)
    assert "data report" in lab.record({"kind": "observation", "text": "looks smooth"}, 1)
    assert "name the workspace script" in lab.record({"kind": "observation", "text": "T = 400", "program": "nope.py"}, 1)
    (ws / "eda.py").write_text("print('T = 400, missing 0')")
    assert "did not reproduce" in lab.record({"kind": "observation", "text": "T = 512", "program": "eda.py"}, 1)
    assert lab.record({"kind": "observation", "text": "T = 400, no missing", "program": "eda.py"}, 1).startswith("Recorded")
    assert (run / "lab_programs" / "O1-eda.py").exists()
    assert "pre-register" in lab.record({k: v for k, v in h.items() if k != "threshold"}, 1)
    assert "unknown variable" in lab.record(dict(h, about=[{"source": "x", "target": "q", "present": True}]), 1)
    assert lab.record(h, 1) == "Recorded H1."
    assert lab.record(dict(h, claim="y drives x", rival="H1"), 1) == "Recorded H2."
    (ws / "t.py").write_text("print('F = 40.2')")
    t = {"kind": "test", "hypothesis_id": "H1", "program": "t.py", "result": "F = 40.2", "value": 40.2, "verdict": "refuted"}
    assert "means supported" in lab.record(t, 1)
    assert "alternatives" in lab.record(dict(t, verdict="supported"), 1)
    assert "did not reproduce" in lab.record(dict(t, verdict="supported", value=93.1, alternatives="no third variable; lags fixed"), 1)
    assert "now supported" in lab.record(dict(t, verdict="supported", alternatives="only two variables, so no confounder"), 1)
    assert lab.entries[-1]["value"] == 40.2 and lab.hypotheses()["H1"]["about"][0]["present"] is True
    assert lab.can_submit(["H1"]) == ""
    assert "only supported" in lab.can_submit(["H1", "H2"])


def test_term_canonicalisation():
    from csd.study import canonical, term_scores
    assert canonical("sin(phi3 - phi2)", 2.0, ["phi2", "phi3"]) == ("sin(phi2-phi3)", -2.0)
    assert canonical("x2*x1^2", 1.0, ["x1", "x2"]) == ("x1^2*x2", 1.0)
    s = term_scores({"v1": {"x1^3": -4.0, "x1": 4.0, "v9": 0.1}}, {"v1": {"x1^3": -4.0, "x1": 4.0}}, ["x1", "v1", "v9"])
    assert s["recall"] == 1.0 and abs(s["precision"] - 2 / 3) < 1e-9


def test_campaign_budget_and_units(tmp_path):
    from csd.campaign import command, load
    cfg = tmp_path / "c.toml"
    cfg.write_text('[campaign]\nname = "t"\nsystems = ["particles", "grid"]\nprotocols = ["structured", "free"]\n'
                   'replicates = 2\nbudget_per_study = 0.5\nbudget_total = 3.0\n')
    with pytest.raises(ValueError, match="exceeds budget_total"):
        load(cfg)  # 8 studies x $0.50 > $3
    cfg.write_text(cfg.read_text().replace("budget_total = 3.0", "budget_total = 4.0"))
    c = load(cfg)
    assert len(c.units()) == 8 and len({u["tag"] for u in c.units()}) == 2
    assert "--no-playbook-update" in command(c, c.units()[0])


def test_playbook_inheritance_withholds_findings(tmp_path):
    from csd.study import inherit
    pb = tmp_path / "grid.md"
    assert "No runs yet" in inherit(pb, "grid", "strategy")
    pb.write_text("# Playbook\nedges 1-2, 2-3\n")  # unsplit, as before 0.3.2
    assert "1-2" not in inherit(pb, "grid", "strategy")
    pb.write_text("# Playbook\n## Strategy\nuse bus-local fits\n## Findings\nedges 1-2, 2-3\n")
    assert "1-2" not in inherit(pb, "grid", "strategy") and "bus-local" in inherit(pb, "grid", "strategy")
    assert "1-2" in inherit(pb, "grid", "full") and "No runs yet" in inherit(pb, "grid", "none")


def test_study_loop_end_to_end_with_a_scripted_model(tmp_path):
    """The whole study loop without an API: a scripted model runs bash, sends a bad call, then stops."""
    import json as _json
    from pathlib import Path as _P
    from csd.study import run_study

    class Session:
        chars = 0
        def __init__(self):
            self.turn = 0
        def send(self, user=None, results=None):
            self.turn += 1
            calls = {1: [{"id": "a", "name": "bash", "arguments": '{"command": "ls data"}'}],
                     2: [{"id": "b", "name": "submit", "arguments": "{not json"}]}.get(self.turn, [])
            return "thinking", calls, 0.001, 100, 20

    class FakeLLM:
        model = "scripted"
        def session(self, system, tools):
            return Session()
        def worst_case_cost(self, chars):
            return 0.0

    root = _P(__file__).resolve().parents[1]
    s = run_study("particles", root, FakeLLM(), tmp_path, episodes=1, submissions=1, budget=1.0, max_steps=4,
                  protocol="free", update_playbook=False)
    trace = [_json.loads(x) for x in (tmp_path / s["run_id"] / "trace.jsonl").read_text().splitlines()]
    calls = [e for e in trace if e["type"] == "call"]
    assert [c["tool"] for c in calls] == ["bash", "submit"] and calls[0]["ok"] and not calls[1]["ok"]
    assert len(s["harness_errors"]) == 1 and s["submissions"] == [] and any(e["type"] == "step" for e in trace)


def test_model_budget_ledger(tmp_path):
    import json as _json
    from csd.campaign import check_model_budget
    (tmp_path / "configs").mkdir()
    (tmp_path / "configs" / "budgets.toml").write_text('[project]\ntotal = 100.0\n[models]\n"gpt-6-sol" = 10.0\n')
    run = tmp_path / "runs" / "20261204-000000-study-grid"
    run.mkdir(parents=True)
    (run / "summary.json").write_text(_json.dumps({"model": "gpt-6-sol", "spent_usd": 6.5}))
    assert check_model_budget(tmp_path, "gpt-6-sol", 3.0) == ""
    assert "over the model's total budget" in check_model_budget(tmp_path, "gpt-6-sol", 4.0)
    assert check_model_budget(tmp_path, "gpt-6-luna", 99.0) == ""


def test_v04_existence_rule_state_brief_and_check(tmp_path):
    from csd.selfref import self_check, state_brief
    from csd.study import LabNotebook, build
    from pathlib import Path as _P
    ws, run = tmp_path / "ws", tmp_path / "run"
    ws.mkdir(); run.mkdir()
    lab = LabNotebook(ws, run, names=["x", "y"], typed=True)
    (ws / "eda.py").write_text("print('T = 400')")
    lab.record({"kind": "observation", "text": "T = 400", "program": "eda.py"}, 1)
    h = {"kind": "hypothesis", "claim": "x drives y", "prediction": "p < 0.01", "test_plan": "F-test",
         "statistic": "fractional MSE gain", "op": ">", "threshold": 0.01, "about": [{"source": "x", "target": "y", "present": True}]}
    assert "test_type" in lab.record(h, 1)
    assert "error control" in lab.record(dict(h, test_type="existence"), 1)
    assert lab.record(dict(h, test_type="existence", statistic="F-test p-value", op="<"), 1) == "Recorded H1."
    assert lab.record(dict(h, test_type="magnitude", claim="x drives y strongly"), 1) == "Recorded H2."
    brief = state_brief(lab.entries, [], ["x", "y"])
    assert "Data report O1" in brief and "never tested: H1, H2" in brief and "y→x" in brief
    root = _P(__file__).resolve().parents[1]
    st = build("particles", root)
    (ws / "model.py").write_text("import numpy as np\ndef predict(X):\n    return np.asarray(X) * 1.0\n")
    out = self_check(ws, st)
    assert "rollout 10 step(s)" in out and "push of 3 SD" in out


def test_meta_loop_with_a_scripted_analyst():
    """The meta-loop path end to end without an API: placeholders kept, leaks rejected, outputs written."""
    import json as _json
    import shutil
    from pathlib import Path as _P
    from csd.llm import Reply
    from csd.meta import _cooked, _leaks, _raw, analyze
    root = _P(__file__).resolve().parents[1]
    parent = root / "prompts" / "study_structured_0.4.md"
    raw = _raw(parent.read_text())
    assert _cooked(raw) == parent.read_text()
    assert _leaks(raw, raw + "\nAlways test x1 against v2.", {"x1", "v2"}) and not _leaks(raw, raw + "\nReplicate.", {"x1"})
    if not (root / "results" / "campaigns" / "c005-v04-luna.json").exists():
        return

    class Stub:
        model = "scripted"
        def complete(self, system, user):
            body = {"diagnosis": [{"failure": "f", "evidence": "e", "cause": "c"}],
                    "changes": [{"kind": "prompt", "change": "c", "why": "w", "predicted_effect": "p"}],
                    "revised_prompt": raw + "\nReplicate every supported claim once."}
            return Reply(_json.dumps(body), 10, 10, 0.0)

    out = analyze(root, "c005-v04-luna", 999, Stub(), parent)
    try:
        a = _json.loads((out / "analysis.json").read_text())
        assert a["prompt_problems"] == [] and (out / "prompt.md").read_text().format(allowed_imports="numpy", submissions=2)
    finally:
        shutil.rmtree(out)


def test_metasearch_noise_aware_front_and_prescription():
    from csd.metasearch import dominates, front, load_spec, prescription
    from pathlib import Path as _P
    base = {"graph AUROC": 0.8, "supported claims true": 0.8, "refuted claims false": 0.5, "causal check": 0.5}
    a = {"id": "a", "selection": dict(base)}
    b = {"id": "b", "selection": {**base, "graph AUROC": 0.84}}          # better, but inside the noise margin
    c = {"id": "c", "selection": {**base, "graph AUROC": 0.95}}          # better beyond noise, nothing worse
    d = {"id": "d", "selection": {**base, "causal check": 0.9, "graph AUROC": 0.6}}  # a trade-off
    assert not dominates(b, a) and dominates(c, a) and not dominates(d, c)
    assert {n["id"] for n in front([a, b, c, d])} == {"c", "d"}
    assert prescription("Use a p-value and a bootstrap.") > prescription("Find what drives what.") == 0
    root = _P(__file__).resolve().parents[1]
    spec = load_spec(root / "configs" / "metasearch" / "m001.toml")
    assert set(spec.selection).isdisjoint(spec.training + spec.test) and set(spec.training).isdisjoint(spec.test)


def test_any_task_is_a_file(tmp_path):
    """A CSV task scaffolded, linted and built without code; equation-defined tasks with a hidden variable."""
    import csv as _csv
    import numpy as _np
    from pathlib import Path as _P
    from csd import taskspec
    from csd.study import build
    root = _P(__file__).resolve().parents[1]
    st = build("chain4-hidden", root)
    assert st.names == ["u1", "u2", "u3"] and st.terms is None
    assert st.truth[1, 2] and not st.truth[0, 1]       # u1 and u2 interact only through the hidden h: no direct edge
    rng = _np.random.default_rng(0)
    f = tmp_path / "d.csv"
    with f.open("w", newline="") as fh:
        w = _csv.writer(fh)
        w.writerow(["recording", "t", "p", "q"])
        for rec in range(5):
            x = _np.zeros(2)
            for t in range(120):
                x = 0.9 * x + _np.array([0.0, 0.5 * x[0]]) + rng.standard_normal(2) * 0.1
                w.writerow([rec, t, *x])
    fake = tmp_path / "proj"
    (fake / "configs" / "tasks").mkdir(parents=True)
    out = taskspec.scaffold(f, "toy", fake)
    text = out.read_text().replace("time_step = TODO", "time_step = 1").replace('meaning = "TODO", units = "TODO"', 'meaning = "a signal", units = "volts"')
    text += '\n[truth]\nedges = [["p", "q"]]\n'
    out.write_text(text)
    st = taskspec.to_study("toy", fake)
    assert len(st.train) == 3 and st.truth[0, 1] and not st.truth[1, 0]
    assert not any(x.startswith("FAIL") for x in taskspec.lint("toy", fake))


def test_project_cap_and_power(tmp_path):
    import json as _json
    from csd.cost import check, power
    (tmp_path / "configs").mkdir()
    (tmp_path / "configs" / "budgets.toml").write_text('[project]\ntotal = 10.0\n[models]\n"gpt-6-sol" = 5.0\n')
    run = tmp_path / "runs" / "20261204-000000-study-grid"
    run.mkdir(parents=True)
    (run / "summary.json").write_text(_json.dumps({"model": "gpt-6-luna", "spent_usd": 9.5, "experiment": "E1"}))
    assert check(tmp_path, "gpt-6-luna", 0.4) == ""
    assert "project budget" in check(tmp_path, "gpt-6-luna", 0.6)
    assert power(0.1) > power(0.2) and power(0.1) == 18


def test_scrub_removes_local_paths():
    from csd.paths import HOME, ROOT, scrub
    text = f"error in {ROOT}/runs/x/workspace/a.py and {HOME}/elsewhere"
    out = scrub(text)
    assert ROOT not in out and HOME not in out and "runs/x/workspace/a.py" in out and "~/elsewhere" in out


def test_metasearch_tracks_breadth_and_scores_named_measures():
    from csd.metasearch import TRACKED, stat
    st = [{"system": "a", "hyps": 6, "roots": 3, "never": 1, "decided": 4, "subs": 2, "auroc": 0.8, "causal": None,
           "sup": (3, 4), "ref": (1, 2)},
          {"system": "a", "hyps": 4, "roots": 1, "never": 0, "decided": 2, "subs": 1, "auroc": 0.6, "causal": None,
           "sup": (1, 1), "ref": (0, 0)}]
    assert stat(st, "roots per study", ["a"]) == 2 and stat(st, "decided pairs per study", ["a"]) == 3
    assert stat(st, "causal check", ["a"]) is None          # not offered to the analyst on such systems
    assert set(TRACKED) >= {"roots per study", "never tested per study"}


def test_v05_finish_before_branching_and_edge_refutation(tmp_path):
    from csd.study import LabNotebook
    ws, run = tmp_path / "ws", tmp_path / "run"
    ws.mkdir(); run.mkdir()
    lab = LabNotebook(ws, run, names=["x", "y", "z"], typed=True, max_open=2, edge_refutation=True)
    (ws / "eda.py").write_text("print('T = 400')")
    lab.record({"kind": "observation", "text": "T = 400", "program": "eda.py"}, 1)
    h = {"kind": "hypothesis", "claim": "x drives y", "prediction": "gain > 0.01", "test_plan": "fit",
         "statistic": "R2 gain", "op": ">", "threshold": 0.01, "test_type": "prediction",
         "about": [{"source": "x", "target": "y", "present": True}]}
    assert lab.record(h, 1) == "Recorded H1." and lab.record(dict(h, claim="z drives y"), 1) == "Recorded H2."
    assert "finish before branching" in lab.record(dict(h, claim="x drives z"), 1)
    (ws / "t.py").write_text("print('gain = 0.004')")
    refute = {"kind": "test", "hypothesis_id": "H1", "program": "t.py", "result": "gain = 0.004", "value": 0.004, "verdict": "refuted"}
    assert "needs an existence test" in lab.record(refute, 1)            # a prediction-typed edge claim cannot be refuted
    assert "now inconclusive" in lab.record(dict(refute, verdict="inconclusive"), 1)
    assert lab.record(dict(h, claim="x drives z"), 1) == "Recorded H3."   # H1 closed: room to branch again


def test_v05_study_records_both_choices(tmp_path):
    import json as _json
    from pathlib import Path as _P
    from csd.study import run_study

    class S:
        chars = 0
        def __init__(self):
            self.turn = 0
        def send(self, user=None, results=None):
            self.turn += 1
            return "t", [], 0.0, 1, 1

    class L:
        model = "scripted"
        def session(self, system, tools):
            return S()
        def worst_case_cost(self, c):
            return 0.0

    s = run_study("chain3", _P(__file__).resolve().parents[1], L(), tmp_path, episodes=1, submissions=1, budget=1.0,
                  max_steps=2, protocol="structured-0.5", update_playbook=False)
    assert s["harness_version"] == "0.5.0" and s["selection_rule"] == "checks" and "chosen_r2" in s and "chosen_checks" in s


def test_hypothesis_quality_replays_decisions(tmp_path):
    import json as _json
    import numpy as _np
    from csd.hypqual import study_quality
    from csd.study import Study
    st = Study("toy", ["x", "y"], 1.0, "", [], [], [], _np.array([[False, True], [False, False]]))
    run = tmp_path / "run"
    (run / "submissions" / "s01").mkdir(parents=True)
    (run / "submissions" / "s01" / "graph.json").write_text(_json.dumps({"edges": [{"source": "x", "target": "y", "score": 0.9}]}))
    lab = [{"id": "H1", "kind": "hypothesis", "episode": 1, "threshold": 0.01, "status": "supported",
            "about": [{"source": "x", "target": "y", "present": True}]},
           {"id": "H2", "kind": "hypothesis", "episode": 1, "threshold": 0.01, "status": "supported",
            "about": [{"source": "y", "target": "x", "present": True}]},
           {"id": "T1", "kind": "test", "episode": 1, "hypothesis_id": "H1", "verdict": "supported"},
           {"id": "T2", "kind": "test", "episode": 1, "hypothesis_id": "H2", "verdict": "supported"}]
    (run / "summary.json").write_text(_json.dumps({"run_id": "r", "system": "toy", "lab": lab, "chosen": 1, "submissions": []}))
    q = study_quality(tmp_path, run, st)
    assert q["decision_precision"] == 0.5 and q["trajectory"] == [0, 1, 0] and q["coherence"] == 0.5


def test_readme_figures_are_readable():
    """Every SVG the README shows is readable on a phone and a desktop (docs/FIGURES.md)."""
    from pathlib import Path as _P
    from csd.figlint import measure, page_figures
    root = _P(__file__).resolve().parents[1]
    bad = {str(f.relative_to(root)): m["fails"] for f in page_figures(root / "README.md") if (m := measure(f))["fails"]}
    assert not bad, bad


def test_figlint_measures_text_as_rendered(tmp_path):
    from csd.figlint import measure
    wide = tmp_path / "wide.svg"  # 1600 px wide, 8 px text: about 4 px in a desktop column
    wide.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="400" viewBox="0 0 1600 400">'
                    '<rect width="1600" height="400" fill="#ffffff"/><text style="font-size: 8px">a label</text></svg>')
    m = measure(wide)
    assert m["min_px_desktop"] == 4.2 and "text too small on a desktop" in m["fails"] and "too wide for its height" in m["fails"]
    ok = tmp_path / "ok.svg"
    ok.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="720" height="500" viewBox="0 0 720 500"><style>'
                  '.d text { font-size:16px; } .d .ds { font-size:14px; }</style><rect width="720" height="500" fill="#ffffff"/>'
                  '<text class="db">a long line of body text here</text><text class="ds">note</text></svg>')
    m = measure(ok)
    assert m["fails"] == [] and m["body_px_phone"] == 8.0 and m["min_px_desktop"] == 14.0


def test_hypothesis_generation_and_test_discrimination(tmp_path):
    """Generation scored when a hypothesis is made; tests scored on whether they separate right claims from wrong."""
    import json as _json
    import numpy as _np
    from csd.hypqual import pooled, study_quality
    from csd.study import Study
    st = Study("toy", ["x", "y"], 1.0, "", [], [], [], _np.array([[False, True], [False, False]]))  # truth: x -> y only
    run = tmp_path / "run"
    run.mkdir()
    e = lambda s, t, p: [{"source": s, "target": t, "present": p}]  # noqa: E731
    lab = [{"id": "H1", "kind": "hypothesis", "about": e("x", "y", True)},
           {"id": "T1", "kind": "test", "hypothesis_id": "H1", "verdict": "supported"},             # right claim supported
           {"id": "H2", "kind": "hypothesis", "about": e("y", "x", True)},
           {"id": "T2", "kind": "test", "hypothesis_id": "H2", "verdict": "supported"},             # wrong claim supported
           {"id": "H3", "kind": "hypothesis", "about": e("x", "y", True), "rival": "H4"},           # repeats a settled claim
           {"id": "H4", "kind": "hypothesis", "about": e("y", "x", False)},                         # absence; never tested
           {"id": "T3", "kind": "test", "hypothesis_id": "H3", "verdict": "refuted"}]               # right claim refuted
    (run / "summary.json").write_text(_json.dumps({"run_id": "r", "system": "toy", "lab": lab, "submissions": []}))
    q = study_quality(tmp_path, run, st)
    assert q["gen_precision"] == 0.75 and q["gen_chance"] == 0.5 and q["gen_recall"] == 1.0
    assert q["repeats"] == 0.25 and q["already_settled"] == 0.25 and q["absent_claims"] == 1 / 3
    assert q["rivals"] == 0.5 and q["competing_pairs"] == 0.5 and q["never_tested"] == 0.25
    assert q["sdt"] == {"tp": 1, "fn": 1, "fp": 1, "tn": 0} and q["test_sensitivity"] == 0.5 and q["test_specificity"] == 0.0
    assert q["outcomes"] == {"never tested": 1, "undecided": 0, "no truth to check": 0, "decided right": 1, "decided wrong": 2}
    P = pooled([q])
    assert abs(P["decisions_right"] - 1 / 3) < 1e-9 and abs(P["claims_right_decided"] - 2 / 3) < 1e-9
    assert abs(P["testing_value"] + 1 / 3) < 1e-9  # testing threw out a right claim and caught no wrong one
