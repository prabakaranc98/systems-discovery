"""The program-edit discovery loop (harness program-edit 0.2). One episode:

  1. select   a parent among accepted programs (best validation score with prob. `greedy`,
              else one of the top_k)
  2. propose  the LLM sees the task description, the parent, its search scores and recent attempts
              with their verdicts, and returns one edited program (never data, truth or held-out)
  3. verify   the evaluator runs it in the sandbox on the search systems (hard checks, AUROC)
  4. gate     if it beats its parent on search, the acceptance gate tests it on the validation
              systems (accept.py); only accepted programs can be parents or the best
  5. record   the program, its status and results join the archive, whatever the outcome

Stops after `episodes` or when the next call could exceed the budget. The best program is the
accepted one with the highest validation score. Held-out systems are scored once at the end.
"""
from __future__ import annotations

import json
import re
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from .accept import Gate, tree_stats
from .config import Experiment
from .evaluate import EvalResult, evaluate_code
from .llm import LLM
from .sandbox import ALLOWED_IMPORTS
from .tasks import make_tasks


@dataclass
class Entry:
    id: int
    parent: int | None
    code: str
    rationale: str
    result: EvalResult
    cost_usd: float = 0.0
    status: str = "seed"
    val: EvalResult | None = None
    details: dict | None = None

    @property
    def can_parent(self) -> bool:
        return self.status in ("seed", "accepted")


def _fmt(d: dict) -> str:
    return ", ".join(f"{k} {v:.2f}" for k, v in d.items()) or "n/a"


def family_text(exp: Experiment, n_tasks: int) -> str:
    """The task-family description shared by both harnesses (prompts/family.md)."""
    return (exp.loop.prompts / "family.md").read_text().rstrip("\n").format(
        n_tasks=n_tasks, n_observed=len(exp.motifs[0].observed), T=exp.data.T, max_lag=exp.data.max_lag,
        systems="\n".join(f"- {m.name}: {m.note}" for m in exp.motifs))


class Prompts:
    def __init__(self, exp: Experiment, n_tasks: int):
        self.exp, self.n_tasks = exp, n_tasks
        self.system = (exp.loop.prompts / "system.md").read_text().format(
            allowed_imports=", ".join(sorted(ALLOWED_IMPORTS - {"__future__", "typing"})))
        self.task = (exp.loop.prompts / "task.md").read_text()
        self.family = family_text(exp, n_tasks)

    def user(self, parent: Entry, archive: list[Entry]) -> str:
        r, ex = parent.result, self.exp
        history = []
        for e in archive[-ex.loop.history:]:
            score = f"search {e.result.score:.3f}, {e.status}" if e.result.valid else f"INVALID ({e.result.reason[:120]})"
            history.append(f"- #{e.id} from #{e.parent}: {score}. {e.rationale[:200]}")
        return self.task.format(
            family=self.family,
            score=r.score, per_motif=_fmt(r.per_motif), trap_rate=_fmt(r.trap_rate),
            code=parent.code.strip(), history="\n".join(history),
        )


def extract(text: str) -> tuple[str | None, str]:
    m = re.search(r"```python\s*\n(.*?)```", text, re.DOTALL)
    rationale = text[: m.start()] if m else text
    return (m.group(1) if m else None), " ".join(rationale.split())[:400]


def select_parent(archive: list[Entry], rng: np.random.Generator, greedy: float, top_k: int) -> Entry:
    ranked = sorted((e for e in archive if e.can_parent), key=lambda e: e.val.score, reverse=True)
    if rng.random() < greedy or len(ranked) == 1:
        return ranked[0]
    return ranked[int(rng.integers(0, min(top_k, len(ranked))))]


def improvement_path(trace: list[dict], max_steps: int = 5) -> list[int]:
    """Ids of the seed and every new best, thinned to at most max_steps. With a gate: accepted
    programs by validation score; without (older runs): valid programs by search score."""
    gated = any("status" in t for t in trace)
    path, best = [], -1.0
    for t in trace:
        ok = t.get("status") in ("seed", "accepted") if gated else t["valid"]
        score = t.get("val") if gated else t["score"]
        if ok and score is not None and score > best:
            path.append(t["id"])
            best = score
    if len(path) > max_steps:
        keep = np.linspace(0, len(path) - 1, max_steps).round().astype(int)
        path = [path[i] for i in sorted(set(keep))]
    return path


def snapshots(exp: Experiment, run_dir: Path, trace: list[dict]) -> list[dict]:
    """Held-out discovered graphs for each program on the improvement path (analysis only)."""
    heldout = make_tasks(exp, "heldout")
    search = {t["id"]: t["score"] for t in trace}
    out = []
    for pid in improvement_path(trace):
        r = evaluate_code((run_dir / "programs" / f"p{pid:03d}.py").read_text(), heldout, exp)
        out.append({"id": pid, "search": search[pid], "heldout": r.score, "graphs": r.graphs})
    return out


def run(exp: Experiment, llm: LLM, runs_dir: Path, episodes: int, budget_usd: float, seed: int = 0,
        experiment: str | None = None) -> dict:
    """Run the loop. Everything is saved under runs/<run_id>/:
    system_prompt.md, programs/pNNN.py, episodes/eNNN.json (prompt, reply, tokens, timings),
    archive.jsonl (one evaluated entry per line) and summary.json."""
    run_id = f"{time.strftime('%Y%m%d-%H%M%S')}-{exp.name}"
    run_dir = runs_dir / run_id
    (run_dir / "programs").mkdir(parents=True)
    (run_dir / "episodes").mkdir()
    rng = np.random.default_rng(seed)
    search = make_tasks(exp, "search")
    gate = Gate(exp, make_tasks(exp, "validation"))
    prompts = Prompts(exp, len(search))
    (run_dir / "system_prompt.md").write_text(prompts.system)

    seed_code = exp.loop.seed_program.read_text()
    archive = [Entry(0, None, seed_code, "seed", evaluate_code(seed_code, search, exp), val=gate.validate(seed_code))]
    spent, stop = 0.0, "episodes done"

    with (run_dir / "archive.jsonl").open("w") as log:
        def record(e: Entry) -> None:
            (run_dir / "programs" / f"p{e.id:03d}.py").write_text(e.code)
            log.write(json.dumps({"id": e.id, "parent": e.parent, "cost_usd": e.cost_usd, "spent_usd": spent,
                                  "rationale": e.rationale, "status": e.status, "gate": e.details or {},
                                  "val_score": e.val.score if e.val else None, **e.result.to_dict()}) + "\n")
            log.flush()
            score = f"{e.result.score:.3f}" if e.result.valid else f"invalid: {e.result.reason[:60]}"
            print(f"[{e.id:03d}] from #{e.parent}  search {score}  {e.status}  spent ${spent:.4f}", flush=True)

        record(archive[0])
        for ep in range(1, episodes + 1):
            parent = select_parent(archive, rng, exp.loop.greedy, exp.loop.top_k)
            user = prompts.user(parent, archive)
            if spent + llm.worst_case_cost(len(prompts.system) + len(user)) > budget_usd:
                stop = "budget"
                break
            t0 = time.perf_counter()
            try:
                reply = llm.complete(prompts.system, user)
            except Exception as exc:  # logged, not retried
                stop = f"api error: {type(exc).__name__}: {str(exc)[:200]}"
                break
            t1 = time.perf_counter()
            spent += reply.cost_usd
            code, rationale = extract(reply.text)
            result = evaluate_code(code, search, exp) if code else EvalResult(False, 0.0, "no python block in reply")
            (run_dir / "episodes" / f"e{ep:03d}.json").write_text(json.dumps({
                "id": ep, "parent": parent.id, "prompt": user, "reply": reply.text,
                "input_tokens": reply.input_tokens, "output_tokens": reply.output_tokens, "cost_usd": reply.cost_usd,
                "seconds_llm": round(t1 - t0, 2), "seconds_eval": round(time.perf_counter() - t1, 2)}, indent=1))
            status, val, details = gate.judge(code, result, parent.result, parent.val) if code else ("invalid", None, {})
            archive.append(Entry(ep, parent.id, code or "", rationale, result, reply.cost_usd, status, val, details))
            record(archive[-1])

    best = max((e for e in archive if e.can_parent), key=lambda e: e.val.score)
    heldout = make_tasks(exp, "heldout")
    rows = [json.loads(x) for x in (run_dir / "archive.jsonl").read_text().splitlines()]
    summary = {
        "run_id": run_id, "kind": "loop", "experiment": experiment, "config": exp.name, "model": llm.model,
        "selection": "validation", "tree": tree_stats(rows),
        "episodes": len(archive) - 1, "stop": stop, "spent_usd": round(spent, 5),
        "valid_share": round(float(np.mean([e.result.valid for e in archive[1:]])), 3) if len(archive) > 1 else None,
        "seed": {"search": archive[0].result.to_dict(), "heldout": evaluate_code(seed_code, heldout, exp).to_dict()},
        "best": {"id": best.id, "rationale": best.rationale, "search": best.result.to_dict(), "validation": best.val.score,
                 "heldout": evaluate_code(best.code, heldout, exp).to_dict()},
        "trace": [{"id": e.id, "parent": e.parent, "valid": e.result.valid, "score": e.result.score, "status": e.status,
                   "val": e.val.score if e.val else None} for e in archive],
    }
    summary["snapshots"] = snapshots(exp, run_dir, summary["trace"])
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    return summary
