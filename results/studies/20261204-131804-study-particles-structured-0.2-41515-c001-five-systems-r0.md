# Study: particles · `20261204-131804-study-particles-structured-0.2-41515-c001-five-systems-r0`

Experiment E007 · harness agent-study 0.2 · model `gpt-6-luna` · 2 episodes · $0.0460 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 85% | 0.622 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.622 | 0.622 | 1.000 | 100% / 85% | Four particles form a nearest-neighbor chain of damped nonlinear oscillators. Position derivatives equal their velocities. Each velocity derivative is a shared intercept plus linear damping, onsite linear/cubic restoring |
| 2 | 2 | 0.622 | 0.622 | 1.000 | 100% / 85% | A shared damped cubic oscillator describes the system: ẋ_i=v_i; v̇_i=c0+γv_i+αx_i+βx_i^3+k∑_{j:|j−i|=1}(x_j−x_i). Use the half-acceleration one-step update. Recording-wise validation supports this compact model; attempt |

## Discovery trace (lab notebook)

4 observations, 5 hypotheses (2 open, 1 refuted, 2 inconclusive), 5 tests, 2 decisions; 196 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 4000-step recordings and validation 2 independent 4000-step recordings, sampled at 0.05 s, with four position and four velocity variables. Position/velocity scales are roughly 0.9; the supplied playbook reports a prior shared oscillator model with onsite cubic force and neare | inconclusive |
| H1 | 1 | hypothesis | The dominant deterministic dynamics are a coupled second-order oscillator: each particle's acceleration depends on its own velocity (damping), its own position and cubic position, and displacement from adjacent particles; no distant or cross-velocity terms are needed. Position follows velocity over  | inconclusive |
| T1 | 1 | test | tests H1 with `analyze.py`: Leave-one-recording-out acceleration R² for shared 5-term model (intercept, v_i, x_i, x_i^3, sum adjacent(x_j−x_i)): 0.2678, 0.2733, 0.2766. Coefficients consistent across folds: damping −0.550 to −0.573, linear onsite +3.84 to +3.96, cubic −3.87 to −3.95, neighbor coupli | supported |
| H2 | 1 | hypothesis | A shared physical parameterization with the identified acceleration law, plus kinematic position update using current velocity and half-step acceleration, generalizes as a one-step predictor across independent recordings; graph edges are own velocity to own position and acceleration, own position to | inconclusive |
| T2 | 1 | test | tests H2 with `score_train.py`: Three leave-one-recording-out folds, fitting physical coefficients on two recordings and predicting the held-out run. Mean one-step change R² across the 8 variables: 0.6286, 0.6319, 0.6327. Mean variable-wise scores pooled across folds: x1 0.9912, x2 0.9907, x3 0.9891 | supported |
| D1 | 1 | decision | Proceed with the compact pooled nearest-neighbor oscillator model. The physical acceleration terms and coefficient signs are stable under all three recording-level holdouts; broad terms do not improve held-out fit. Use all training recordings for final shared coefficients, retain only supported grap | inconclusive |
| O2 | 1 | observation | Submitted the pooled physical model based on H1/H2. The one-step validation score was 0.6224, exceeding the provided VAR(1) reference (0.5231) and matching the earlier playbook's reported result for this system. The submission implements the tested nearest-neighbor damped cubic oscillator and kinema | inconclusive |
| O3 | 2 | observation | Train has 3 independent recordings (4,000 samples each) and validation has 2 (4,000 each), sampled at dt=0.05 with x1..x4 and v1..v4. The existing workspace model uses shared nearest-neighbor cubic acceleration dynamics and the physical kinematic one-step update; inherited notes report validation ch | inconclusive |
| H3 | 2 | hypothesis | Velocity innovations contain a predictable temporal component beyond the current-state shared oscillator law, so adding lagged acceleration/innovation features may improve one-step velocity and overall change prediction. · predicts: On leave-one-recording-out training folds, a model augmenting the c | inconclusive |
| T3 | 2 | test | tests H1 with `test_models.py`: Across three leave-one-recording-out folds, the compact baseline scored mean one-step R² 0.6288, 0.6320, 0.6335. Adding other current positions/velocities and local x²/x·v terms yielded 0.6287, 0.6319, 0.6335; adding previous-own or previous-all-particle velocity incr | refuted |
| H4 | 2 | hypothesis | The local force law may contain additional smooth nonlinear terms (higher powers of displacement/velocity or nonlinear nearest-neighbor force) that the compact cubic-plus-linear-coupling model omits. · predicts: A restrained augmentation of the shared acceleration regression will improve average one | inconclusive |
| H5 | 2 | hypothesis | The damping force may include a weak nonlinear cubic-velocity component, which can explain a small but consistent residual reduction seen in the broad polynomial feature set. · predicts: Adding only v_i^3 to the shared acceleration law should have a stable coefficient sign and improve held-out accel | inconclusive |
| T4 | 2 | test | tests H3 with `v3_cv.py`: Base+v³ held-out one-step mean R² by fold was 0.62893, 0.63210, 0.63351 versus base 0.62891, 0.63213, 0.63348. Cubic-velocity coefficients varied (-0.0177, -0.0240, -0.0118), without consistent score improvement. x⁴ did not improve; x⁵ effects were mixed. | inconclusive |
| T5 | 2 | test | tests H2 with `rich_cv.py`: Adding own x²/x⁴/x⁵ and nonlinear coupling did not improve across folds. Expanded velocity polynomial features increased acceleration R² only by about 0.0005–0.0013 versus base, and included unstable/collinear coefficients; overall gains were very small and broad rich mod | inconclusive |
| D2 | 2 | decision | The recording-held-out experiments did not establish a reproducible improvement over the compact shared cubic-oscillator model: lagged innovations gave no gains, and richer nonlinear terms were tiny, inconsistent, or unstable. Retain the conservative nearest-neighbor damped-cubic law and kinematic h | inconclusive |
| O4 | 2 | observation | The retained compact physical model submitted as #2 achieved validation one-step change R² 0.6224, matching the prior score and exceeding the VAR(1) reference 0.5231. No richer candidate was submitted because recording-held-out improvements were not reliable. | inconclusive |

Sessions: [s01](20261204-131804-study-particles-structured-0.2-41515-c001-five-systems-r0/s01.md) · [s02](20261204-131804-study-particles-structured-0.2-41515-c001-five-systems-r0/s02.md)

## The agent's notes at the end

```
Episode 1 learned that this is a four-particle damped nonlinear oscillator chain. For each particle, dx_i/dt = v_i and the shared acceleration law is approximately

  dv_i/dt = -0.024 - 0.558 v_i + 3.910 x_i - 3.917 x_i^3 + 0.308 * sum_{j adjacent to i}(x_j - x_i).

The chain is x1—x2—x3—x4; endpoints have one neighbor, interior particles two. Training-only leave-one-recording-out fits gave stable coefficients (gamma -0.550 to -0.573, alpha 3.84 to 3.96, beta -3.87 to -3.95, coupling 0.304 to 0.314) and acceleration R² 0.268–0.277. Adding other positions/velocities, x_i^2 or x_i*v_i gave no held-out gain. Position transitions closely track midpoint velocity. The submitted expected one-step update was v_next=v+dt*a and x_next=x+dt*v+0.5*dt^2*a, dt=0.05.

Training leave-one-recording-out mean one-step change R² was 0.631. Validation was 0.6224, versus VAR(1) 0.5231. The saved graph/equations/model implement the shared physical form. Validation is already used; do not tune to it or spend another submission without a training-only improvement.

Next run: first reproduce the pooled physical fit and recording-level CV. If improving, inspect training residuals and test only a small number of principled alternatives (e.g. discrete-time/implicit damping or lagged residual structure) with whole-recording holdouts. Thermal acceleration variability limits velocity forecast accuracy (~0.25–0.29 R²), so avoid broad per-particle or high-order libraries. Preserve the simple model unless a replicated holdout gain appears.
```
