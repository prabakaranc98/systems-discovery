"""Campaigns: many studies at once, without a person in the loop.

A campaign config lists systems x protocols x replicates. Each unit is one self-contained study (the same
work as `csd study`), so units run in parallel here, or anywhere the repository and data exist: `--dry-run`
prints one shell command per unit for any job runner (GNU parallel, Slurm, a cloud batch queue).

Budget is enforced before anything starts: the per-study caps must fit inside the campaign total, since
parallel studies cannot share a live meter. Every finished unit is reported, audited and indexed.

Playbooks: all units read the playbook as it stood when the campaign started and write their new version
to history only. Afterwards, per system, the version from the run with the best validation R^2 (truth-free,
the same rule as choosing a submission) becomes the playbook the next campaign starts from.
"""
from __future__ import annotations

import json
import os
import shutil
import time
import tomllib
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Campaign:
    name: str
    systems: list[str]
    protocols: list[str] = field(default_factory=lambda: ["structured"])
    replicates: int = 1
    episodes: int = 2
    submissions: int = 2
    budget_per_study: float = 0.30
    budget_total: float = 3.0
    workers: int = 5
    model: str | None = None
    experiment: str | None = None
    playbook: str = "strategy"  # none | strategy | full: what each run inherits (see study.inherit)
    prompt: str | None = None   # the agent's system prompt for this generation (meta-loop); default: the protocol's
    generation: int | None = None
    max_steps: int = 20
    refs: bool = False          # hand-written method cards in the workspace (D-017: off by default)

    def units(self) -> list[dict]:
        return [{"system": s, "protocol": p, "rep": r, "tag": f"{self.name}-r{r}"}
                for r in range(self.replicates) for s in self.systems for p in self.protocols]


def model_spent(root: Path, model: str) -> float:
    """Actual spend on a model so far, from every study record (campaigns and single studies)."""
    total = 0.0
    for f in (root / "runs").glob("*-study-*/summary.json"):
        s = json.loads(f.read_text())
        if s.get("model") == model:
            total += s.get("spent_usd") or 0.0
    for f in list((root / "results" / "generations").glob("*/analysis.json")) + list(
            (root / "results" / "metasearch").glob("*/gen-*/analysis.json")):  # meta-loop and meta-search analyst calls
        a = json.loads(f.read_text())
        if a.get("model") == model:
            total += a.get("spent_usd") or 0.0
    return total


def check_model_budget(root: Path, model: str | None, new_cap: float) -> str:
    """Refuse when spend so far plus the new cap would pass the model's total budget (configs/budgets.toml)."""
    f = root / "configs" / "budgets.toml"
    caps = tomllib.loads(f.read_text()).get("models", {}) if f.exists() else {}
    if not model or model not in caps:
        return ""
    spent = model_spent(root, model)
    if spent + new_cap > caps[model] + 1e-9:
        return (f"{model}: ${spent:.2f} spent so far + ${new_cap:.2f} cap = ${spent + new_cap:.2f}, "
                f"over the model's total budget of ${caps[model]:.2f} (configs/budgets.toml)")
    return ""


def load(path: Path) -> Campaign:
    c = Campaign(**tomllib.loads(path.read_text())["campaign"])
    need = len(c.units()) * c.budget_per_study
    if need > c.budget_total + 1e-9:
        raise ValueError(f"{len(c.units())} studies x ${c.budget_per_study:.2f} = ${need:.2f} exceeds budget_total ${c.budget_total:.2f}")
    return c


def command(c: Campaign, u: dict) -> str:
    return (f"uv run csd study --system {u['system']} --protocol {u['protocol']} --episodes {c.episodes} "
            f"--submissions {c.submissions} --budget {c.budget_per_study}"
            + (f" --model {c.model}" if c.model else "") + (f" --exp {c.experiment}" if c.experiment else "")
            + f" --tag {u['tag']} --no-playbook-update --playbook {c.playbook}")


def _unit(root: str, c: Campaign, u: dict) -> dict:
    """One study in a worker process: run, report, audit. Returns a row for the campaign table."""
    from dotenv import load_dotenv

    from .audit import write as audit_write
    from .config import load_prices
    from .llm import LLM
    from .study import report, run_study
    root_p = Path(root)
    load_dotenv(root_p / ".env")
    llm = LLM(load_prices(root_p / "configs" / "prices.toml"), c.model, 6000)
    t0 = time.perf_counter()
    try:
        s = run_study(u["system"], root_p, llm, root_p / "runs", c.episodes, c.submissions, c.budget_per_study,
                      experiment=c.experiment, protocol=u["protocol"], update_playbook=False, tag=u["tag"],
                      playbook_mode=c.playbook, max_steps=c.max_steps,
                      prompt_path=(root_p / c.prompt) if c.prompt else None, generation=c.generation, refs=c.refs)
    except Exception as exc:  # noqa: BLE001  a failed unit is a result, not a crash of the campaign
        return {**u, "error": f"{type(exc).__name__}: {str(exc)[:300]}", "seconds": round(time.perf_counter() - t0)}
    report(s, root_p, root_p / "results" / "studies")
    _, a = audit_write(root_p / "runs" / s["run_id"], root_p / "results" / "studies")
    ch = next((x for x in s["submissions"] if x["id"] == s["chosen"]), None)
    t = (ch or {}).get("truth") or {}
    rp, pc = a["reproducibility"], a["protocol_checks"]
    return {**u, "run_id": s["run_id"], "spent_usd": s["spent_usd"], "stop": s["stop"], "seconds": round(time.perf_counter() - t0),
            "n_submissions": len(s["submissions"]), "val_r2": (ch or {}).get("val_r2"), "heldout_r2": t.get("heldout_r2"),
            "graph_auroc": t.get("graph_auroc"), "term_precision": (t.get("terms") or {}).get("precision"),
            "term_recall": (t.get("terms") or {}).get("recall"), "nino34_lead6_corr": t.get("nino34_lead6_corr"),
            "failure_rate": a["execution"]["failure_rate"], "tests": rp.get("tests", 0), "reproduced": rp.get("reproduced", 0),
            "hypotheses": pc.get("hypotheses"), "cited_unsupported": len(pc.get("cited_but_not_supported", []) or []),
            "data_report_first": (pc.get("observations_before_first_hypothesis") or 0) >= 1 if pc.get("structured") else None}


def promote_playbooks(root: Path, rows: list[dict]) -> dict:
    """Per system, the playbook of the structured run with the best validation R^2 becomes the current one."""
    out = {}
    for system in sorted({r["system"] for r in rows}):
        cands = [r for r in rows if r["system"] == system and r.get("val_r2") is not None and r["protocol"] != "free"]
        if not cands:
            continue
        best = max(cands, key=lambda r: r["val_r2"])
        src = root / "results" / "playbooks" / "history" / f"{system}-{best['run_id']}.md"
        if src.exists():
            shutil.copyfile(src, root / "results" / "playbooks" / f"{system}.md")
            out[system] = best["run_id"]
    return out


def reasoning_summary(root: Path, rows: list[dict]) -> list[str]:
    """Per protocol, pooled over the campaign's runs: how the agent reasoned (from each run's audit)."""
    keys = ["hypotheses", "preregistered", "with_rival", "refined_after_failure", "tested_twice_or_more", "supported_tests",
            "supported_with_alternatives", "supported_claims", "supported_claims_correct", "refuted_claims", "refuted_claims_correct"]
    agg: dict[str, dict] = {}
    for r in rows:
        f = root / "results" / "studies" / f"{r.get('run_id')}.audit.json"
        if r.get("error") or not f.exists():
            continue
        a = json.loads(f.read_text())
        g = agg.setdefault(r["protocol"], {k: 0 for k in keys + ["runs", "rep_ok", "rep_n", "refused"]})
        rs, rp = a.get("reasoning") or {}, a.get("reproducibility") or {}
        g["runs"] += 1
        g["rep_ok"] += rp.get("reproduced", 0)
        g["rep_n"] += rp.get("tests", 0)
        g["refused"] += sum((rs.get("refusals") or {}).values())
        for k in keys:
            g[k] += rs.get(k) or 0
    if not agg:
        return []
    md = ["", "## How the agent reasoned (pooled audits)", "",
          "| protocol | runs | hypotheses | pre-registered | with a rival | refined after a failure | tested twice or more | "
          "supported tests with alternatives | supported edge claims true | refuted edge claims false | scripts reproduce | records refused |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for p, g in sorted(agg.items()):
        md.append(f"| {p} | {g['runs']} | {g['hypotheses']} | {g['preregistered']} | {g['with_rival']} | {g['refined_after_failure']} | "
                  f"{g['tested_twice_or_more']} | {g['supported_with_alternatives']} of {g['supported_tests']} | "
                  f"{g['supported_claims_correct']} of {g['supported_claims']} | {g['refuted_claims_correct']} of {g['refuted_claims']} | "
                  f"{g['rep_ok']} of {g['rep_n']} | {g['refused']} |")
    md.append("")
    md.append("Edge claims are scored only where a hypothesis lists the edges it asserts (0.3) and the truth labels the pair.")
    return md


def _f(v, nd=3):
    return "–" if v is None else (f"{v:.{nd}f}" if isinstance(v, float) else str(v))


def render(c: Campaign, rows: list[dict], promoted: dict, baselines: dict, seconds: float) -> str:
    spent = sum(r.get("spent_usd") or 0 for r in rows)
    md = [f"# Campaign {c.name}", "",
          f"{len(rows)} studies ({', '.join(c.systems)} x {', '.join(c.protocols)} x {c.replicates} replicate(s)), "
          f"{c.workers} in parallel, {c.episodes} episodes x {c.submissions} submissions each, model `{c.model or 'default'}`, "
          f"playbook inherited: `{c.playbook}`. "
          f"Spent ${spent:.3f} of ${c.budget_total:.2f}; wall time {'–' if seconds is None else f'{seconds / 60:.1f}'} min. "
          "Generated by `uv run csd campaign`.", "",
          "Selection is truth-free (best validation R²); the truth columns score the chosen submission afterwards. "
          "Audit columns are signals, not verdicts.", "",
          "| system | protocol | rep | val R² | held-out R² | VAR(1) held-out | graph AUROC | term precision / recall | "
          "tests reproduced | cites unsupported | cmd failure rate | $ | stop |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["system"], r["protocol"], r["rep"])):
        if r.get("error"):
            md.append(f"| {r['system']} | {r['protocol']} | {r['rep']} | error: {r['error'][:80]} |||||||||| ")
            continue
        b = baselines.get(r["system"], {})
        md.append(f"| {r['system']} | {r['protocol']} | {r['rep']} | {_f(r['val_r2'])} | {_f(r['heldout_r2'])} | {_f(b.get('var1_heldout_r2'))} | "
                  f"{_f(r['graph_auroc'])} | {_f(r['term_precision'], 2)} / {_f(r['term_recall'], 2)} | "
                  f"{r['reproduced']}/{r['tests']} | {r['cited_unsupported']} | {_f(r['failure_rate'], 2)} | {_f(r['spent_usd'], 3)} | {r['stop']} |")
    clim = [r for r in rows if r["system"] == "climate" and not r.get("error")]
    if clim:
        b = baselines.get("climate", {})
        md += ["", "Climate, Niño 3.4 six months ahead on 2016 onwards (correlation): "
               + ", ".join(f"{r['protocol']} r{r['rep']} {_f(r['nino34_lead6_corr'])}" for r in clim)
               + f"; persistence {_f(b.get('persistence_lead6_corr'))}, VAR(1) {_f(b.get('var1_lead6_corr'))}."]
    md += ["", "Playbooks promoted: " + (", ".join(f"{k} from `{v}`" for k, v in promoted.items()) or "none") + "."]
    md += reasoning_summary(Path(__file__).resolve().parents[2], rows)
    return "\n".join(md) + "\n"


def rerender(root: Path, c: Campaign) -> Path:
    """Rewrite the report of a finished campaign from its record, with the current audits."""
    rec = json.loads((root / "results" / "campaigns" / f"{c.name}.json").read_text())
    seconds = rec.get("seconds")
    path = root / "results" / "campaigns" / f"{c.name}.md"
    from .paths import scrub
    path.write_text(scrub(render(c, rec["rows"], rec["promoted"], rec["baselines"], seconds)))
    return path


def run(root: Path, c: Campaign, dry_run: bool = False) -> Path | None:
    units = c.units()
    if dry_run:
        print("\n".join(command(c, u) for u in units))
        return None
    out_dir = root / "results" / "campaigns"
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = out_dir / f"{c.name}.jsonl"
    print(f"campaign {c.name}: {len(units)} studies, {c.workers} workers, cap ${c.budget_total:.2f}")
    t0, rows = time.perf_counter(), []
    with ProcessPoolExecutor(max_workers=c.workers) as pool:
        futs = {pool.submit(_unit, str(root), c, u): u for u in units}
        for f in as_completed(futs):
            row = f.result()
            rows.append(row)
            with manifest.open("a") as fh:
                fh.write(json.dumps(row, default=float) + "\n")
            print(f"  done {row['system']}/{row['protocol']}/r{row['rep']}: "
                  + (row.get("error") or f"val {_f(row['val_r2'])} held-out {_f(row['heldout_r2'])} ${_f(row['spent_usd'], 3)}"))
    from .study import baselines, build
    base = {s: baselines(build(s, root)) for s in c.systems}
    promoted = promote_playbooks(root, rows)
    path = out_dir / f"{c.name}.md"
    seconds = time.perf_counter() - t0
    from .paths import scrub
    path.write_text(scrub(render(c, rows, promoted, base, seconds)))
    (out_dir / f"{c.name}.json").write_text(scrub(json.dumps({"campaign": c.__dict__, "rows": rows, "promoted": promoted, "seconds": seconds,
                                                        "baselines": base, "pid": os.getpid()}, indent=1, default=float)))
    return path
