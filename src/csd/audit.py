"""Process audit of a study: how well did the agent actually work? Deterministic, no LLM judge.

  execution      shell commands run, failed (non-zero exit) and timed out
  scripts        analysis scripts written in the workspace
  reproducible   each recorded test script, re-run in a copy of the final workspace: does its
                 output contain the numbers the lab notebook recorded?
  protocol       observed before hypothesizing; tests trace to scripts; submissions cite only
                 hypotheses that ended supported. Scripts are re-run from the snapshot taken when the
                 test was recorded (lab_programs/), since agents keep editing their scripts
  data hygiene   static scan of the scripts: fits in scripts that load only validation data (possible leakage),
                 differencing without respecting recording boundaries, missing-value handling
  initial look   observations before the first hypothesis; exploratory summaries in scripts
  reasoning      how the agent reasons, from the lab notebook: pre-registered criteria, rivals and refinements
                 (after a refutation or not), hypotheses tested more than once, alternatives named before
                 "supported", refusals by reason, and self-verification accuracy: where a hypothesis states the
                 edges it asserts, is its final verdict right about the true graph?
These are signals to read, not verdicts: a flagged script may be fine, and the report says which.
"""
from __future__ import annotations

import json
import re
import shutil
import tempfile
from pathlib import Path

from .sandbox import run_shell

NUM = re.compile(r"-?\d+\.\d+(?:e-?\d+)?|-?\d{2,}")


def _numbers(text: str) -> set[str]:
    """Numbers as written, rounded to 2 significant figures so formatting differences do not matter."""
    out = set()
    for m in NUM.findall(text or ""):
        try:
            v = float(m)
        except ValueError:
            continue
        if v != 0 and abs(v) < 1e12:
            out.add(f"{v:.2g}")
    return out


def _execution(run_dir: Path) -> dict:
    codes = []
    for sess in sorted((run_dir / "sessions").glob("s*.md")):
        codes += re.findall(r"^exit (\S+) · ([\d.]+) s", sess.read_text(), flags=re.M)
    failed = sum(1 for c, _ in codes if c not in ("0", "None"))
    timeouts = sum(1 for c, _ in codes if c == "None")
    return {"commands": len(codes), "failed": failed, "timed_out": timeouts,
            "failure_rate": round(failed / len(codes), 3) if codes else None}


def _scripts(ws: Path) -> list[Path]:
    return [p for p in ws.rglob("*.py") if ".sandbox" not in p.parts and p.name != "model.py"]


def _hygiene(scripts: list[Path], real_data: bool) -> dict:
    fit = re.compile(r"lstsq|polyfit|\.fit\(|solve\(|curve_fit|minimize\(|ridge|lasso", re.I)
    leak, boundary, missing = [], [], []
    for p in scripts:
        t = p.read_text(errors="replace")
        # flag only scripts that load validation data and never load training data, yet fit something
        if "validation.csv" in t and "train.csv" not in t and fit.search(t):
            leak.append(p.name)
        if re.search(r"np\.diff|\.diff\(|\[1:\]\s*-\s*\w+\[:-1\]", t) and "recording" not in t:
            boundary.append(p.name)
        if real_data and re.search(r"isnan|dropna|fillna|nan_to_num|isfinite|-99\.9|-999|na_values", t):
            missing.append(p.name)
    return {"fits_on_validation_only": leak, "differences_without_recording": boundary,
            "handles_missing_values": missing if real_data else None}


def _reproduce(run_dir: Path, lab: list[dict], limit: int = 12) -> dict:
    tests = [e for e in lab if e["kind"] in ("test", "observation") and e.get("program")][:limit]
    if not tests:
        return {"tests": 0}
    ok, rows = 0, []
    with tempfile.TemporaryDirectory(prefix="csd_audit_") as tmp:
        copy = Path(tmp) / "ws"
        shutil.copytree(run_dir / "workspace", copy, ignore=shutil.ignore_patterns(".sandbox"))
        for e in tests:
            recorded = _numbers(e.get("result") or e.get("text") or "")
            snap = run_dir / "lab_programs" / f"{e['id']}-{Path(e['program']).name}"
            if snap.exists():  # the script as it was when the test was recorded, not as later edited
                (copy / e["program"]).parent.mkdir(parents=True, exist_ok=True)
                (copy / e["program"]).write_text(snap.read_text())
            code, out, _ = run_shell(f"python {e['program']}", copy, timeout=120, max_chars=20000)
            got = _numbers(out)
            share = len(recorded & got) / len(recorded) if recorded else None
            match = code == 0 and share is not None and share >= 0.5
            ok += match
            rows.append({"test": e["id"], "program": e["program"], "exit": code, "recorded_numbers": len(recorded),
                         "reproduced_share": None if share is None else round(share, 2), "reproduced": match})
    return {"tests": len(tests), "reproduced": ok, "rate": round(ok / len(tests), 2), "detail": rows}


def _protocol(lab: list[dict], submissions: list[dict]) -> dict:
    if not lab:
        return {"structured": False}
    kinds = [e["kind"] for e in lab]
    first_h = kinds.index("hypothesis") if "hypothesis" in kinds else None
    status = {e["id"]: e.get("status") for e in lab if e["kind"] == "hypothesis"}
    bad_cites = sorted({c for s in submissions for c in s.get("supported_by", []) if status.get(c) != "supported"})
    return {"structured": True, "observations_before_first_hypothesis": kinds[:first_h].count("observation") if first_h is not None else kinds.count("observation"),
            "hypotheses": len(status), "tested": sum(1 for v in status.values() if v != "open"),
            "never_tested": sum(1 for v in status.values() if v == "open"),
            "cited_but_not_supported": bad_cites}


THREATS = re.compile(r"confound|common cause|autocorrel|trend|season|over-?fit|sample size|too (few|little)|collinear|"
                     r"nonstationar|non-stationar|indirect|mediat|noise|multiple (test|comparison)|leak|subsampl|aggregat", re.I)
REFUSAL = [("verdict contradicts its own criterion", "pre-registered criterion"), ("no alternatives before supported", "alternatives"),
           ("numbers did not reproduce", "did not reproduce"), ("no data report first", "data report"),
           ("criterion not pre-registered", "pre-register"), ("value missing", "give value"), ("cited unsupported", "only supported"),
           ("script missing or not in the workspace", "workspace script"), ("unknown hypothesis", "Unknown hypothesis"),
           ("test without result or verdict", "needs a result and a verdict"), ("existence test without error control", "error control"),
           ("test type missing", "give test_type")]


def _reasoning(lab: list[dict], refusals: list[dict], st) -> dict:
    hyps = [e for e in lab if e["kind"] == "hypothesis"]
    tests = [e for e in lab if e["kind"] == "test"]
    status = {h["id"]: h.get("status", "open") for h in hyps}
    sup = [t for t in tests if t.get("verdict") == "supported"]
    per_h = {h["id"]: [t for t in tests if t.get("hypothesis_id") == h["id"]] for h in hyps}
    reasons = {}
    for r in refusals:
        label = next((lab_ for lab_, key in REFUSAL if key in r["reason"]), "other")
        reasons[label] = reasons.get(label, 0) + 1
    out = {"hypotheses": len(hyps), "preregistered": sum("threshold" in h for h in hyps),
           "with_parent": sum(bool(h.get("parent")) for h in hyps),
           "refined_after_failure": sum(1 for h in hyps if h.get("parent") and status.get(h["parent"]) in ("refuted", "inconclusive")),
           "with_rival": sum(bool(h.get("rival")) for h in hyps),
           "tested_twice_or_more": sum(len(v) >= 2 for v in per_h.values()),
           "verdicts": {k: sum(1 for t in tests if t.get("verdict") == k) for k in ("supported", "refuted", "inconclusive")},
           "supported_with_alternatives": sum(len(str(t.get("alternatives") or "")) >= 20 for t in sup),
           "supported_naming_a_specific_threat": sum(bool(THREATS.search(str(t.get("alternatives") or ""))) for t in sup),
           "supported_tests": len(sup), "test_records_refused": sum(1 for r in refusals if r.get("kind") == "test"),
           "test_records_accepted": len(tests), "refusals": reasons}
    # self-verification against the truth: only pairs the truth labels
    claims, rows = [], []
    if st is not None:
        idx = {n: i for i, n in enumerate(st.names)}
        import numpy as np
        mask = st.labeled if st.labeled is not None else ~np.eye(len(st.names), dtype=bool)
        for h in hyps:
            ok = n = 0
            for e in h.get("about") or []:
                i, j = idx.get(e.get("source")), idx.get(e.get("target"))
                if i is None or j is None or not mask[i, j] or status[h["id"]] not in ("supported", "refuted"):
                    continue
                right = bool(e["present"]) == bool(st.truth[i, j])
                correct = right if status[h["id"]] == "supported" else not right
                claims.append({"hypothesis": h["id"], "verdict": status[h["id"]], "correct": correct})
                ok, n = ok + correct, n + 1
            rows.append({"id": h["id"], "parent": h.get("parent"), "rival": h.get("rival"), "claim": str(h.get("claim", ""))[:90],
                         "criterion": f"{h['statistic'][:40]} {h['op']} {h['threshold']}" if "threshold" in h else None,
                         "tests": [f"{t.get('value', '?')} → {t.get('verdict')}" for t in per_h[h["id"]]],
                         "alternatives": any(len(str(t.get("alternatives") or "")) >= 20 for t in per_h[h["id"]]),
                         "truth": f"{ok}/{n}" if n else None})
        base = float(st.truth[mask].mean()) if mask.any() else None
        for v in ("supported", "refuted"):
            c = [x["correct"] for x in claims if x["verdict"] == v]
            out[f"{v}_claims"] = len(c)
            out[f"{v}_claims_correct"] = sum(c)
        out["edge_base_rate"] = None if base is None else round(base, 3)
    out["hypothesis_rows"] = rows
    return out


def audit(run_dir: Path, summary: dict) -> dict:
    ws = run_dir / "workspace"
    scripts = _scripts(ws)
    eda = [p.name for p in scripts if re.search(r"describe\(|corrcoef|\.std\(|\.mean\(|percentile|histogram", p.read_text(errors="replace"))]
    lab = summary.get("lab") or []
    protocol = summary.get("protocol", "free")
    if protocol == "structured" and str(summary.get("harness_version", "")).startswith("0.2"):
        protocol = "structured-0.2"  # E006 ran 0.2 when it was still called "structured"
    return {"run_id": summary["run_id"], "system": summary["system"], "protocol": protocol,
            "execution": _execution(run_dir), "scripts": len(scripts), "exploratory_scripts": len(eda),
            "data_hygiene": _hygiene(scripts, real_data=summary["system"] in ("ev", "climate")),
            "protocol_checks": _protocol(lab, summary.get("submissions", [])),
            "reproducibility": _reproduce(run_dir, lab),
            "reasoning": _reasoning(lab, summary.get("refusals") or [], _study(run_dir, summary["system"])) if lab else None}


def _study(run_dir: Path, system: str):
    try:
        from .study import build
        return build(system, run_dir.parent.parent)
    except Exception:  # noqa: BLE001  the audit still runs without the truth
        return None


def render(a: dict) -> str:
    ex, hy, pc, rp = a["execution"], a["data_hygiene"], a["protocol_checks"], a["reproducibility"]
    md = [f"# Process audit: {a['run_id']}", "",
          f"System `{a['system']}`, protocol `{a['protocol']}`. Generated by `uv run csd audit`; signals to read, not verdicts.", "",
          "| check | result |", "|---|---|",
          f"| shell commands | {ex['commands']} run, {ex['failed']} failed, {ex['timed_out']} timed out (failure rate {ex['failure_rate']}) |",
          f"| analysis scripts | {a['scripts']} written, {a['exploratory_scripts']} with exploratory summaries |"]
    if pc.get("structured"):
        md += [f"| explored before hypothesizing | {pc['observations_before_first_hypothesis']} observations before the first hypothesis |",
               f"| hypotheses | {pc['hypotheses']} recorded, {pc['tested']} tested, {pc['never_tested']} never tested |",
               f"| submissions cite unsupported hypotheses | {', '.join(pc['cited_but_not_supported']) or 'none'} |",
               f"| tests reproduce when re-run | {rp.get('reproduced', 0)} of {rp.get('tests', 0)} ({rp.get('rate', '–')}) |"]
    else:
        md.append("| lab notebook | none (free protocol): reasoning is not traceable beyond the transcript |")
    md += [f"| scripts that fit while reading validation data only | {', '.join(hy['fits_on_validation_only']) or 'none'} |",
           f"| scripts that difference without mentioning recordings | {', '.join(hy['differences_without_recording']) or 'none'} |"]
    if hy["handles_missing_values"] is not None:
        md.append(f"| scripts that handle missing values (real data) | {', '.join(hy['handles_missing_values']) or 'none'} |")
    rs = a.get("reasoning")
    if rs:
        def frac(k, n):
            return f"{rs.get(k, 0)} of {rs.get(n, 0)}"
        md += ["", "## Reasoning", "", "| check | result |", "|---|---|",
               f"| criteria pre-registered | {frac('preregistered', 'hypotheses')} hypotheses |",
               f"| refinements (parent named) | {rs['with_parent']}, of which {rs['refined_after_failure']} after a refutation or an inconclusive test |",
               f"| rival hypotheses | {rs['with_rival']} |",
               f"| hypotheses tested twice or more | {rs['tested_twice_or_more']} |",
               f"| verdicts | {rs['verdicts']['supported']} supported, {rs['verdicts']['refuted']} refuted, {rs['verdicts']['inconclusive']} inconclusive |",
               f"| supported, with alternatives named | {frac('supported_with_alternatives', 'supported_tests')} (naming a specific threat: {rs['supported_naming_a_specific_threat']}) |",
               f"| test records refused | {rs['test_records_refused']} (accepted {rs['test_records_accepted']}) |",
               f"| refusals by reason | {', '.join(f'{k}: {v}' for k, v in rs['refusals'].items()) or 'none'} |"]
        if "supported_claims" in rs:
            md.append(f"| self-verification against the truth | supported edge claims correct: {rs['supported_claims_correct']} of "
                      f"{rs['supported_claims']}; refuted claims correct: {rs['refuted_claims_correct']} of {rs['refuted_claims']}; "
                      f"share of true edges among labeled pairs {rs['edge_base_rate']} |")
        if rs["hypothesis_rows"]:
            md += ["", "| hypothesis | refines / rivals | claim | criterion | tests (value → verdict) | alternatives | edge claims right |",
                   "|---|---|---|---|---|---|---|"]
            md += [f"| {r['id']} | {r['parent'] or ''}{' / ' + r['rival'] if r['rival'] else ''} | {r['claim']} | {r['criterion'] or '–'} | "
                   f"{'; '.join(r['tests']) or 'never tested'} | {'yes' if r['alternatives'] else '–'} | {r['truth'] or '–'} |"
                   for r in rs["hypothesis_rows"]]
    if rp.get("detail"):
        md += ["", "## Scripts re-run", "", "| entry | script | exit | recorded numbers | share reproduced |", "|---|---|---|---|---|"]
        md += [f"| {r['test']} | `{r['program']}` | {r['exit']} | {r['recorded_numbers']} | {r['reproduced_share']} |" for r in rp["detail"]]
    return "\n".join(md) + "\n"


def write(run_dir: Path, out_dir: Path) -> tuple[Path, dict]:
    summary = json.loads((run_dir / "summary.json").read_text())
    a = audit(run_dir, summary)
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{summary['run_id']}.audit.md"
    from .paths import scrub
    path.write_text(scrub(render(a)))
    (out_dir / f"{summary['run_id']}.audit.json").write_text(scrub(json.dumps(a, indent=1)))
    return path, a
