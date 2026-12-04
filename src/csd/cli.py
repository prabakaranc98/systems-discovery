"""Command line: run from the project root.

  csd diagram   --config configs/tier0.toml           draw the systems and the loop to docs/figures/
  csd baselines --config configs/tier0.toml           score every program in programs/, no LLM
  csd tune      --config configs/tier0-hard.toml      grid-search the tuned Granger baseline (no LLM, no held-out)
  csd loop      --config configs/tier0-hard.toml      run the discovery loop (uses the API)
  csd data      --config configs/tier0.toml [--verify]  freeze task sets to data/synthetic/<config>/
  csd loop      --config ... --exp E002                tag a run with its experiment card
  csd agent     --config ... --exp E003 --episodes 3   the bash-tool agent harness (uses the API)
  csd trace     --run-id <id>                          write results/traces/<id>.md for a run
  csd assess    --run-id <id>                          evidence, evaluation, theory and verdict for a run
  csd snapshots --run-id <id>                          add discovered-graph snapshots to a past run
  csd compare                                         results/COMPARE.md: all assessed runs side by side
  csd report                                          rebuild results/RESULTS.md and figures
"""
from __future__ import annotations

import argparse
import json
import os
import time
from pathlib import Path

from dotenv import load_dotenv

from .config import load_experiment, load_prices
from .data import export, verify
from .evaluate import evaluate_code
from .figures import loop_svg, motifs_svg
from .llm import LLM
from .loop import run, snapshots
from .agent import run_agent
from .report import append_record, load_records, rebuild, write_compare
from .tasks import make_tasks
from .trace import write_trace
from .version import stamp
from .tune import tune
from .assess import write_assessment

ROOT = Path.cwd()
RESULTS, RUNS = ROOT / "results", ROOT / "runs"


def cmd_diagram(args) -> None:
    exp = load_experiment(args.config)
    out = Path(args.outdir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "motifs.svg").write_text(motifs_svg(exp.motifs))
    (out / "loop.svg").write_text(loop_svg(exp.loop.greedy, exp.loop.top_k))
    print(f"wrote {out / 'motifs.svg'} and {out / 'loop.svg'}")


def cmd_data(args) -> None:
    exp = load_experiment(args.config)
    if args.verify:
        changed = verify(exp, ROOT / "data")
        print("all tasks match the manifest" if not changed else f"{len(changed)} changed: {changed[:5]}")
    else:
        print(f"wrote {export(exp, ROOT / 'data').relative_to(ROOT)}")


def cmd_tune(args) -> None:
    exp = load_experiment(args.config)
    out, best = tune(exp, Path(args.programs), RESULTS)
    print(f"best: lags {best['lags']}, ridge {best['ridge']}, score {best['score']} → {best['fit']:.3f} on search + validation")
    print(f"wrote {out} and results/tuning-{exp.name}.md")


def cmd_baselines(args) -> None:
    exp = load_experiment(args.config)
    search, heldout = make_tasks(exp, "search"), make_tasks(exp, "heldout")
    programs = {}
    for path in sorted(Path(args.programs).glob("*.py")):
        code = path.read_text()
        programs[path.stem] = {"search": evaluate_code(code, search, exp).to_dict(),
                               "heldout": evaluate_code(code, heldout, exp).to_dict()}
        s, h = programs[path.stem]["search"], programs[path.stem]["heldout"]
        print(f"{path.stem:<18} search {s['score']:.3f}  held-out {h['score']:.3f}  control {s['control_auroc']:.2f}"
              + ("" if s["valid"] else f"  INVALID: {s['reason']}"))
    append_record(RESULTS, {"run_id": f"{time.strftime('%Y%m%d-%H%M%S')}-{exp.name}", "kind": "baselines",
                            "config": exp.name, "date": time.strftime("%Y-%m-%d %H:%M"),
                            "motifs": [m.name for m in exp.motifs], "programs": programs})
    rebuild(RESULTS)
    print("recorded in results/RESULTS.md")


def _finish(exp, summary: dict) -> None:
    record = {**summary, "date": time.strftime("%Y-%m-%d %H:%M"), "motifs": [m.name for m in exp.motifs],
              "version": stamp(exp, summary["harness"], summary["model"])}
    append_record(RESULTS, record)
    rebuild(RESULTS)
    print(f"trace: {write_trace(RUNS / record['run_id'], record, RESULTS / 'traces').relative_to(ROOT)}")
    print(f"assessment: {write_assessment(exp, record, RUNS / record['run_id'], RESULTS / 'assessments').relative_to(ROOT)}")
    print(f"compare: {write_compare(RESULTS).relative_to(ROOT)}")
    s, b = summary["seed"], summary["best"]
    print(f"\nstop: {summary['stop']} · spent ${summary['spent_usd']:.4f} · valid share {summary['valid_share']}")
    print(f"seed     search {s['search']['score']:.3f}  held-out {s['heldout']['score']:.3f}")
    print(f"best #{b['id']:<3} search {b['search']['score']:.3f}  held-out {b['heldout']['score']:.3f}")


def cmd_agent(args) -> None:
    load_dotenv(ROOT / ".env")
    exp = load_experiment(args.config)
    cap = float(os.environ.get("MAX_USD_PER_RUN", "5"))
    budget = min(args.budget, cap)
    llm = LLM(load_prices(ROOT / "configs" / "prices.toml"), args.model, exp.agent.max_output_tokens)
    print(f"{exp.name} agent: {args.episodes} episodes, budget ${budget:.2f} (cap ${cap:.2f}), model {llm.model}")
    _finish(exp, run_agent(exp, llm, RUNS, args.episodes, budget, args.exp))


def cmd_loop(args) -> None:
    load_dotenv(ROOT / ".env")
    exp = load_experiment(args.config)
    cap = float(os.environ.get("MAX_USD_PER_RUN", "5"))
    budget = min(args.budget if args.budget is not None else exp.loop.budget_usd, cap)
    episodes = args.episodes if args.episodes is not None else exp.loop.episodes
    llm = LLM(load_prices(ROOT / "configs" / "prices.toml"), args.model, exp.loop.max_output_tokens)
    print(f"{exp.name}: {episodes} episodes, budget ${budget:.2f} (cap ${cap:.2f}), model {llm.model}")
    summary = run(exp, llm, RUNS, episodes, budget, args.seed, args.exp)
    _finish(exp, {**summary, "harness": "program-edit"})


def cmd_trace(args) -> None:
    rec = next(r for r in load_records(RESULTS) if r.get("run_id") == args.run_id)
    print(f"wrote {write_trace(RUNS / args.run_id, rec, RESULTS / 'traces').relative_to(ROOT)}")


def cmd_assess(args) -> None:
    rec = next(r for r in load_records(RESULTS) if r.get("run_id") == args.run_id)
    exp = load_experiment(ROOT / "configs" / f"{rec['config']}.toml")
    print(f"wrote {write_assessment(exp, rec, RUNS / args.run_id, RESULTS / 'assessments').relative_to(ROOT)}")


def cmd_snapshots(args) -> None:
    records = load_records(RESULTS)
    rec = next(r for r in records if r.get("run_id") == args.run_id)
    exp = load_experiment(ROOT / "configs" / f"{rec['config']}.toml")
    rec["snapshots"] = snapshots(exp, RUNS / args.run_id, rec["trace"])
    (RESULTS / "runs.jsonl").write_text("".join(json.dumps(r) + "\n" for r in records))
    rebuild(RESULTS)
    print(f"added {len(rec['snapshots'])} snapshots to {args.run_id}")


def main() -> None:
    ap = argparse.ArgumentParser(prog="csd", description="Causal systems discovery")
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("diagram", help="draw the systems and the loop as SVG")
    d.add_argument("--config", required=True)
    d.add_argument("--outdir", default="docs/figures")
    b = sub.add_parser("baselines", help="score every program, no LLM")
    b.add_argument("--config", required=True)
    b.add_argument("--programs", default="programs")
    tu = sub.add_parser("tune", help="grid-search the tuned Granger baseline on search + validation")
    tu.add_argument("--config", required=True)
    tu.add_argument("--programs", default="programs")
    lp = sub.add_parser("loop", help="run the discovery loop")
    lp.add_argument("--config", required=True)
    lp.add_argument("--episodes", type=int)
    lp.add_argument("--budget", type=float, help="USD; capped by MAX_USD_PER_RUN")
    lp.add_argument("--model")
    lp.add_argument("--seed", type=int, default=0)
    lp.add_argument("--exp", help="experiment card id, e.g. E002")
    dd = sub.add_parser("data", help="freeze a config's task sets to data/synthetic/<config>/")
    dd.add_argument("--config", required=True)
    dd.add_argument("--verify", action="store_true", help="regenerate and compare with the manifest")
    ag = sub.add_parser("agent", help="run the bash-tool agent harness")
    ag.add_argument("--config", required=True)
    ag.add_argument("--episodes", type=int, default=3)
    ag.add_argument("--budget", type=float, default=0.25, help="USD; capped by MAX_USD_PER_RUN")
    ag.add_argument("--model")
    ag.add_argument("--exp", help="experiment card id, e.g. E003")
    tr = sub.add_parser("trace", help="write a readable trace of a loop run")
    tr.add_argument("--run-id", required=True)
    asx = sub.add_parser("assess", help="evidence, evaluation with intervals, theory and verdict for a loop run")
    asx.add_argument("--run-id", required=True)
    sn = sub.add_parser("snapshots", help="add discovered-graph snapshots to a past loop run")
    sn.add_argument("--run-id", required=True)
    sub.add_parser("compare", help="results/COMPARE.md: every assessed run side by side, by experiment")
    sub.add_parser("report", help="rebuild results/RESULTS.md and figures from results/runs.jsonl")
    args = ap.parse_args()
    {"diagram": cmd_diagram, "data": cmd_data, "baselines": cmd_baselines, "tune": cmd_tune, "snapshots": cmd_snapshots, "trace": cmd_trace, "assess": cmd_assess, "loop": cmd_loop, "agent": cmd_agent, "report": lambda a: rebuild(RESULTS), "compare": lambda a: print(write_compare(RESULTS))}[args.cmd](args)


if __name__ == "__main__":
    main()
