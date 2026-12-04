"""The agent harness, inspired by FreeHand: give the model a shell, its own memory and a meter,
and decide little else. Two differences from FreeHand, both for discovery integrity:
the shell runs inside the sandbox, and the only way to be scored is `submit`, which goes to an
evaluator the agent can neither see nor change.

One episode: a fresh conversation (system prompt + episode brief). The agent calls `bash` and
`submit` until it has used its submissions, stops calling tools, or hits the step or budget limit.
The workspace persists across episodes: data, seed.py, submissions/, results.jsonl, notes.md.

Everything is saved under runs/<run_id>/: workspace/, programs/pNNN.py, archive.jsonl (one row per
submitted program, same format as the program-edit loop), sessions/sNN.md (readable transcripts).
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np

from .accept import Gate, tree_stats
from .config import Experiment
from .evaluate import EvalResult, evaluate_code
from .llm import LLM
from .loop import family_text, snapshots
from .sandbox import ALLOWED_IMPORTS, run_shell
from .tasks import make_tasks

TOOLS = [
    {"type": "function", "function": {
        "name": "bash", "description": "Run one bash command in the workspace.",
        "parameters": {"type": "object", "properties": {
            "command": {"type": "string"},
            "timeout": {"type": "integer", "description": "seconds, up to the limit in the system prompt"}},
            "required": ["command"]}}},
    {"type": "function", "function": {
        "name": "submit", "description": "Send a Python file from the workspace to the evaluator; returns its scores.",
        "parameters": {"type": "object", "properties": {
            "path": {"type": "string", "description": "file in the workspace, e.g. candidate.py"},
            "parent": {"type": "integer", "description": "id of the program this one builds on (0 = seed)"},
            "hypothesis": {"type": "string", "description": "what you changed and why it should work"},
            "improves": {"type": "array", "items": {"type": "string"}, "description": "system types you expect to improve"},
            "worsens": {"type": "array", "items": {"type": "string"}, "description": "system types you expect to get worse"}},
            "required": ["path", "parent", "hypothesis", "improves", "worsens"]}}},
]


def _fmt(d: dict) -> str:
    return ", ".join(f"{k} {v:.2f}" for k, v in d.items()) or "n/a"


def check_predictions(improves: list[str], worsens: list[str], child: EvalResult, parent: EvalResult,
                      motifs: list[str], tol: float = 0.005) -> list[dict]:
    """Each named system type is one claim; it came true if that type's search AUROC moved that way by > tol."""
    out = []
    for direction, names in (("improves", improves), ("worsens", worsens)):
        for m in names:
            if m in motifs and m in child.per_motif and m in parent.per_motif:
                d = child.per_motif[m] - parent.per_motif[m]
                out.append({"motif": m, "predicted": direction, "delta": round(d, 4),
                            "correct": bool(d > tol if direction == "improves" else d < -tol)})
    return out


class Agent:
    def __init__(self, exp: Experiment, llm: LLM, run_dir: Path, budget_usd: float, episodes: int):
        self.exp, self.llm, self.run_dir, self.budget, self.episodes = exp, llm, run_dir, budget_usd, episodes
        self.ws = run_dir / "workspace"
        for d in (self.ws / "data", self.ws / "submissions", run_dir / "programs", run_dir / "sessions"):
            d.mkdir(parents=True, exist_ok=True)
        self.search = make_tasks(exp, "search")
        self.motifs = [m.name for m in exp.motifs]
        rng = np.random.default_rng(0)
        for n, k in enumerate(rng.permutation(len(self.search))):  # shuffled order and columns: no hints from layout
            X = self.search[k].X
            np.save(self.ws / "data" / f"task_{n:02d}.npy", X[:, rng.permutation(X.shape[1])])
        (self.ws / "notes.md").write_text("# Notes\n")
        p = exp.loop.prompts
        self.system = (p / "agent_system.md").read_text().format(
            cmd_timeout_max=exp.agent.cmd_timeout_max, submissions=exp.agent.submissions,
            allowed_imports=", ".join(sorted(ALLOWED_IMPORTS - {"__future__", "typing"})))
        self.brief = (p / "agent_episode.md").read_text()
        self.family = family_text(exp, len(self.search))
        self.results: dict[int, EvalResult] = {}
        self.codes: dict[int, str] = {}
        self.gate = Gate(exp, make_tasks(exp, "validation"))
        self.val: dict[int, EvalResult] = {}      # validation results of the seed and accepted programs
        self.status: dict[int, str] = {}
        self.spent, self.tokens_in, self.tokens_out, self.start = 0.0, 0, 0, time.perf_counter()
        self.log = (run_dir / "archive.jsonl").open("w")
        self.cost_since_submit = 0.0
        self.stop = "episodes done"
        (run_dir / "system_prompt.md").write_text(self.system)

    # ------------------------------------------------------------------ records
    def _record(self, pid: int, parent: int | None, code: str, rationale: str, result: EvalResult, session: int,
                prediction: dict | None = None, check: list | None = None, status: str = "seed",
                val: EvalResult | None = None, gate: dict | None = None) -> None:
        self.results[pid], self.codes[pid], self.status[pid] = result, code, status
        if val is not None and status in ("seed", "accepted"):
            self.val[pid] = val
        (self.run_dir / "programs" / f"p{pid:03d}.py").write_text(code)
        (self.ws / "submissions" / f"p{pid:03d}.py").write_text(code)
        row = {"id": pid, "parent": parent, "cost_usd": round(self.cost_since_submit, 6), "spent_usd": round(self.spent, 6),
               "rationale": rationale, "session": session, "prediction": prediction or {}, "prediction_check": check or [],
               "status": status, "gate": gate or {}, "val_score": val.score if val else None, **result.to_dict()}
        self.log.write(json.dumps(row) + "\n")
        self.log.flush()
        with (self.ws / "results.jsonl").open("a") as f:
            f.write(json.dumps({"id": pid, "parent": parent, "valid": result.valid, "score": round(result.score, 4),
                                "reason": result.reason, "per_type": {k: round(v, 3) for k, v in result.per_motif.items()},
                                "trap_rate": {k: round(v, 3) for k, v in result.trap_rate.items()},
                                "status": status, "hypothesis": rationale}) + "\n")
        self.cost_since_submit = 0.0
        score = f"{result.score:.3f}" if result.valid else f"invalid: {result.reason[:60]}"
        print(f"  [{pid:03d}] from #{parent}  search {score}  {status}  spent ${self.spent:.4f}", flush=True)

    def _best(self) -> int:
        """The accepted program (or seed) with the highest validation score."""
        return max(self.val, key=lambda i: self.val[i].score)

    # ------------------------------------------------------------------ tools
    def _submit(self, args: dict, session: int) -> str:
        path = (self.ws / str(args.get("path", ""))).resolve()
        if not path.is_file() or self.ws.resolve() not in path.parents:
            return f"No such file in the workspace: {args.get('path')}"
        try:
            parent = int(args.get("parent", 0))
        except (TypeError, ValueError):
            parent = 0
        note = ""
        if parent not in self.val:  # only accepted programs can be parents
            note = f"(#{parent} is not an accepted program, so it was compared with the current best #{self._best()}.)"
            parent = self._best()
        code = path.read_text()
        result = evaluate_code(code, self.search, self.exp)
        pid = len(self.results)
        status, val, gate = self.gate.judge(code, result, self.results[parent], self.val[parent])
        improves, worsens = list(args.get("improves", [])), list(args.get("worsens", []))
        check = check_predictions(improves, worsens, result, self.results[parent], self.motifs) if result.valid else []
        self._record(pid, parent, code, str(args.get("hypothesis", ""))[:600], result, session,
                     {"improves": improves, "worsens": worsens}, check, status, val, gate)
        if not result.valid:
            return f"Program #{pid}: INVALID, scores 0. Reason: {result.reason} {note}"
        p = self.results[parent]
        verdict = {"accepted": f"ACCEPTED: on the validation systems it beats #{parent} by {gate.get('validation_gain', 0):+.3f} "
                               f"(lower bound {gate.get('lower_bound', 0):+.3f}). It can now be a parent.",
                   "rejected: screen": f"REJECTED at the screen: no gain over #{parent} on the search systems, so it was not validated.",
                   "rejected: validation": f"REJECTED on validation: gain over #{parent} {gate.get('validation_gain', 0):+.3f} is not "
                                           f"distinguishable from zero (lower bound {gate.get('lower_bound', 0):+.3f}).",
                   "invalid": f"INVALID on validation: {gate.get('reason', '')}"}.get(status, status)
        lines = [f"Program #{pid}: search AUROC {result.score:.3f} (parent #{parent}: {p.score:.3f}, {result.score - p.score:+.3f}). {note}",
                 f"AUROC by system type: {_fmt(result.per_motif)}", f"Trap rate by system type: {_fmt(result.trap_rate)}",
                 f"Gate: {verdict}"]
        if check:
            lines.append("Your predictions: " + "; ".join(f"{c['predicted']} {c['motif']} "
                                                          f"{'came true' if c['correct'] else 'did not'} ({c['delta']:+.3f})" for c in check))
        return "\n".join(lines)

    def _meter(self, step: int, subs: int, episode: int) -> str:
        return (f"\n[meter] episode {episode}/{self.episodes} · step {step}/{self.exp.agent.max_steps} · "
                f"submissions {subs}/{self.exp.agent.submissions} · tokens {self.tokens_in} in / {self.tokens_out} out · "
                f"spent ${self.spent:.4f} of ${self.budget:.2f} · {time.perf_counter() - self.start:.0f} s")

    # ------------------------------------------------------------------ episodes
    def episode(self, ep: int) -> bool:
        """Run one episode. Returns False if the run must stop (budget or API error)."""
        b = self._best()
        r = self.results[b]
        brief = self.brief.format(episode=ep, episodes=self.episodes, task_text=self.family, best_id=b, best_score=r.score,
                                  per_motif=_fmt(r.per_motif), trap_rate=_fmt(r.trap_rate))
        session = self.llm.session(self.system, TOOLS)
        transcript = [f"# Session {ep}", "", "## Brief", "", brief, ""]
        subs, ok, pending, sent_brief = 0, True, None, False
        for step in range(1, self.exp.agent.max_steps + 1):
            if self.spent + self.llm.worst_case_cost(session.chars) > self.budget:
                self.stop, ok = "budget", False
                break
            try:
                text, calls, cost, tin, tout = session.send(None if sent_brief else brief, pending)
                sent_brief, pending = True, None
            except Exception as exc:  # logged, not retried
                self.stop, ok = f"api error: {type(exc).__name__}: {str(exc)[:200]}", False
                break
            self.spent += cost
            self.cost_since_submit += cost
            self.tokens_in += tin
            self.tokens_out += tout
            transcript += [f"## Step {step}", ""] + ([text, ""] if text else [])
            if not calls:
                transcript.append("_(no tool call: episode ends)_")
                break
            pending = []
            for c in calls:
                try:
                    args = json.loads(c["arguments"] or "{}")
                except json.JSONDecodeError:
                    args = {}
                if c["name"] == "bash":
                    timeout = min(max(int(args.get("timeout", 30) or 30), 1), self.exp.agent.cmd_timeout_max)
                    code, out, secs = run_shell(str(args.get("command", "")), self.ws, timeout, self.exp.agent.output_chars)
                    result = f"exit {code} · {secs:.1f} s\n{out}"
                    transcript += ["```bash", str(args.get("command", "")), "```", "```", result.strip()[:3000], "```", ""]
                elif c["name"] == "submit":
                    if subs >= self.exp.agent.submissions:
                        result = "No submissions left in this episode."
                    else:
                        subs += 1
                        result = self._submit(args, ep)
                    transcript += [f"**submit** `{args.get('path')}` (parent #{args.get('parent')}): {args.get('hypothesis', '')}",
                                   f"Predicted: improves {args.get('improves')}, worsens {args.get('worsens')}", "", "```", result, "```", ""]
                else:
                    result = f"Unknown tool: {c['name']}"
                pending.append((c["id"], result + self._meter(step, subs, ep)))
            if subs >= self.exp.agent.submissions:
                break
        if ok:  # reflection: the agent's notes are its only memory across episodes
            reflect = ("The episode is ending. Update notes.md with what you learned: which hypotheses held or failed, "
                       "and why, and what to try next. Notes are all you keep for the next episode.")
            transcript += ["## Reflection", "", reflect, ""]
            for _ in range(3):
                if self.spent + self.llm.worst_case_cost(session.chars) > self.budget:
                    break
                try:
                    text, calls, cost, tin, tout = session.send(reflect if reflect else None, pending)
                except Exception:
                    break
                reflect, pending = None, []
                self.spent += cost
                self.tokens_in += tin
                self.tokens_out += tout
                if text:
                    transcript += [text, ""]
                bash = [c for c in calls if c["name"] == "bash"]
                for c in calls:
                    if c["name"] == "bash":
                        args = json.loads(c["arguments"] or "{}")
                        code, out, secs = run_shell(str(args.get("command", "")), self.ws, 30, self.exp.agent.output_chars)
                        transcript += ["```bash", str(args.get("command", "")), "```"]
                        pending.append((c["id"], f"exit {code}\n{out}"))
                    else:
                        pending.append((c["id"], "Only bash is available while reflecting."))
                if not bash:
                    break
        notes = (self.ws / "notes.md").read_text()
        transcript += ["## notes.md at the end of the session", "", "```", notes[-3000:], "```"]
        (self.run_dir / "sessions" / f"s{ep:02d}.md").write_text("\n".join(transcript) + "\n")
        print(f"session {ep}: {step} steps, {subs} submissions, spent ${self.spent:.4f}", flush=True)
        return ok


def run_agent(exp: Experiment, llm: LLM, runs_dir: Path, episodes: int, budget_usd: float, experiment: str | None = None) -> dict:
    run_id = f"{time.strftime('%Y%m%d-%H%M%S')}-{exp.name}-agent"
    run_dir = runs_dir / run_id
    agent = Agent(exp, llm, run_dir, budget_usd, episodes)
    seed_code = exp.loop.seed_program.read_text()
    (agent.ws / "seed.py").write_text(seed_code)
    agent._record(0, None, seed_code, "seed", evaluate_code(seed_code, agent.search, exp), 0, val=agent.gate.validate(seed_code))
    ran = 0
    for ep in range(1, episodes + 1):
        ran = ep
        if not agent.episode(ep):
            break
    agent.log.close()
    best = agent._best()
    heldout = make_tasks(exp, "heldout")
    rows = [json.loads(x) for x in (run_dir / "archive.jsonl").read_text().splitlines()]
    summary = {
        "run_id": run_id, "kind": "loop", "harness": "agent-bash", "experiment": experiment, "config": exp.name,
        "selection": "validation", "tree": tree_stats(rows),
        "model": llm.model, "episodes": ran, "stop": agent.stop, "spent_usd": round(agent.spent, 5),
        "valid_share": round(float(np.mean([r["valid"] for r in rows[1:]])), 3) if len(rows) > 1 else None,
        "tokens": {"in": agent.tokens_in, "out": agent.tokens_out},
        "seed": {"search": agent.results[0].to_dict(), "heldout": evaluate_code(seed_code, heldout, exp).to_dict()},
        "best": {"id": best, "rationale": rows[best]["rationale"], "search": agent.results[best].to_dict(),
                 "validation": agent.val[best].score, "heldout": evaluate_code(agent.codes[best], heldout, exp).to_dict()},
        "trace": [{"id": r["id"], "parent": r["parent"], "valid": r["valid"], "score": r["score"], "status": r["status"],
                   "val": r["val_score"]} for r in rows],
    }
    summary["snapshots"] = snapshots(exp, run_dir, summary["trace"])
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    return summary
