"""Observability: every level of the system as one event log, kept in git, to study separately and beyond the meta-loop.

  results/observability/runs/<run_id>/   per study: trace.jsonl (every turn and call), summary.json (lab notebook,
                                         refusals, submissions, scores), progress.json. Copied from runs/ (not in git)
  results/observability/events.jsonl.gz  one typed event per line, all levels, with the ids that join them:
                                         search > node > campaign > study > episode > turn > call; plus lab entries,
                                         submissions, refusals, harness errors, analyst calls, selection decisions
  results/OBSERVABILITY.md               what is recorded, the event schema, counts, and example queries

Rebuilt from the records by `csd observe`; nothing is lost when runs/ is cleaned.
"""
from __future__ import annotations

import gzip
import json
import shutil
from collections import Counter
from pathlib import Path

from .paths import scrub


def _campaign_of(root: Path) -> dict[str, str]:
    out = {}
    for f in (root / "results" / "campaigns").glob("*.json"):
        for r in json.loads(f.read_text()).get("rows", []):
            if r.get("run_id"):
                out[r["run_id"]] = f.stem
    return out


def build(root: Path) -> Path:
    obs = root / "results" / "observability"
    (obs / "runs").mkdir(parents=True, exist_ok=True)
    camp = _campaign_of(root)
    events: list[dict] = []

    def ev(level: str, **kw):
        events.append({"level": level, **{k: v for k, v in kw.items() if v is not None}})

    for d in sorted((root / "runs").glob("*-study-*")):
        f = d / "summary.json"
        if not f.exists():
            continue
        s = json.loads(f.read_text())
        rid = s["run_id"]
        dest = obs / "runs" / rid
        dest.mkdir(exist_ok=True)
        for name in ("trace.jsonl", "summary.json", "progress.json"):
            if (d / name).exists():
                (dest / name).write_text(scrub((d / name).read_text()))
        ids = {"run_id": rid, "campaign": camp.get(rid), "experiment": s.get("experiment"), "system": s["system"],
               "protocol": s.get("protocol"), "harness_version": s.get("harness_version"), "model": s.get("model"),
               "generation": s.get("generation"), "prompt": s.get("prompt")}
        ev("study", **ids, spent_usd=s.get("spent_usd"), stop=s.get("stop"), episodes=s.get("episodes"),
           submissions=len(s.get("submissions", [])), chosen=s.get("chosen"), playbook_mode=s.get("playbook_mode"), refs=s.get("refs"))
        tr = d / "trace.jsonl"
        if tr.exists():
            for line in tr.read_text().splitlines():
                e = json.loads(line)
                if e["type"] == "step":
                    ev("turn", **ids, episode=e["episode"], step=e["step"], t=e["t"], tokens_in=e["tokens_in"],
                       tokens_out=e["tokens_out"], cost=e["cost"], spent=e["spent"], calls=e["calls"])
                else:
                    ev("call", **ids, episode=e["episode"], step=e["step"], tool=e["tool"], kind=e.get("kind"), ok=e["ok"],
                       summary=e.get("summary"))
        for e in s.get("lab", []):
            ev("lab", **ids, episode=e["episode"], entry=e["id"], kind=e["kind"], status=e.get("status"), verdict=e.get("verdict"),
               parent=e.get("parent"), test_type=e.get("test_type"), hypothesis_id=e.get("hypothesis_id"),
               claim=(e.get("claim") or e.get("text") or e.get("result") or "")[:300])
        for x in s.get("submissions", []):
            t = x.get("truth") or {}
            ev("submission", **ids, episode=x["episode"], submission=x["id"], val_r2=x.get("val_r2"), heldout_r2=t.get("heldout_r2"),
               graph_auroc=t.get("graph_auroc"), term_precision=(t.get("terms") or {}).get("precision"),
               term_recall=(t.get("terms") or {}).get("recall"), cites=x.get("supported_by"))
        for r in s.get("refusals") or []:
            ev("refusal", **ids, episode=r.get("episode"), kind=r.get("kind"), reason=r.get("reason"))
        for h in s.get("harness_errors") or []:
            ev("harness_error", **ids, episode=h.get("episode"), step=h.get("step"), tool=h.get("tool"), error=h.get("error"))
    for f in sorted((root / "results" / "campaigns").glob("*.json")):
        c = json.loads(f.read_text())
        ev("campaign", campaign=f.stem, experiment=c["campaign"].get("experiment"), model=c["campaign"].get("model"),
           generation=c["campaign"].get("generation"), studies=len(c.get("rows", [])), seconds=c.get("seconds"),
           spent_usd=sum(r.get("spent_usd") or 0 for r in c.get("rows", [])))
    for f in sorted((root / "results" / "generations").glob("*/analysis.json")) + sorted((root / "results" / "metasearch").glob("*/gen-*/analysis.json")):
        a = json.loads(f.read_text())
        changes = (a.get("proposal") or {}).get("changes") or a.get("children") or []
        ev("analyst", source=str(f.parent.relative_to(root)), model=a.get("model"), spent_usd=a.get("spent_usd"),
           tokens_in=a.get("tokens_in"), tokens_out=a.get("tokens_out"), parent=a.get("parent_generation", a.get("parent")),
           fact_check=a.get("fact_check"), changes=[{"kind": c.get("kind", "prompt"), "change": (c.get("change") or "")[:200],
                                                    "metric": c.get("metric"), "direction": c.get("direction")} for c in changes])
    for f in sorted((root / "results" / "metasearch").glob("*/archive.json")):
        for n in json.loads(f.read_text()):
            ev("search_node", search=f.parent.name, node=n["id"], parent=n.get("parent"), generation=n.get("generation"),
               change=n.get("change"), words=n.get("words"), prescription=n.get("prescription"), selection=n.get("selection"),
               training=n.get("training"), test=n.get("test"), prediction=n.get("prediction"), campaigns=n.get("campaigns"))
    with gzip.open(obs / "events.jsonl.gz", "wt") as fh:
        for e in events:
            fh.write(json.dumps(e, default=str) + "\n")
    counts = Counter(e["level"] for e in events)
    md = ["# Observability: everything recorded, at every level", "",
          "Generated by `uv run csd observe` from the run records. Kept in git, so the runtime can be studied without the "
          "raw `runs/` folder (workspaces and data, not in git).", "",
          "| level | events | what one event is | joins on |", "|---|---|---|---|"]
    what = {"search_node": ("one setup in a meta-search archive: its change, prompt size, scores, prediction outcome", "search, node, campaigns"),
            "analyst": ("one analyst call: model, cost, tokens, fact check, the changes it proposed", "source, parent"),
            "campaign": ("one campaign: studies, wall time, spend", "campaign"),
            "study": ("one agent study: system, protocol, model, generation, prompt, spend, stop reason", "run_id, campaign"),
            "submission": ("one submission: validation R² (seen), truth scores (unseen)", "run_id, episode"),
            "lab": ("one lab-notebook entry: observation, hypothesis (claim, parent, type, status), test (verdict), decision", "run_id, entry"),
            "refusal": ("one entry the protocol refused, with the reason", "run_id, episode"),
            "harness_error": ("one tool call that failed inside the harness", "run_id, step"),
            "turn": ("one model turn: tokens in and out, cost, elapsed time", "run_id, episode, step"),
            "call": ("one tool call: bash, record, check or submit; ok or refused; a summary", "run_id, episode, step")}
    for lvl in ("search_node", "analyst", "campaign", "study", "submission", "lab", "refusal", "harness_error", "turn", "call"):
        md.append(f"| {lvl} | {counts.get(lvl, 0)} | {what[lvl][0]} | {what[lvl][1]} |")
    md += ["", "Per-study raw records: `results/observability/runs/<run_id>/` (trace.jsonl, summary.json, progress.json). "
           "Turn-level traces exist from C004 onwards.", "", "## Example queries", "", "```python",
           "import pandas as pd",
           "ev = pd.read_json('results/observability/events.jsonl.gz', lines=True)",
           "turns = ev[ev.level == 'turn']                       # cost and tokens per turn, per study",
           "turns.groupby(['model', 'protocol']).cost.sum()",
           "calls = ev[ev.level == 'call']                       # where the turns go, and what is refused",
           "pd.crosstab(calls.tool, calls.ok)",
           "hyp = ev[(ev.level == 'lab') & (ev.kind == 'hypothesis')]   # how hypothesis trees grow, per study",
           "hyp.groupby('run_id').parent.apply(lambda p: p.notna().mean())",
           "nodes = ev[ev.level == 'search_node']                # the meta-search archive, every node and its scores",
           "```", ""]
    path = root / "results" / "OBSERVABILITY.md"
    path.write_text("\n".join(md))
    return path
