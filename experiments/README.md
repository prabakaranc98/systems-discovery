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
