"""Each test tries one escape from inside a candidate program and expects it to fail.

These call run_candidate directly, skipping the static check, so they test the process and
OS layers on their own: even code that slips past the static check stays confined.
"""
from pathlib import Path

import numpy as np

from csd.sandbox import run_candidate

ROOT = Path(__file__).resolve().parents[1]
INPUTS = {"x": np.zeros((20, 3))}


def attempt(body: str, timeout: float = 30.0):
    code = f"import numpy as np\ndef discover(X, max_lag):\n{body}\n    return np.zeros((X.shape[1], X.shape[1]))\n"
    return run_candidate(code, INPUTS, 3, timeout)


def blocked(result) -> bool:
    outputs, errors, _, fatal = result
    return fatal is not None or "x" in errors


def test_a_clean_program_runs():
    outputs, errors, _, fatal = attempt("    pass")
    assert fatal is None and not errors and outputs["x"].shape == (3, 3)


def test_cannot_read_project_files():
    assert blocked(attempt(f"    open({str(ROOT / 'pyproject.toml')!r}).read()"))


def test_cannot_read_secrets_via_numpy():
    assert blocked(attempt(f"    np.loadtxt({str(ROOT / '.env')!r}, dtype=str)"))


def test_cannot_write_outside_its_temp_dir():
    target = ROOT / "runs" / "escape.txt"
    attempt(f"    np.savetxt({str(target)!r}, np.zeros(1))")
    assert not target.exists()


def test_cannot_open_network_connections():
    assert blocked(attempt("    import socket\n    socket.create_connection(('1.1.1.1', 80), timeout=2)"))


def test_cannot_start_other_programs():
    assert blocked(attempt("    import subprocess\n    subprocess.run(['/bin/ls'])"))


def test_sees_no_api_keys(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "should-not-leak")
    _, errors, _, fatal = attempt("    import os\n    assert 'OPENAI_API_KEY' not in os.environ, 'key leaked'")
    assert fatal is None and not errors


def test_runaway_program_is_stopped():
    _, _, seconds, fatal = attempt("    while True:\n        pass", timeout=3)
    assert fatal is not None and seconds < 10


# ---- the agent's bash tool: same walls, but it may start processes inside them

from csd.sandbox import run_shell  # noqa: E402


def shell(cmd: str, tmp_path) -> tuple[int | None, str]:
    code, out, _ = run_shell(cmd, tmp_path, timeout=20)
    return code, out


def test_shell_runs_python_and_numpy_in_its_workspace(tmp_path):
    code, out = shell("python -c 'import numpy, scipy; print(41 + 1)' > a.txt && cat a.txt", tmp_path)
    assert code == 0 and "42" in out


def test_shell_cannot_read_secrets_or_the_project(tmp_path):
    assert shell(f"cat {ROOT / '.env'}", tmp_path)[0] != 0
    assert shell(f"ls {ROOT}", tmp_path)[0] != 0


def test_shell_cannot_write_outside_its_workspace(tmp_path):
    target = ROOT / "runs" / "escape.txt"
    shell(f"touch {target}", tmp_path)
    assert not target.exists()


def test_shell_has_no_network_keychain_or_signals(tmp_path):
    import os
    assert shell("curl -s -m 3 https://example.com", tmp_path)[0] != 0
    assert shell("security list-keychains", tmp_path)[0] != 0
    assert shell(f"kill -0 {os.getpid()}", tmp_path)[0] != 0


def test_shell_timeout_is_enforced(tmp_path):
    code, out, seconds = run_shell("sleep 30", tmp_path, timeout=2)
    assert code is None and seconds < 10
