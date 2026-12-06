"""Readability of the figures a page shows, measured (free): how large their text renders on a phone and on a desktop.

GitHub scales an image down to the column it sits in, never up. A figure 1300 px wide with 8 pt labels shows those labels
at about 5 px on a desktop and 2 px on a phone. So the rules (docs/FIGURES.md) are checked as numbers:

  width     the figure's natural width; wider than the column only shrinks the text
  text      the smallest and the most common font size, in CSS px, once scaled to the column (desktop 840 px, phone 360 px)
  aspect    width over height; very wide figures are the ones that become unreadable on a phone
  night     an opaque background or night colours, so a dark theme does not swallow dark text

`csd figlint` checks every SVG a markdown page links, and the test suite checks the README.
"""
from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

DESKTOP, PHONE = 840, 360
BARS = {"desktop_min": 11.0, "phone_body": 7.5, "aspect": 2.4, "width": 1000}
_UNIT = {"pt": 4 / 3, "px": 1.0, "": 1.0}
_IMG = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)|<img[^>]+src=\"([^\"]+)\"")


def _length(v: str | None) -> float | None:
    if not v:
        return None
    m = re.match(r"([\d.]+)\s*(pt|px)?$", v.strip())
    return float(m.group(1)) * _UNIT[m.group(2) or ""] if m else None


def _text_sizes(s: str) -> list[float]:
    """(font size in user units, characters) for every <text>: its inline style or attribute, else its class rule in
    the <style> block, else the default rule for text."""
    style = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", s, re.S))
    style = re.sub(r"@media[^{]*\{(?:[^{}]*\{[^}]*\})*[^}]*\}", "", style)  # night rules change colour, not size
    by_class = {c: float(v) for c, v in re.findall(r"\.([\w-]+)\s*\{[^}]*?font-size:\s*([\d.]+)px", style)}
    default = re.search(r"text\s*\{[^}]*?font-size:\s*([\d.]+)px", style)
    default = float(default.group(1)) if default else 16.0
    out = []
    for tag, content in re.findall(r"(<text\b[^>]*>)(.*?)</text>", s, re.S):
        m = (re.search(r"font-size:\s*([\d.]+)px", tag) or re.search(r'font-size="([\d.]+)', tag)
             or re.search(r"font:\s*(?:\w+\s+)*?([\d.]+)px", tag))
        cls = (re.search(r'class="([^"]+)"', tag) or [None, ""])[1].split()
        size = float(m.group(1)) if m else next((by_class[c] for c in reversed(cls) if c in by_class), default)
        out.append((size, max(1, len(re.sub(r"<[^>]+>", "", content).strip()))))
    return out


def measure(path: Path) -> dict:
    s = path.read_text()
    head = s[: s.find(">", s.find("<svg")) + 1]
    w = _length((re.search(r'\bwidth="([^"]+)"', head) or [None, None])[1])
    h = _length((re.search(r'\bheight="([^"]+)"', head) or [None, None])[1])
    vb = re.search(r'viewBox="([^"]+)"', head)
    vw, vh = (float(x) for x in vb.group(1).split()[2:4]) if vb else (w, h)
    sized = _text_sizes(s)
    sizes = [z for z, _ in sized]
    weight = Counter()
    for z, n in sized:
        weight[round(z, 1)] += n  # body text: the size most characters are set in
    common = weight.most_common(1)
    scale = lambda col: min(col, w or col) / (vw or w or col)  # noqa: E731  CSS px per user unit, shown in a column
    night = "prefers-color-scheme" in s or bool(re.search(r'<(rect|path)[^>]*(fill="#fff(fff)?"|fill: ?#ffffff)', s[:4000]))
    out = {"file": str(path), "width_px": round(w or 0), "aspect": round((vw / vh) if vh else 0, 2), "night_safe": night,
           "min_px_desktop": round(min(sizes) * scale(DESKTOP), 1) if sizes else None,
           "body_px_desktop": round(common[0][0] * scale(DESKTOP), 1) if common else None,
           "min_px_phone": round(min(sizes) * scale(PHONE), 1) if sizes else None,
           "body_px_phone": round(common[0][0] * scale(PHONE), 1) if common else None}
    out["fails"] = [k for k, bad in (
        ("text too small on a desktop", (out["min_px_desktop"] or 0) < BARS["desktop_min"]),
        ("body text too small on a phone", (out["body_px_phone"] or 0) < BARS["phone_body"]),
        ("too wide for its height", out["aspect"] > BARS["aspect"]),
        ("wider than the column", out["width_px"] > BARS["width"]),
        ("no background for a dark theme", not night)) if bad]
    return out


def page_figures(page: Path) -> list[Path]:
    text = page.read_text()
    out = []
    for a, b in _IMG.findall(text):
        ref = a or b
        if ref.startswith("http") or not ref.endswith(".svg"):
            continue
        p = (page.parent / ref).resolve()
        if p.exists() and p not in out:
            out.append(p)
    return out


def report(root: Path, pages: list[str]) -> str:
    md = ["| figure | width px | aspect | smallest text, desktop | body text, phone | fails |", "|---|---|---|---|---|---|"]
    for pg in pages:
        for f in page_figures(root / pg):
            m = measure(f)
            md.append(f"| {f.relative_to(root.resolve())} | {m['width_px']} | {m['aspect']} | {m['min_px_desktop']} px | "
                      f"{m['body_px_phone']} px | {'; '.join(m['fails']) or 'ok'} |")
    return "\n".join(md)
