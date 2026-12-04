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
        if path.name == "prices.toml":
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
