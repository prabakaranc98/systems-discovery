# Study: particles · `20261204-151318-study-particles-structured-0.4-42398-m001-minimal-sel-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0440 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1992750, Requested 16263. Please try again in 271ms. Visit

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.602 | 73% / 80% | 0.619 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.619 | 0.618 | 0.602 | 73% / 80% | Particles follow kinematic position updates and predominantly individual nonlinear damped oscillations: xdot_i=v_i, while vdot_i is well predicted by a cubic self-restoring force plus linear damping. Cross-particle posit |
| 2 (chosen) | 2 | 0.620 | 0.619 | 0.602 | 73% / 80% | Each particle behaves predominantly as an independent damped cubic self-oscillator: xdot_i=v_i and vdot_i=c0_i+c1_i*x_i+c3_i*x_i^3+c4_i*v_i. Grouped recording tests support predictable self-restoring/damped dynamics and  |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (2 supported, 4 refuted), 6 tests, 2 decisions; 155 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings × 4000 samples; validation 2 × 4000; dt=0.05 s. All eight state columns complete. Units are positions x1..x4 and velocities v1..v4. Train ranges: positions roughly [-1.84,1.71], velocities [-3.08,3.44]; validation ranges similar. Position lag-1 autocorrelation ~0.9 | inconclusive |
| H1 | 1 | hypothesis | Acceleration of the four particles contains a shared direct dependence on other particles' positions, beyond own position and velocity. · predicts: A pooled acceleration model with pairwise relative-position sine terms will reduce leave-one-recording-out acceleration prediction error by at least 5%  | inconclusive |
| T1 | 1 | test | tests H1 with `test_H1.py`: baseline_mse=16.11934273416885; relative_sine_mse=16.077620359709172; fractional_reduction=0.0025883421643016742 | refuted |
| H2 | 1 | hypothesis | Other particles' positions linearly affect each particle's acceleration, consistent with coupled spring-like forces. · predicts: Adding the other three positions to each acceleration equation will reduce leave-one-recording-out MSE by more than 5% compared with own position and velocity alone. | inconclusive |
| T2 | 1 | test | tests H2 with `test_H2.py`: baseline_mse=16.11934273416885; all_positions_mse=16.049182506391915; fractional_reduction=0.0043525489180284375 | refuted |
| H3 | 1 | hypothesis | Each particle's acceleration is predictably controlled by its own position and velocity (a self-restoring, damped oscillator component). · predicts: A grouped leave-one-recording-out model using each particle's own position and velocity will reduce acceleration MSE by over 5% relative to predicting  | inconclusive |
| T3 | 1 | test | tests H3 with `test_H3.py`: mean_predictor_mse=17.172127461333414; self_linear_mse=16.11934273416885; fractional_reduction=0.06130776338197622 | supported |
| H4 | 1 | hypothesis | The self-restoring force is detectably nonlinear and benefits from a cubic position term in addition to linear self-position and damping. · predicts: Adding x_i^3 to each self-linear acceleration model will reduce leave-one-recording-out MSE by at least 1%. · refines H3 | inconclusive |
| T4 | 1 | test | tests H4 with `test_H4.py`: linear_mse=16.11934273416885; cubic_mse=12.596703699012847; fractional_reduction=0.21853490512915993 | supported |
| H5 | 1 | hypothesis | Cross-particle position interactions improve acceleration prediction beyond a nonlinear self-force model. · predicts: Adding linear and cubic relative-position terms for other particles reduces grouped held-out acceleration MSE by more than 1% relative to own x, x^3 and v. · refines H4 | inconclusive |
| T5 | 2 | test | The cross-position expansion reduces pooled held-out acceleration SSE by about 0.72%, below the registered 1% prediction threshold; no evidence of practically useful out-of-recording gain from these additive cross-position polynomial features. | refuted |
| H6 | 2 | hypothesis | RK4 integration using coefficients refit on the other two recordings reduces grouped leave-one-recording-out one-step transition SSE relative to Euler. · predicts: Pooled fractional SSE reduction exceeds 0.001. · refines H4 | inconclusive |
| T6 | 2 | test | RK4 gives a tiny pooled held-out transition SSE reduction (0.028%), below the pre-registered 0.1% threshold; negligible relative to the transition error. | refuted |
| D1 | 2 | decision | H5's screened additive cross-position polynomial expansion and the RK4 upgrade both failed their pre-registered practical-prediction thresholds. I will keep the compact self-cubic oscillator equations, revise only the numerical integrator to substepped RK4 to improve stability without materially cha | inconclusive |
| D2 | 2 | decision | Submitted the compact cubic self-oscillator model with substepped RK4 after check showed stable short-horizon rollouts (1-step mean variable R² 0.638, 10-step 0.844) and substantially reduced push excursions (3-SD largest move 2.33× range versus 11.85× with the prior Euler model). Submission #2 scor | inconclusive |

Sessions: [s01](20261204-151318-study-particles-structured-0.4-42398-m001-minimal-sel-r1/s01.md) · [s02](20261204-151318-study-particles-structured-0.4-42398-m001-minimal-sel-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 carryover

- Data: 3 train runs and 2 validation runs, each 4000 points; dt=0.05 s; 8 columns x1..x4,v1..v4, no missing values. Treat recordings independently.
- Validated hypotheses: H3 (self x,v linear acceleration improves grouped-recording CV over a mean predictor by 6.13%, modest) and H4 (adding self x^3 reduces held-out acceleration MSE by 21.85%). H1 (sine pair interactions versus own x,v) and H2 (other linear x positions versus own x,v) failed their prediction thresholds; these do NOT establish no coupling.
- Fitted equations used for submission: xdot_i=v_i. vdot_i=c0+c1*x_i+c3*x_i^3+c4*v_i; approximate coefficients: (i=1) [-.0129,3.7193,-3.9623,-.5362], (2) [-.0623,3.4481,-3.8364,-.5360], (3) [-.1015,3.3854,-3.8781,-.5854], (4) [-.0698,3.8054,-4.0063,-.5789]. Check equations.json for exact values.
- Submission #1: validation one-step change R² 0.6188 versus VAR(1) reference 0.5231. No check() was run due to episode budget.
- Next episode agenda: first inspect the rendered notebook/submission feedback; consider using the remaining submission to compare alternative nonlinear force laws / interaction terms only after grouped cross-validation, and run `check` on any candidate before submitting. H5 (cross-position linear+cubic terms against a self-cubic baseline) was registered but never tested. Do not treat cross-edge absence as established. Investigate robust derivative smoothing / force-fitting and assess model stability.
```
