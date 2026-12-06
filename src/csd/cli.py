"""Command line: run from the project root.

  csd diagram   --config configs/tier0.toml           draw the systems and the loop to docs/figures/
  csd baselines --config configs/tier0.toml           score every program in programs/, no LLM
  csd tune      --config configs/tier0-hard.toml      grid-search the tuned Granger baseline (no LLM, no held-out)
  csd loop      --config configs/tier0-hard.toml      run the discovery loop (uses the API)
  csd data      --config configs/tier0.toml [--verify]  freeze task sets to data/synthetic/<config>/
  csd loop      --config ... --exp E002                tag a run with its experiment card
  csd agent     --config ... --exp E003 --episodes 3   the bash-tool agent harness (uses the API)
  csd study     --system particles|grid|ev --exp E005  an agent studies one system: graph and dynamics
  csd audit     [--run-id <id>]                        process audit of studies: execution, reproducibility, hygiene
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
from .figures import motifs_svg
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
    from .diagrams import loop_svg, meta_svg
    (out / "loop.svg").write_text(loop_svg())
    (out / "meta_loop.svg").write_text(meta_svg())
    print(f"wrote {out / 'motifs.svg'}, {out / 'loop.svg'} and {out / 'meta_loop.svg'}")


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


def cmd_study(args) -> None:
    from .study import report, run_study
    load_dotenv(ROOT / ".env")
    cap = float(os.environ.get("MAX_USD_PER_RUN", "5"))
    llm = LLM(load_prices(ROOT / "configs" / "prices.toml"), args.model, 6000)
    from .cost import check as cost_check
    if why := cost_check(ROOT, llm.model, min(args.budget, cap)):
        raise SystemExit(why)
    print(f"study {args.system}: {args.episodes} episodes x {args.submissions} submissions, budget ${min(args.budget, cap):.2f}, model {llm.model}")
    summary = run_study(args.system, ROOT, llm, RUNS, args.episodes, args.submissions, min(args.budget, cap),
                        experiment=args.exp, protocol=args.protocol, update_playbook=not args.no_playbook_update, tag=args.tag,
                        playbook_mode=args.playbook, refs=args.refs,
                        prompt_path=(ROOT / args.prompt) if args.prompt else None)
    print(f"report: {report(summary, ROOT, RESULTS / 'studies').relative_to(ROOT)}")
    from .audit import write as audit_write
    print(f"audit: {audit_write(RUNS / summary['run_id'], RESULTS / 'studies')[0].relative_to(ROOT)}")


def cmd_implications(args) -> None:
    from .implications import score_run, write_report
    runs = [RUNS / args.run_id] if args.run_id else sorted(d for d in RUNS.glob("*-study-*") if (d / "summary.json").exists())
    rows = [r for d in runs if (r := score_run(d, ROOT))]
    (RESULTS / "studies" / "implications.json").write_text(json.dumps(rows, indent=1, default=float))
    write_report(rows, RESULTS / "studies" / "IMPLICATIONS.md")
    print(f"wrote results/studies/IMPLICATIONS.md ({len(rows)} runs)")


def cmd_hypotheses(args) -> None:
    from .hypqual import build as build_hq
    print(f"wrote {build_hq(ROOT).relative_to(ROOT)}")


def cmd_diagrams(args) -> None:
    from .diagrams import build as build_d
    for p in build_d(ROOT):
        print(f"wrote {p.relative_to(ROOT)}")


def cmd_figlint(args) -> None:
    from .figlint import report
    print(report(ROOT, args.pages or ["README.md"]))


def cmd_observe(args) -> None:
    from .observe import build as build_obs
    print(f"wrote {build_obs(ROOT).relative_to(ROOT)} and results/observability/")


def cmd_cost(args) -> None:
    from .cost import estimate, headroom, power, spent
    s = spent(ROOT)
    print(f"spent ${s['total']:.2f} of the ${s['cap_total']:.2f} project cap; left ${s['cap_total'] - s['total']:.2f}")
    for m, v in s["by_model"].items():
        cap = s["cap_models"].get(m)
        print(f"  {m}: ${v:.2f}" + (f" of ${cap:.2f}" if cap else "") + (f" · ${s['mean_per_study'][m]:.3f} per study" if m in s["mean_per_study"] else ""))
    print("by experiment:")
    for k, v in sorted(s["by_experiment"].items(), key=lambda kv: -kv[1]):
        print(f"  {k:14s} ${v:6.2f}  ({s['count'][k]} studies or calls)")
    if args.estimate:
        from .campaign import load
        c = load(ROOT / args.estimate)
        mean, worst = estimate(ROOT, len(c.units()), c.model, c.budget_per_study)
        print(f"{args.estimate}: {len(c.units())} studies, about ${mean:.2f}, worst case ${worst:.2f}")
    if args.headroom:
        for k, g, v, at in headroom(ROOT, args.headroom.split(",")):
            print(f"headroom {k}: Granger AUROC {g:.2f}, VAR(1) R² {v:.2f}" + ("  AT THE CEILING: selection cannot discriminate" if at else ""))
    print("power (graph AUROC, per-study SD 0.106): studies per arm to detect a difference of "
          + ", ".join(f"{d}: {power(d)}" for d in (0.05, 0.1, 0.15, 0.2)))


def cmd_task(args) -> None:
    from . import taskspec
    from .study import BUILTIN
    if args.action == "list":
        print("built-in:", ", ".join(BUILTIN))
        print("task files:", ", ".join(taskspec.all_ids(ROOT)) or "none")
    elif args.action == "lint":
        lines = taskspec.lint(args.id, ROOT)
        print("\n".join(lines))
        if any(x.startswith("FAIL") for x in lines):
            raise SystemExit(1)
    elif args.action == "new":
        print(f"wrote {taskspec.scaffold(Path(args.csv), args.id, ROOT).relative_to(ROOT)}: fill in the TODOs, then csd task lint {args.id}")


def cmd_metasearch(args) -> None:
    from .cost import check as cost_check, headroom
    from .metasearch import load_spec, run_search
    load_dotenv(ROOT / ".env")
    spec = load_spec(ROOT / args.config)
    llm = LLM(load_prices(ROOT / "configs" / "prices.toml"), spec.analyst, 24000)
    saturated = [k for k, g, _, at in headroom(ROOT, spec.selection) if at]
    if saturated and not args.force:
        raise SystemExit(f"selection systems at the ceiling (Granger AUROC >= 0.95): {', '.join(saturated)}. Selection cannot "
                         "discriminate there (M001). Choose harder ones, or pass --force.")
    from .cost import spent
    tr = spec.test_replicates or spec.replicates
    studies = ((len(spec.seeds) + 1) * len(spec.selection) * spec.replicates
               + (spec.generations - 1) * spec.children * (len(spec.training) + len(spec.selection)) * spec.replicates
               + spec.children * len(spec.selection) * spec.replicates
               + (1 + len(spec.seeds) + spec.children) * len(spec.test) * tr)
    mean = spent(ROOT)["mean_per_study"].get(spec.model or "gpt-6-luna", spec.budget_per_study)
    worst = studies * spec.budget_per_study + spec.generations * llm.worst_case_cost(300000)
    print(f"up to {studies} studies: about ${studies * mean:.2f}, worst case ${worst:.2f}")
    if args.estimate:  # prints and exits: it cannot launch anything (#18)
        return
    if why := cost_check(ROOT, None, worst) or cost_check(ROOT, llm.model, spec.generations * llm.worst_case_cost(300000)):
        raise SystemExit(why)
    print(f"wrote {run_search(ROOT, spec, llm).relative_to(ROOT)}")


def cmd_harness_audit(args) -> None:
    from .harness_audit import build as build_ha
    print(f"wrote {build_ha(ROOT).relative_to(ROOT)}")


def cmd_evaluate(args) -> None:
    from .evaluate_conditions import build as build_eval
    print(f"wrote {build_eval(ROOT).relative_to(ROOT)}")


def cmd_generations(args) -> None:
    from .generations import build as build_generations
    print(f"wrote {build_generations(ROOT).relative_to(ROOT)}")


def cmd_meta(args) -> None:
    from .meta import analyze
    load_dotenv(ROOT / ".env")
    llm = LLM(load_prices(ROOT / "configs" / "prices.toml"), args.model, 24000)
    from .cost import check as cost_check
    if why := cost_check(ROOT, llm.model, llm.worst_case_cost(200000)):  # project cap and the model's cap
        raise SystemExit(why)
    cands = None
    if args.archive:  # the analyst chooses its parent among all generations so far
        cands = {0: ROOT / "prompts" / "study_structured_0.4.md"}
        cands.update({int(d.name.split("-")[1]): d / "prompt.md" for d in (ROOT / "results" / "generations").glob("gen-[0-9]*")
                      if (d / "prompt.md").exists() and d.name.split("-")[1].isdigit() and int(d.name.split("-")[1]) < args.gen})
    out = analyze(ROOT, args.campaign, args.gen, llm, ROOT / args.parent_prompt, cands)
    print(f"wrote {out.relative_to(ROOT)}/feedback.md")


def cmd_traces(args) -> None:
    from .results_figures import episodes
    from .traces import write as write_traces
    camps = sorted(p.stem for p in (RESULTS / "campaigns").glob("*.json"))
    print(f"wrote {write_traces(ROOT, camps).relative_to(ROOT)} and {episodes(ROOT, camps).relative_to(ROOT)}")


def cmd_solutions(args) -> None:
    from .solutions import build as build_solutions
    print(f"wrote {build_solutions(ROOT, args.campaign).relative_to(ROOT)}")


def cmd_systems(args) -> None:
    from .systems_figures import build as build_systems
    print(f"wrote {build_systems(ROOT).relative_to(ROOT)}")


def cmd_dashboard(args) -> None:
    from .dashboard import build
    print(f"wrote {build(ROOT).relative_to(ROOT)}")


def cmd_campaign(args) -> None:
    from .campaign import load, run
    load_dotenv(ROOT / ".env")
    c = load(ROOT / args.config)
    cap = float(os.environ.get("MAX_USD_PER_CAMPAIGN", "10"))
    if not args.dry_run and c.budget_total > cap:
        raise SystemExit(f"budget_total ${c.budget_total:.2f} exceeds MAX_USD_PER_CAMPAIGN ${cap:.2f}")
    from .cost import check as cost_check, estimate
    if args.estimate or (not args.dry_run and not args.report_only):
        mean, worst = estimate(ROOT, len(c.units()), c.model, c.budget_per_study)
        print(f"estimated ${mean:.2f} (worst case ${worst:.2f}) for {len(c.units())} studies")
        if args.estimate:  # prints and exits: it cannot launch anything (#18)
            return
        if why := cost_check(ROOT, c.model, worst):
            raise SystemExit(why)
    if args.report_only:
        from .campaign import rerender
        print(f"report: {rerender(ROOT, c).relative_to(ROOT)}")
        return
    path = run(ROOT, c, dry_run=args.dry_run)
    if path:
        print(f"report: {path.relative_to(ROOT)}")


def cmd_audit(args) -> None:
    from .audit import write
    runs = [RUNS / args.run_id] if args.run_id else sorted(d for d in RUNS.glob("*-study-*") if (d / "summary.json").exists())
    rows = []
    for d in runs:
        path, a = write(d, RESULTS / "studies")
        ex, rp, pc = a["execution"], a["reproducibility"], a["protocol_checks"]
        rows.append(f"| {a['run_id']} | {a['system']} | {a['protocol']} | {ex['commands']} / {ex['failed']} / {ex['timed_out']} | {a['scripts']} | "
                    + (f"{rp.get('reproduced', 0)}/{rp.get('tests', 0)}" if pc.get("structured") else "–") + " | "
                    + (f"{pc['observations_before_first_hypothesis']}" if pc.get("structured") else "–") + " | "
                    + (", ".join(pc.get("cited_but_not_supported", [])) or "none" if pc.get("structured") else "–") + " | "
                    + f"{len(a['data_hygiene']['fits_on_validation_only'])} / {len(a['data_hygiene']['differences_without_recording'])} |")
        print(f"wrote {path.relative_to(ROOT)}")
    if not args.run_id:
        (RESULTS / "studies" / "AUDIT.md").write_text("\n".join([
            "# Process audits of all studies", "", "Generated by `uv run csd audit`. Signals, not verdicts: see each run's audit for detail.", "",
            "| run | system | protocol | commands / failed / timed out | scripts | tests reproduced | observations before first hypothesis | cites unsupported | flags: fit on validation / diff across recordings |",
            "|---|---|---|---|---|---|---|---|---|"] + rows) + "\n")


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
    sy = sub.add_parser("study", help="an agent studies one system: causal graph and dynamics")
    sy.add_argument("--system", required=True, help="a built-in system or a task file id (csd task list)")
    sy.add_argument("--episodes", type=int, default=3)
    sy.add_argument("--submissions", type=int, default=2)
    sy.add_argument("--budget", type=float, default=0.30)
    sy.add_argument("--model")
    sy.add_argument("--exp")
    sy.add_argument("--protocol", choices=["structured", "structured-0.5", "structured-0.4", "structured-0.2", "free"], default="structured",
                    help="structured = agent-study 0.3 (data report first, reproduce on record, cite supported only); "
                         "structured-0.4 = 0.3 plus self-reference (state brief and agenda from the record), a truth-free "
                         "check tool, existence tests with error control; "
                         "structured-0.2 = lab notebook without those checks; free = 0.1 (bash and submit only)")
    sy.add_argument("--tag", default="", help="suffix for the run id, e.g. a campaign name")
    sy.add_argument("--refs", action="store_true", help="put the hand-written method cards in the workspace (off by default, D-017)")
    sy.add_argument("--prompt", help="a prompt file to use instead of the protocol's (e.g. a variant under test); recorded in the summary")
    sy.add_argument("--no-playbook-update", action="store_true", help="write the run's playbook to history only")
    sy.add_argument("--playbook", choices=["none", "strategy", "full"], default="strategy",
                    help="what the run inherits: none (measures discovery), strategy (methods only), full (also findings)")
    sub.add_parser("hypotheses", help="results/HYPOTHESES.md: quality and direction of hypothesis testing; which truth-free signals track truth")
    sub.add_parser("observe", help="results/OBSERVABILITY.md and an event log of every level, kept in git (no cost)")
    sub.add_parser("diagrams", help="docs/figures/: the README diagrams (journey, loops, hypothesis checks), no cost")
    fl = sub.add_parser("figlint", help="readability of the figures a page links: text size on a phone and a desktop (no cost)")
    fl.add_argument("pages", nargs="*", help="markdown pages (default: README.md)")
    co = sub.add_parser("cost", help="spend by experiment and model, caps, estimates, headroom and power (no cost)")
    co.add_argument("--estimate", help="a campaign config to estimate")
    co.add_argument("--headroom", help="comma-separated systems: are their baselines at the ceiling?")
    tk = sub.add_parser("task", help="tasks as files: list, lint, or scaffold one from a CSV")
    tk.add_argument("action", choices=["list", "lint", "new"])
    tk.add_argument("id", nargs="?")
    tk.add_argument("--csv", help="for new: a CSV with columns recording, t, then the variables")
    ms = sub.add_parser("metasearch", help="meta-loop v2: archive, noise-aware Pareto selection, single-change children, test split")
    ms.add_argument("--config", required=True)
    ms.add_argument("--force", action="store_true", help="run even if a selection system is at the ceiling")
    ms.add_argument("--estimate", action="store_true", help="print the cost estimate and exit; launches nothing")
    sub.add_parser("harness-audit", help="results/HARNESS_AUDIT.md: tasks, tools, rules, prompts, runtime, evaluation, meta-loop")
    sub.add_parser("evaluate", help="results/EVALUATION.md: every fresh condition with 95% bootstrap intervals")
    sub.add_parser("generations", help="results/GENERATIONS.md: the meta-loop's generations, lineage and scores")
    me = sub.add_parser("meta", help="meta-loop: an analyst reads a generation's record and proposes the next setup")
    me.add_argument("--campaign", required=True, help="the generation's campaign")
    me.add_argument("--gen", type=int, required=True, help="the generation to create")
    me.add_argument("--parent-prompt", default="prompts/study_structured_0.4.md")
    me.add_argument("--model", default="gpt-6-luna", help="the analyst (D-018: Luna for now)")
    me.add_argument("--archive", action="store_true", help="show all generations; the analyst chooses which to build on")
    sub.add_parser("traces", help="results/studies/TRACES.md: how the loop behaves per campaign arm; episodes figure")
    so = sub.add_parser("solutions", help="results/solutions/<campaign>.md: final solutions and how they evolved")
    so.add_argument("--campaign", required=True)
    sub.add_parser("systems", help="results/SYSTEMS.md: the five systems, their graphs and a first look at the data")
    sub.add_parser("dashboard", help="results/DASHBOARD.md: outcomes, implications, reasoning and graph evolution as figures")
    im = sub.add_parser("implications", help="interventional checks of study models (particles, grid, biology knockouts)")
    im.add_argument("--run-id")
    cp = sub.add_parser("campaign", help="many studies in parallel from configs/campaigns/*.toml, each reported and audited")
    cp.add_argument("--config", required=True)
    cp.add_argument("--dry-run", action="store_true", help="print one shell command per study, for any job runner")
    cp.add_argument("--report-only", action="store_true", help="rewrite a finished campaign's report from its record")
    cp.add_argument("--estimate", action="store_true", help="print the cost estimate and exit; launches nothing")
    au = sub.add_parser("audit", help="process audit of study runs (all, or one)")
    au.add_argument("--run-id")
    tr = sub.add_parser("trace", help="write a readable trace of a loop run")
    tr.add_argument("--run-id", required=True)
    asx = sub.add_parser("assess", help="evidence, evaluation with intervals, theory and verdict for a loop run")
    asx.add_argument("--run-id", required=True)
    sn = sub.add_parser("snapshots", help="add discovered-graph snapshots to a past loop run")
    sn.add_argument("--run-id", required=True)
    sub.add_parser("compare", help="results/COMPARE.md: every assessed run side by side, by experiment")
    sub.add_parser("report", help="rebuild results/RESULTS.md and figures from results/runs.jsonl")
    args = ap.parse_args()
    {"diagram": cmd_diagram, "data": cmd_data, "baselines": cmd_baselines, "tune": cmd_tune, "snapshots": cmd_snapshots, "trace": cmd_trace, "audit": cmd_audit, "study": cmd_study, "campaign": cmd_campaign, "implications": cmd_implications, "dashboard": cmd_dashboard, "systems": cmd_systems, "solutions": cmd_solutions, "traces": cmd_traces, "meta": cmd_meta, "generations": cmd_generations, "evaluate": cmd_evaluate, "harness-audit": cmd_harness_audit, "metasearch": cmd_metasearch, "task": cmd_task, "cost": cmd_cost, "observe": cmd_observe, "hypotheses": cmd_hypotheses, "figlint": cmd_figlint, "diagrams": cmd_diagrams, "assess": cmd_assess, "loop": cmd_loop, "agent": cmd_agent, "report": lambda a: rebuild(RESULTS), "compare": lambda a: print(write_compare(RESULTS))}[args.cmd](args)


if __name__ == "__main__":
    main()
