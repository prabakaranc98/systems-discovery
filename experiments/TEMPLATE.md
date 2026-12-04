# E00N: <title>

**Status:** planned · **Date:** YYYY-MM-DD · **Runs:** – · **Config:** `configs/<config>.toml`

## Question

One sentence.

## Hypothesis (written before the run)

What you expect, and why.

## Prediction

- Supports the hypothesis if: …
- Refutes it if: …

## Setup

- Change from the previous experiment: …
- Command: `uv run csd loop --config configs/<config>.toml --exp E00N --episodes N --budget X`
- Budget: …

## Intermediate results (from the trace)

- …

## Result

From `results/assessments/<run_id>.md`, with run ids and links:
- **Evidence:** what the programs did (checks, control, edge errors, traps).
- **Evaluation:** held-out score with 95% interval; paired difference against the baseline.
- **Theory:** identifiable or not; finite-sample gap vs assumption gap; share of the closable gap closed.
- **Verdict:** supported / refuted / inconclusive, against the prediction above.

## Interpretation

What changed in our understanding. What is still unknown.

## Next

The next question this raises, and any decision it forces.
