"""Version stamps. Every recorded run carries one, so any two runs can be compared knowing exactly
what differed: harness version, code, config, systems, prompts and model.

Bump HARNESS[...] whenever a change can alter what the loop proposes or how it is scored, and add
an entry to CHANGELOG.md saying what changed, why (decision id) and which experiment measured it.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

from .config import Experiment

HARNESS = {"program-edit": "0.2", "agent-bash": "0.3", "agent-study": "0.3.2"}
SRC = Path(__file__).resolve().parent


def _sha(paths) -> str:
    h = hashlib.sha256()
    for p in sorted(paths):
        h.update(p.name.encode())
        h.update(p.read_bytes())
    return h.hexdigest()[:12]


def stamp(exp: Experiment, harness: str, model: str) -> dict:
    motifs_file = next(exp.path.parent.glob("motifs/*.toml"), None)
    return {
        "harness": harness, "harness_version": HARNESS[harness], "model": model,
        "code_sha": _sha(SRC.glob("*.py")), "config_sha": _sha([exp.path]),
        "motifs_sha": _sha([motifs_file]) if motifs_file else None,
        "prompts_sha": _sha(exp.loop.prompts.glob("*.md")),
    }
