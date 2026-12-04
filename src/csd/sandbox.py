"""Run a candidate program confined. LLM-written code is untrusted; it gets five layers:

  1. static check   only allowed imports; no open/exec/eval/__import__; no dunder attributes
  2. data boundary  the child receives input series only; ground truth stays in the parent
  3. clean process  isolated Python (-I), empty environment (no API keys), fresh temp dir as
                    working directory, one thread, CPU-time and file-size limits, wall timeout
  4. OS sandbox     macOS seatbelt: no network, no system services (keychain), no signals to other
                    processes, writes only inside its own folder, no reads under /Users except that
                    folder, the Python install and the virtualenv. Candidate programs also may not
                    start processes; the agent's bash tool may, inside the same walls
  5. verification   tests/test_confinement.py tries each escape and expects it to fail

Fails closed: without an OS sandbox it refuses to run, unless CSD_UNSAFE_NO_OS_SANDBOX=1.
"""
from __future__ import annotations

import ast
import json
import os
import resource
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

ALLOWED_IMPORTS = {"numpy", "scipy", "math", "itertools", "functools", "collections", "typing", "__future__"}
FORBIDDEN_NAMES = {"open", "exec", "eval", "compile", "__import__", "input", "breakpoint", "globals", "locals", "vars"}
MAX_FILE_BYTES = 64 * 2**20

_RUNNER = r'''
import importlib.util, json, sys
import numpy as np
spec = importlib.util.spec_from_file_location("candidate", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
data = np.load(sys.argv[2])
max_lag = int(sys.argv[4])
fn = sys.argv[5] if len(sys.argv) > 5 else "discover"
call = (lambda X: mod.discover(X, max_lag)) if fn == "discover" else (lambda X: getattr(mod, fn)(X))
out, errs = {}, {}
for key in data.files:
    try:
        out[key] = np.asarray(call(data[key].copy()), dtype=float)
    except Exception as e:
        errs[key] = f"{type(e).__name__}: {e}"
np.savez(sys.argv[3], **out)
with open(sys.argv[3] + ".errors.json", "w") as f:
    json.dump(errs, f)
'''

_PROFILE = """(version 1)
(allow default)
(deny network*)
(deny mach-lookup)
(deny signal)
(allow signal (target same-sandbox))
{processes}
(deny file-write*)
(allow file-write* (subpath "{home}") (literal "/dev/null") (regex #"^/dev/fd/") (regex #"^/dev/tty"))
(deny file-read* (subpath "/Users") (subpath "/Volumes"))
(allow file-read* (subpath "{home}") (subpath "{venv}") (subpath "{base}"))
"""


def profile(home: Path, processes: bool) -> str:
    """Seatbelt profile confining a process to `home`. processes=False also forbids starting any."""
    return _PROFILE.format(home=os.path.realpath(home), venv=os.path.realpath(sys.prefix),
                           base=os.path.realpath(sys.base_prefix), processes="" if processes else "(deny process-fork)")


def static_check(code: str, required: str = "discover") -> str | None:
    """Return a reason the code is rejected, or None if it passes."""
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return f"syntax error: {e}"
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split(".")[0] not in ALLOWED_IMPORTS:
                    return f"import not allowed: {a.name}"
        elif isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[0] not in ALLOWED_IMPORTS:
                return f"import not allowed: {node.module}"
        elif isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            return f"name not allowed: {node.id}"
        elif isinstance(node, ast.Attribute) and node.attr.startswith("__") and node.attr != "__init__":
            return f"dunder attribute not allowed: {node.attr}"
    if not any(isinstance(n, ast.FunctionDef) and n.name == required for n in tree.body):
        return f"no top-level function named {required}"
    return None


def _confine(home: Path, cmd: list[str], processes: bool, profile_path: Path) -> list[str]:
    if shutil.which("sandbox-exec"):
        profile_path.write_text(profile(home, processes))
        return ["sandbox-exec", "-f", str(profile_path), *cmd]
    if os.environ.get("CSD_UNSAFE_NO_OS_SANDBOX") == "1":
        return cmd
    raise RuntimeError("no OS sandbox (sandbox-exec) found; refusing to run untrusted code. "
                       "Set CSD_UNSAFE_NO_OS_SANDBOX=1 to accept the risk, or run inside a container.")


def _env(home: Path) -> dict[str, str]:
    return {"PATH": f"{os.path.realpath(Path(sys.executable).parent)}:/usr/bin:/bin", "HOME": str(home), "TMPDIR": str(home),
            "PYTHONDONTWRITEBYTECODE": "1", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1",
            "MKL_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "1", "LANG": "C.UTF-8"}


def _limits(cpu_seconds: int):
    def apply() -> None:
        resource.setrlimit(resource.RLIMIT_CPU, (cpu_seconds, cpu_seconds))
        resource.setrlimit(resource.RLIMIT_FSIZE, (MAX_FILE_BYTES, MAX_FILE_BYTES))
    return apply


def run_candidate(code: str, inputs: dict[str, np.ndarray], max_lag: int, timeout: float = 120.0, fn: str = "discover"):
    """Run discover(X, max_lag) (or another function fn(X)) on every input, confined.
    Returns (outputs, errors, seconds, fatal_error)."""
    with tempfile.TemporaryDirectory(prefix="csd_") as tmp_name:
        tmp = Path(os.path.realpath(tmp_name))
        (tmp / "candidate.py").write_text(code)
        (tmp / "runner.py").write_text(_RUNNER)
        np.savez(tmp / "inputs.npz", **inputs)
        out_path = tmp / "outputs.npz"
        env = _env(tmp)
        cmd = _confine(tmp, [sys.executable, "-I", "runner.py", "candidate.py", "inputs.npz", str(out_path), str(max_lag), fn],
                       processes=False, profile_path=tmp / "profile.sb")
        start = time.perf_counter()
        try:
            proc = subprocess.run(cmd, cwd=tmp, env=env, capture_output=True, text=True, timeout=timeout,
                                  preexec_fn=_limits(int(timeout) + 1))
        except subprocess.TimeoutExpired:
            return {}, {}, time.perf_counter() - start, f"timeout after {timeout:.0f}s"
        seconds = time.perf_counter() - start
        if proc.returncode != 0 or not out_path.exists():
            tail = proc.stderr.strip().splitlines()[-3:]
            return {}, {}, seconds, f"crashed (exit {proc.returncode}): " + " | ".join(tail)
        with np.load(out_path) as d:
            outputs = {k: d[k] for k in d.files}
        errors = json.loads(Path(str(out_path) + ".errors.json").read_text())
        return outputs, errors, seconds, None


def run_shell(command: str, workspace: Path, timeout: float, max_chars: int = 4000) -> tuple[int | None, str, float]:
    """The agent's bash tool: run a command confined to `workspace`. Returns (exit code, output, seconds).
    Output keeps the head and tail when longer than max_chars, so large outputs do not flood the context."""
    workspace = Path(os.path.realpath(workspace))
    (workspace / ".sandbox").mkdir(exist_ok=True)
    cmd = _confine(workspace, ["/bin/bash", "-c", command], processes=True, profile_path=workspace / ".sandbox" / "profile.sb")
    start = time.perf_counter()
    try:
        proc = subprocess.run(cmd, cwd=workspace, env=_env(workspace), capture_output=True, text=True, timeout=timeout,
                              preexec_fn=_limits(int(timeout) + 1))
        code, out = proc.returncode, (proc.stdout + proc.stderr)
    except subprocess.TimeoutExpired as e:
        code, out = None, f"{(e.stdout or b'').decode(errors='replace') if isinstance(e.stdout, bytes) else (e.stdout or '')}\n[timed out after {timeout:.0f}s]"
    if len(out) > max_chars:
        half = max_chars // 2
        out = f"{out[:half]}\n[... {len(out) - max_chars} characters cut ...]\n{out[-half:]}"
    return code, out, time.perf_counter() - start
