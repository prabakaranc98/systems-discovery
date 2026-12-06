# Study: particles · `20261205-214120-study-particles-structured-0.4-46368-c011-direct-r1`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0535 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 82% / 25% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.523 | 0.522 | 1.000 | 82% / 25% | The state is consistent with four one-dimensional particles with near-exact kinematics (v_i drives x_i) and positive nearest-neighbor position couplings in acceleration. For forecasting, I use the unrestricted train-fitt |
| 2 | 2 | 0.523 | 0.522 | 1.000 | 82% / 25% | The system is a damped, linearly coupled particle chain: each particle's velocity drives its position, each position contributes a restoring acceleration, and adjacent positions couple to neighboring accelerations. A ful |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (4 supported, 2 refuted), 6 tests, 2 decisions; 186 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 4000-row runs and validation 2×4000; no missing values. dt 0.05 s; positions span roughly [-1.8,1.7], velocities roughly [-3.3,3.4]. Position lag-one own correlations near 1 and velocity near .97; adjacent position lag correlations ~.1-.32, while contemporaneous velocity cros | inconclusive |
| H1 | 1 | hypothesis | Direct edge x2 → v1: displacement of particle 2 contributes a positive restoring-force component to particle 1's acceleration, conditional on all observed positions and velocities. · predicts: The coefficient of x2 in the linear conditional model for Δv1/Δt is positive, with a block-bootstrap 95% lo | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: OLS coefficient 0.36775; block-bootstrap 95% interval [0.23148, 0.52038]; run-specific coefficients [0.33885, 0.40854, 0.46296]. | supported |
| H2 | 1 | hypothesis | The four particles form a nearest-neighbor position-coupled chain: each adjacent particle's position directly contributes a positive coefficient to the other's acceleration (x1↔v2, x2↔v3, x3↔v4, including x2→v1 already tested). · predicts: All five not-yet-tested directed neighbor coefficients in ac | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Estimates and block-bootstrap 95% lower bounds: x1→v2 0.3300 [0.2011, …]; x2→v3 0.3109 [0.1866, …]; x3→v2 0.3251 [0.1662, …]; x3→v4 0.3296 [0.1754, …]; x4→v3 0.3316 [0.1963, …]. Minimum lower bound 0.16623. Signs across runs are mostly positive, but x3→v4 and x4→v3 estima | supported |
| H3 | 1 | hypothesis | Each particle's velocity directly drives its own position derivative: v_i → x_i for i=1,…,4, with unit coefficients. · predicts: Conditional regressions of Δx_i/Δt on the full midpoint state have positive v_i coefficients whose block-bootstrap 95% lower bounds exceed zero and whose estimates are nea | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Own-velocity coefficients [1.00073, 1.00086, 1.00132, 1.00007]; block-bootstrap lower bounds [0.99977, 0.99978, 1.00025, 0.99900]. Every run's slopes are close to one. | supported |
| H4 | 1 | hypothesis | The observed dynamics are adequately modeled by exact kinematics plus linear, state-dependent acceleration; this physical model predicts held-out changes better than an unrestricted linear VAR(1). · predicts: Leave-one-recording-out validation on the three training recordings will give a positive me | inconclusive |
| T4 | 1 | test | tests H4 with `test_h4.py`: Leave-one-recording-out mean per-variable change-R² gain was -0.006796. Fold gains were -0.00714, -0.00623, -0.00702; physics model position R² about .985–.990, velocity R² .030–.072, while VAR was slightly better in every fold. Full-data acceleration coefficients show a  | refuted |
| D1 | 1 | decision | Keep the supported kinematic and nearest-neighbor force interpretation for the causal graph. For forecasting, switch the submitted one-step model to a fitted unrestricted linear VAR on state changes: recording-held-out testing refuted the preregistered claim that the midpoint physical model predicts | inconclusive |
| H5 | 2 | hypothesis | Conditional on all observed positions and velocities, non-nearest-neighbor positions have negligible direct effects on acceleration: every coefficient x_i → dv_j/dt with /i-j/>1 has magnitude below 0.10 acceleration units per position unit. This tests a practical absence bound, not exact zero. · pre | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: Point estimates for x_i→acceleration_j with /i−j/>1 were [-0.0122, -0.0118, 0.0525, -0.0102, -0.0197, 0.0498]. The block-bootstrap 95th percentile of the maximum absolute coefficient was 0.19833 (median maximum 0.11574). | refuted |
| H6 | 2 | hypothesis | Each particle's own position contributes a negative conditional acceleration component (a restoring-force self-edge x_i→v_i), given all observed state variables. · predicts: For each i, the 97.5th percentile of the contiguous-block bootstrap coefficient for x_i in the acceleration regression for v_i | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: Self-position acceleration coefficients were [-1.2573, -1.2807, -1.2691, -1.1257]; all three recording-specific estimates were negative. Block-bootstrap 97.5th-percentile upper bounds were [-1.1080, -1.1098, -1.1311, -1.0009], with maximum upper bound -1.00087. | supported |
| D2 | 2 | decision | Retain the training-fitted VAR(1) predictor: prior recording-held-out testing found the simpler midpoint physical forecast slightly worse, and the current files pass stable rollout/push checks. Expand graph.json to explicitly rank all 56 ordered pairs rather than omitting unresolved pairs (which wou | inconclusive |

Sessions: [s01](20261205-214120-study-particles-structured-0.4-46368-c011-direct-r1/s01.md) · [s02](20261205-214120-study-particles-structured-0.4-46368-c011-direct-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

- Physical system description: four particles, positions/velocities sampled at 0.05 s; 3 train recordings and 2 validation recordings, each 4000 rows. Data are complete.
- Strong kinematic signal: finite-difference position rates are almost exactly own velocities. Supported H3.
- Conditional acceleration regressions show negative own-position coefficients and positive nearest-neighbor position coefficients. H1 and H2 support the positive adjacent position-to-acceleration links; block-bootstrap CIs account for serial correlation, but latent common causes remain possible.
- A midpoint-force linear model was slightly worse than a VAR on leave-one-recording-out change R² (gain -0.00680), so H4 was refuted. Full train VAR submission scored 0.5231 validation one-step R², matching the stated VAR(1) reference.
- Check found 10-step rollout change R² 0.539 and moderate stability under pushes. Equations had 72 terms because the unrestricted VAR is dense. Graph listed 14/56 pairs: this is a caution, since omitted pairs are asserted absent and absence was not systematically tested.
- Next: expand/refine graph scoring and avoid interpreting dense predictive VAR coefficients as direct causal edges. Consider assessing edge absences via conditional block-bootstrap intervals/screening, and compare a sparse physical model against VAR with recording-level CV. Try a structured nearest-neighbor force plus kinematic integrator and an explicit test of whether it improves over VAR. Check graph coverage carefully before submission.

## Episode 2 closeout
- Reused the Episode 1 data report rather than repeating it, as required.
- H5 tested practical absence of the six non-neighbor position→acceleration effects (|coefficient|<0.10). The block-bootstrap maximum 95th percentile was 0.1983, so this bound was refuted/inconclusive as to actual existence; do not infer no non-neighbor edges from small point estimates.
- H6 found negative conditional self-position→acceleration coefficients for all four particles; estimates roughly -1.1 to -1.3 and all run-specific signs agreed. This is support conditional on the observed-state physical model; latent confounding is still possible.
- Submitted the full-state train-fitted VAR(1), with validation change-R² 0.5231, the same as the reference VAR. Checks: training rollout change-R² 0.534 (1 step), 0.539 (10); perturbation checks stable; 72 equation terms. Graph enumerates all 56 pairs, with tested direct edges ranked high and unresolved pairs low.
```
