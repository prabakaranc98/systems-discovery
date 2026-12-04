# E002: Repeatability of the gated program-edit loop

**Status:** done · **Date:** 2026-12-04 · **Harness:** program-edit 0.2 (validation gate) · **Config:** `configs/tier0-hard.toml`
**Note:** hypothesis and prediction drafted by Claude and not rewritten by you before the run. Changed from the 2026-12-03 draft (never run): it now tests harness 0.2, which adds the validation gate.

## Question

With the validation gate, how much do results vary between identical runs, and does the gate stop the over-fitting seen in E001?

## Hypothesis (written before the run)

The gate stops selection from rewarding search-only gains, so the held-out change of the best program over the seed is never clearly negative. With 12 proposals and a strict gate, few programs will be accepted, so the gains will be small.

## Prediction

- Supports it if: in all 3 runs, best − seed on held-out ≥ −0.005, and the range across runs ≤ 0.02.
- Refutes it if: any run has best − seed < −0.01 (the gate let an over-fitted program through), or the range exceeds 0.04.

## Setup

- 3 runs: `uv run csd loop --config configs/tier0-hard.toml --exp E002 --episodes 12 --budget 0.25 --seed {1,2,3}`
- Comparison: E001 (harness 0.1, no gate) and the tuned baseline (held-out 0.849).

## Intermediate results (from the traces)

Runs: `20261204-110615-tier0-hard` (seed 1), `20261204-111128-tier0-hard` (seed 2), `20261204-111604-tier0-hard` (seed 3); traces and hypothesis trees in `results/traces/`.

- **Every run's first accepted program was the same idea:** subtract the reverse-direction Granger score ("directional contrast"). Run 1 accepted it as #1, run 2 as #2, run 3 as #2. Run 3 also accepted a log-variance version (#3), and a time-reversal antisymmetry on top of it (#12, its best).
- **The gate was active.** Acceptances were 2, 1 and 3 of 12. Validation rejected 1, 4 and 3 proposals that had gained on search: without the gate, as in E001, those could have been chosen.
- **Trees were shallow:** depth 2–3, with 2–3 parents used per run.

## Result

| run | accepted / proposed | held-out seed → best | best − seed [95%] | best − tuned (0.849) [95%] | gap closed |
|---|---|---|---|---|---|
| seed 1 | 2 / 12 | 0.839 → 0.848 | +0.009 [−0.022, +0.041] | −0.001: ties | −1% |
| seed 2 | 1 / 12 | 0.839 → 0.851 | +0.012 [−0.017, +0.041] | +0.002: ties | 6% |
| seed 3 | 3 / 12 | 0.839 → 0.865 | +0.026 [−0.009, +0.058] | +0.016: ties | 18% |
| **E002** | 6 / 36 | | **mean +0.016, range +0.009 … +0.026** | all tie | |

- **Against the prediction: supported.** Every run's gain was ≥ −0.005 (lowest +0.009), and the range was 0.017, within 0.02. No run fell below −0.01.
- **Per run, no gain is established.** Each interval includes 0; held-out has 48 systems.
- **Other dimensions, seed → best, the same in all three runs:** null intrusion 0.54 → 0.58–0.60 (worse), lag accuracy 0.93 → 0.91 (worse), stability 0.37 → 0.39–0.41 (better).
- **Cost:** $0.019–0.021 per run. Assessments: `results/assessments/2026120{4-110615,4-111128,4-111604}-tier0-hard.md`. Side by side: [COMPARE.md](../results/COMPARE.md).

## Interpretation

- **The gate does what it was built for.** Without it (E001) the held-out gain was +0.004 after the search score rose +0.033. With it, all three runs gained +0.009 to +0.026, and validation caught 8 search-only gains.
- **The search reliably finds one idea:** the reverse-direction penalty. It is a known technique (it resembles net or directional Granger causality, from memory), so this is recombination, not new method. It holds across runs, and in E003 run 2 it alone reached +0.028, SUPPORTED.
- **The idea has a consistent cost.** It makes direction errors rarer but lets unrelated series into the graph more often (null intrusion up in every run). Accuracy alone would have hidden that trade-off.
- **Nothing beats the tuned baseline.** The tuned Granger (lag 2) is as good as anything found. The bar for a real discovery on this tier is now clear.

## Next

- Pool the evidence across runs: the reverse-direction penalty alone, evaluated on more held-out systems, to see whether its gain over the seed and over the tuned baseline holds.
- Combine it with the tuned lag (2): does the penalty add anything over the tuned baseline?
- Add a null-intrusion guardrail to the gate (DESIGN §6), so accepted programs cannot trade robustness for accuracy unnoticed.
- Move to tier 1 (nonlinear), where linear Granger is no longer near the ceiling.
