# Experiments

One card per experiment. A card is the unit of work: one question, one change, one evaluation, one result.

## How to run one (lean loop)

1. **Before running:** copy [TEMPLATE.md](TEMPLATE.md) to `E00N-<slug>.md`. Write the question, the hypothesis and the prediction (what result would support it, what would refute it). Do not edit them afterwards; add a dated note instead.
2. **Run** with the card's id: `uv run csd loop --config configs/<config>.toml --exp E00N`. The run is recorded in `results/runs.jsonl` and its trace is written to `results/traces/<run_id>.md`.
3. **Read the trace** and copy 2–5 intermediate observations into the card: which edits helped, which hurt, where the discovered graph moved.
4. **Write the result in three layers**, from `results/assessments/<run_id>.md`: evidence (what the programs did), evaluation (held-out scores with intervals, paired against the baseline) and theory (what is achievable, and which gaps are finite-sample). Then the verdict, the **interpretation** (what changed in our understanding) and **next**.
5. **Add one line** to the index below. A decision that follows from it goes in [DECISIONS.md](../DECISIONS.md).

## Index

| Id | Question | Status | Result |
|---|---|---|---|
| [E001](E001-first-loop-tier0-hard.md) | Does the minimal loop improve on conditional Granger on `tier0-hard`? | done (exploratory) | Inconclusive: held-out +0.004 [−0.033, +0.040]; −4% of the closable gap closed |
| [E002](E002-repeatability.md) | Is the gated program-edit loop repeatable, and does the gate stop over-fitting? | done | Supported: all 3 runs gained (+0.009 … +0.026, mean +0.016); none beats the tuned baseline |
| [E003](E003-agent-tools.md) | Does an agent with tools (bash, notes, meter) beat the program editor? | done | Refuted (2 runs): lower acceptance (7% vs 17%), similar gain (+0.014 vs +0.016), 1.5× cost; one run SUPPORTED at +0.028 |
| [E004](E004-three-systems-baselines.md) | How well do standard methods recover graph and dynamics on particles, a grid, and real EV drives? | done (exploratory, no LLM) | Graphs easy on simulated systems (Granger 0.99–1.00); SINDy recalls 77–86% of terms at 43–53% precision; grid shows sin φ ≈ φ identifiability limit; EV physics recovers 61 Ah, 0.095 Ω |
| [E005](E005-agent-studies-three-systems.md) | Can an agent discover both graph and dynamics of the systems, with truth-free feedback? | done | Matched or beat the baselines on particles, grid, EV (graph 1.000 / 1.000 / 0.938 vs Granger 0.988 / 1.000 / 0.708); biology below Granger (0.466 vs 0.753). Predictive selection picked over-fitted equations |
| [E006](E006-structured-protocol.md) | Does a structured protocol beat free-form work? | done | Refuted: better graph on 1 of 4 systems, tied on 2, worse on 1. Fewer submissions (8 vs 21); particles term precision 69% vs 33%. The audit showed recording is not reasoning, which led to 0.3 |
| [E007](E007-reasoning-discipline.md) | Is the agent's self-verification accurate, and do reasoning checks (0.3) change it? | done | Supported: 93% of supported edge claims true (guessing: 29%), all scripts reproduce. But refutations are mostly wrong (28 of 34) and 0.3 recovers less: graph AUROC lower in 4 of 5 systems on fresh starts. Rigor up, reach down |
| [E008](E008-self-reference.md) | Does a self-referential harness (0.4) fix what the traces showed? | done | Refuted: episodes now build (refinements 0.2 → 1.5 per run), but refutations stay wrong (22%). The agent typed edge claims as "prediction" to avoid existence tests |
| [E009](E009-model-capacity.md) | Is the rigor–reach trade-off a limit of the model (gpt-6-sol against gpt-6-luna)? | done | Supported, narrowly: Sol under 0.3 keeps every supported claim true and recovers most reach (grid equations exact); refutations still 46% right. 16× the cost |
| [E010](E010-meta-loop.md) | Does a Sol analyst (meta-loop) improve a Luna discovery loop across generations, on held-out systems? | done | Partly: refutations 23% → 94% → 60% correct; held-out AUROC 0.73 → 0.89 → 0.76; supported claims 91% → 72% → 67% true. Without selection, gains are not kept. The 0.2 lab notebook (0.95) is still the bar |
| [E011](E011-meta-search-selection.md) | Does selection (single lineage, gated hill-climb, Pareto archive) matter in the meta-loop? | planned; needs tier 1b systems and your go | – |
| [E012](E012-meta-search-v2.md) | Once its gaps are fixed (archive, noise-aware Pareto selection, three-way split, single changes, guards), does the meta-loop behave as specified? | done | Yes on all 8 properties, but it could not improve: the selection systems sat at the ceiling (G15). One child beat its parent beyond noise; no gain on the test systems |
| [E013](E013-meta-search-headroom.md) | With selection systems that have headroom, does meta-search improve the setup? | done | Setups now differ (0.62–0.75), but no child dominates (one trade-off). **The agent supported a spurious edge through a hidden variable in 11 of 12 studies.** A Luna analyst: facts 16 of 16, $0.005. $1.53 |
| [E014](E014-protocol-05.md) | Does agent-study 0.5 (finish before branching, edge refutations need existence tests, choice by checks) do what it is for? | done | No. The new rules never fired (the agent follows rules it is told); graph AUROC on hidden tasks −0.15 (not established), fewer submissions. 0.5 stays optional. $0.59 |
| [E015](E015-claim-levels.md) | Does separating predictive from direct claims stop the hidden-variable trap? | done | Partly: graph AUROC +0.09 and supported claims true +0.11 (neither established), but 6 of 8 studies still support the spurious edge. The agent took up the vocabulary, not the problem. $0.63 |
