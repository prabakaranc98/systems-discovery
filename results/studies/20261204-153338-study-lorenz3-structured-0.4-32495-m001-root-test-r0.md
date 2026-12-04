# Study: lorenz3 · `20261204-153338-study-lorenz3-structured-0.4-32495-m001-root-test-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0465 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 100% | 0.996 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.487 |
| SINDy (equations, model) | – | 100% / 12% | 0.996 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.996 | 0.996 | 1.000 | 100% / 100% | The main system is well described by the classical Lorenz vector field at dt=0.02: z2→z1; z1,z3→z2; z1,z2→z3. Canonical Lorenz RK4 predicts training-record changes extremely well. A held-out polynomial screen found that  |

## Discovery trace (lab notebook)

1 observations, 3 hypotheses (3 supported), 3 tests, 2 decisions; 156 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 3 independent recordings × 2500 samples (t=0..49.98, dt=.02); validation has 2 × 2500. z1,z2,z3 are dimensionless, no missing values. State ranges are about z1 [-18,18], z2 [-24,24], z3 [6,45]. State lag-1 autocorrelations are .994,.989,.983; change lag-1 autocorrelations are about .967 | inconclusive |
| H1 | 1 | hypothesis | The cross-variable causal structure follows Lorenz-like interactions: z2 drives z1; z1 and z3 drive z2; and z1 and z2 jointly drive z3 (the latter two through products). · predicts: In a sparse quadratic derivative model, coefficients on z2→dz1, z1→dz2, z1*z3→dz2, z1*z2→dz3 are positive, positive, n | inconclusive |
| T1 | 1 | test | tests H1 with `h1_test.py`: Sign-oriented coefficients [z2→dz1, z1→dz2, −z1*z3→dz2, z1*z2→dz3] were [9.75796, 28.29089, 1.01496, 1.02048]. Block-bootstrap 95% intervals were [[9.68009,9.85063],[28.13665,28.44324],[1.01084,1.01912],[1.01020,1.03335]]. Minimum lower bound 1.0101987834099238. | supported |
| H2 | 1 | hypothesis | The dynamics are the classical Lorenz flow, approximately dz1/dt=10(z2-z1), dz2/dt=z1(28-z3)-z2, dz3/dt=z1*z2-(8/3)z3; integrating it with RK4 at dt=.02 predicts held-out one-step changes accurately. · predicts: Using fixed canonical parameters without fitting the held-out trajectory, the minimum pe | inconclusive |
| T2 | 1 | test | tests H2 with `compare_lorenz.py`: Per-recording per-variable change R² (z1,z2,z3) was: recording 0 [0.994199,0.996996,0.997851], recording 1 [0.994099,0.996888,0.997878], recording 2 [0.993890,0.996749,0.997788]. Minimum 0.99389. | supported |
| D1 | 1 | decision | The block-bootstrap quadratic regression and an independent fixed-parameter RK4 test both support a compact classical Lorenz model, so I will submit the canonical sparse equations rather than retain noisy extra polynomial terms. I did not validate the absence of z3→z1; the graph will include that pa | inconclusive |
| H3 | 2 | hypothesis | Adding z3-containing linear/quadratic terms to a smooth-derivative model for dz1 predicts a previously held-out training recording better than a model using only z1,z2 polynomial terms. · predicts: The expanded model's held-out mean squared derivative error is reduced by more than 2% relative to the | inconclusive |
| T3 | 2 | test | Nested polynomial prediction screen for z3 terms in dz1. | supported |
| D2 | 2 | decision | Retain the compact canonical Lorenz equations and RK4 predictor after the truth-free check found strong one- and ten-step training performance and reasonable pushed-state behavior. The new z3-containing polynomial screen improved held-out prediction for dz1, so raise z3→z1 from an almost-null score  | inconclusive |

Sessions: [s01](20261204-153338-study-lorenz3-structured-0.4-32495-m001-root-test-r0/s01.md) · [s02](20261204-153338-study-lorenz3-structured-0.4-32495-m001-root-test-r0/s02.md)

## The agent's notes at the end

```
Episode 1: data are clean, three training runs and two validation runs of 2500 samples each at dt=.02. State/change autocorrelations are high, so raw lag correlations alone are not causal evidence. 9-point cubic Savitzky-Golay smoothing plus derivatives, quadratic regression, and a moving-block bootstrap (100 sample blocks) gave stable nonzero coefficients for the main cross interactions. Fixed-parameter RK4 was a strong held-out one-step check (training per-variable change R2 minimum ~.9939). The compact canonical Lorenz equations are in equations.json and RK4 in model.py. `check` reported mean one-step change R2 .996; 10-step .999; pushed states move as far as 1.31 data ranges, a reminder that chaotic systems are sensitive. Graph keeps z3->z1 at low confidence because no valid absence/equivalence test established it. Submission was not completed in episode 1; do that first in episode 2, then inspect validation R2 only as permitted feedback. Try a block-bootstrap equivalence or held-out screening test for z3->z1 before deciding whether it should be omitted. Avoid allowing self-links in the graph format (check indicated six ordered pairs for three variables).

Episode 2 completion: retained the canonical Lorenz ODE/RK4 implementation and submitted it (submission #1; validation one-step change R² = 0.9963, above the VAR(1) reference 0.4849). Truth-free check: mean change R² 0.996 at one step and 0.999 at 10 steps; 3-SD pushes moved at most 1.31 data ranges in 10 steps. Screened the previously unaddressed z3→z1 pair with nested quadratic derivative models: z3-containing terms reduced held-out-recording MSE 7.26% (block bootstrap 95% interval 4.92–10.84%). This is predictive evidence only, potentially due to attractor geometry or model/derivative error, and does not establish a direct edge. The graph retains all six pairs; z3→z1 is low confidence (0.30), not omitted.
```
