# Study: particles · `20261204-133417-study-particles-structured-5865-c003-five-systems-fresh-r1`

Experiment E007 · harness agent-study 0.3.2 · model `gpt-6-luna` · 2 episodes · $0.0534 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | 100% / 19% | 0.620 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.523 | 0.522 | 1.000 | 82% / 82% | The system is a noisy 1D chain of four coupled particles. Position dynamics are kinematic (dx_i/dt=v_i); velocity dynamics have local linear restoring forces, positive coupling to immediate-neighbor positions, and local  |
| 2 (chosen) | 2 | 0.621 | 0.620 | 1.000 | 100% / 19% | The positions follow the recorded velocities kinematically (dx_i/dt ≈ v_i). Accelerations have nonlinear but predominantly local dependence on each particle's own position, nearest-neighbor positions, and own velocity. T |

## Discovery trace (lab notebook)

2 observations, 5 hypotheses (4 supported, 1 refuted), 5 tests, 1 decisions; 175 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 3 independent recordings of 4000 samples each, dt=0.05 s. Eight state columns x1..x4,v1..v4; described as positions and velocities but units unspecified. No missing values. Position ranges about [-1.84,1.71], velocity ranges about [-3.08,3.44]. Position lag-1 autocorrelation ~0.9984-0.9 | inconclusive |
| H1 | 1 | hypothesis | Position changes are approximately dt times their recorded velocities: x_i(t+dt)-x_i(t) = 0.05 v_i(t) plus measurement/thermal noise. · predicts: Across held-out recordings, the fixed kinematic predictor will explain more than 40% of variance in position increments. | inconclusive |
| T1 | 1 | test | tests H1 with `test_kin.py`: heldout_increment_R2 0.9881986388811645 | supported |
| H2 | 1 | hypothesis | Neighboring particle positions exert restoring forces on each particle's velocity dynamics; in a linear chain the immediate-neighbor positions improve prediction of acceleration beyond the particle's own position and velocity. · predicts: Leave-one-recording-out estimates using all position/velocity | inconclusive |
| T2 | 1 | test | tests H2 with `test_force.py`: R2_full 0.06498590178290875 R2_own 0.06130922774810188 increment 0.0036766740348068705 | refuted |
| H3 | 1 | hypothesis | The linearized acceleration has positive immediate-neighbor position coefficients (consistent with attractive/restoring coupling), and these coefficients recur across independent recordings. · predicts: In independently pooled train and validation data, all six directed immediate-neighbor position c | inconclusive |
| T3 | 1 | test | tests H3 with `test_coeff.py`: train adjacent coefficients [0.368,0.3383,0.3383,0.3061,0.3247,0.3117]; validation [0.3327,0.3231,0.1755,0.1814,0.2914,0.2494]; minimum 0.17552764981450786 | supported |
| D1 | 1 | decision | The broad model with cross-particle predictors improves held-out acceleration R² by only 0.0037 and misses the pre-registered 0.005 bar. However, conditional neighbor-position coefficients are positive in both pooled train and independent validation fits. I will keep this weak-but-replicated chain s | inconclusive |
| O2 | 2 | observation | Episode 2 data report: train has 3 recordings x 4000 rows (12,000 total), dt=0.05 s, variables x1..x4 and v1..v4; positions/velocities units unspecified, no missing values. Per-recording ranges, lag-1 ACFs, and full current-to-next correlation matrices are printed by report.py. Position ACFs range a | inconclusive |
| H4 | 2 | hypothesis | Acceleration has a practically detectable nonlinear state dependence beyond an affine force model, especially nonlinear position terms. · predicts: A quadratic/cubic polynomial acceleration model will improve leave-one-recording-out pooled acceleration R2 by more than 0.002 over a full linear VAR-li | inconclusive |
| T4 | 2 | test | tests H4 with `test_nonlinear.py`: affine_r2 0.06498590178290875 nonlinear_r2 0.24369179049787548 gain 0.17870588871496673; selected alpha 100 in all outer folds | supported |
| H5 | 2 | hypothesis | Nonlinear acceleration prediction is largely local: each particle's acceleration depends on its own velocity and its own/immediate-neighbor positions, not distant particle states. · predicts: An output-specific cubic polynomial of x_i and neighboring positions plus v_i will achieve leave-one-recordi | inconclusive |
| T5 | 2 | test | tests H5 with `test_local_poly.py`: local_r2 0.26915467431069173 (alpha 10 all folds); global_r2 0.24369179049787582 (alpha 100 all folds); full_minus_local -0.025462883812815917 | supported |

Sessions: [s01](20261204-133417-study-particles-structured-5865-c003-five-systems-fresh-r1/s01.md) · [s02](20261204-133417-study-particles-structured-5865-c003-five-systems-fresh-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

- Data are long trajectories (3 train, 2 validation recordings; 4000 samples each, dt=0.05 s). No missing values; position ACF ~0.998 and velocity ACF ~0.97. Units not specified.
- Fixed kinematic predictor `dx=0.05*v` gave held-out position-increment R2 0.9882 (H1 supported).
- OLS finite-difference accelerations are dominated by noise, with low predictive R2. Adding all other particles' state to own-position/own-velocity gave only +0.00368 held-out acceleration R2 versus a preregistered +0.005 threshold (H2 refuted at that effect-size criterion).
- Nevertheless, all six immediate-neighbor position coefficients in acceleration regressions were positive in independently pooled train and validation data; the minimum was 0.1755 (H3 supported). Interpret structure cautiously due correlated positions and weak overall force predictability.
- Sparse local linear acceleration / kinematic model submission scored validation one-step change R2 0.5227, essentially equal to VAR(1) reference 0.5231. Validation feedback gives no graph correctness feedback. Model files hold the exact submitted equations.
- Next: preserve the interpretable kinematics and local linear force baseline; assess a carefully regularized/nonlinear force feature set only with recording-level CV and validation, and compare on velocity-change R2 rather than position-dominated aggregate. Consider removing acceleration intercepts or centering positions only if held-out benefit is shown. Do not infer absent cross-effects from small finite-difference acceleration R2 alone.
```
