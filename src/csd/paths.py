"""Keep local absolute paths out of anything written under results/ (the repo is public; issue #18)."""
from __future__ import annotations

from pathlib import Path

ROOT = str(Path(__file__).resolve().parents[2])
HOME = str(Path.home())


def scrub(text: str) -> str:
    """Project-relative paths instead of absolute ones; the home folder as ~."""
    return text.replace(ROOT + "/", "").replace(ROOT, ".").replace(HOME, "~")
