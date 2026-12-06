# Study: particles · `20261205-214421-study-particles-structured-0.4-46372-c011-direct-r3`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0605 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 69% | 0.621 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.622 | 0.621 | 1.000 | 100% / 69% | The positions have nearly kinematic updates dx_i/dt=v_i. Acceleration is well predicted by a damped, nonlinear Duffing-like model with an own-position cubic term and modest cross-position linear terms. Conditional predic |
| 2 | 2 | 0.622 | 0.621 | 1.000 | 100% / 69% | Four-particle oscillator with near-unit kinematic updates x_i(t+dt) from v_i, damped acceleration, strong self-restoring cubic forces, and observed-state-dependent cross-position force terms. Whole-recording tests suppor |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (4 supported, 1 refuted), 5 tests, 2 decisions; 186 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Report finds 3 independent training recordings (4000 rows each) and 2 validation (4000 each), 8 state variables x1..x4 positions and v1..v4 velocities, dt=0.05 s, no missing values. Positions range roughly -1.84..1.73 and velocities -3.08..3.44. Position lag-1 autocorrelations ~0.998-0.999 and veloc | inconclusive |
| H1 | 1 | hypothesis | x1 has a positive conditional one-step predictive effect on v2's acceleration after controlling for all other observed positions and velocities; this is not yet a direct-edge claim. · predicts: The coefficient of x1 in the pooled regression of Δv2/0.05 on the full current state is positive, with a 9 | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Full-state coefficient x1→acceleration(v2)=0.3383; 95% block-bootstrap CI [0.2177, 0.4755] (600 resamples, block length 50). | supported |
| H2 | 1 | hypothesis | A nonlinear sine-of-position-difference force basis predicts accelerations better than a linear state-space force basis on unseen recordings. · predicts: Leave-one-recording-out acceleration R² averaged across v1..v4 improves by more than 0.01 when adding sin(xi) and sin(xi−xj) features to the linea | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: LO-recording-out mean acceleration R²: linear=0.06475, sine-expanded=0.26989, improvement=0.20514. Each fold improved across all four acceleration targets. | supported |
| H3 | 2 | hypothesis | x2 has a positive conditional one-step predictive effect on v1 acceleration after controlling for the complete observed state; this is predictive evidence, not a direct-edge conclusion. · predicts: The 2.5th percentile of the recording-stratified circular block-bootstrap distribution (block length 5 | inconclusive |
| T3 | 2 | test | tests H3 with `test_h3.py`: coefficient=0.3680021; 95% percentile block-bootstrap CI=[0.2346829, 0.5067020], n=600, block_length=50 | supported |
| H4 | 2 | hypothesis | Adding pairwise sine-of-position-difference terms to a linear-state plus self-cubic acceleration model improves acceleration prediction on unseen recordings. · predicts: Leave-one-recording-out mean acceleration R² averaged over v1..v4 will increase by more than 0.01 relative to the same linear-stat | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: LO-recording mean acceleration R² baseline=0.27040894, expanded=0.26983706, improvement=-0.00057188. Per-fold/target scores are in script output. | refuted |
| H5 | 2 | hypothesis | v1 directly drives the rate of change of x1 through the kinematic relation between velocity and position. · predicts: In a complete-state conditional block bootstrap of x1 rate, the 2.5th percentile for v1's coefficient will exceed 0.8 (the kinematic coefficient should be approximately one). | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: coefficient=0.990447; 95% block-bootstrap CI=[0.988901, 0.991799], n=600, block_length=50 | supported |
| D1 | 2 | decision | Retain the episode-1 self-cubic plus full linear position-force model: the H4 whole-recording CV did not support adding pairwise sine-difference terms beyond that baseline. Keep the Taylor position update and fitted damping/force constants, supported by the strong kinematic relation in H5. Separate  | inconclusive |
| D2 | 2 | decision | The updated submission again scored 0.6221 on validation (unchanged from submission #1), so do not spend the final submission on a change without new evidence. The training-only stability/rollout check is acceptable. Preserve the self-cubic model, and document that cross-force edges are ranked as co | inconclusive |

Sessions: [s01](20261205-214421-study-particles-structured-0.4-46372-c011-direct-r3/s01.md) · [s02](20261205-214421-study-particles-structured-0.4-46372-c011-direct-r3/s02.md)

## The agent's notes at the end

```
Episode 1 summary
- Data: train 3 independent recordings × 4000 transitions; validation 2 × 4000; dt=0.05; variables x1..x4,v1..v4; no missing data. Position lag-1 autocorrelation ~0.998-0.999; velocity ~0.97.
- H1/T1 supported conditional predictive claim x1 -> acceleration(v2), after conditioning on all current states: coefficient 0.3383; 95% contiguous-block bootstrap CI [0.2177,0.4755], block length 50. This was not a hidden-confounder-robust direct-edge result.
- H2/T2 supported predictive claim: leave-one-recording-out acceleration R² rose from 0.06475 (linear full-state) to 0.26989 (linear plus sin(position) and pairwise sine differences), delta 0.20514 on all folds/targets. Follow-up exploratory comparisons showed own-coordinate sine or own-coordinate cubic each achieved ~0.270 LO-recording R²; pairwise sine differences alone did not improve over linear (~0.065). Cubic appears parsimonious and stable.
- Fitted an Euler-style Duffing-like model: dx_i/dt=v_i; dv_i/dt = bias + linear combination of positions + cubic own position + own velocity damping. One-step predictions used half-step acceleration for positions. Submitted model achieved validation R² 0.6221, above VAR(1) reference 0.5231.
- No `check` was run because only one step remained before episode ended. Cross-position graph edges are exploratory/provisional; hidden confounding was not ruled out. The graph includes edges from the fitted model even where evidence is weak. Next episode: inspect new rendered study brief/notebook; improve graph tests, use check before submit, and use second submission if needed.

## Episode 2 close-out
- Episode 2 submission #2 retained the self-cubic acceleration model and Taylor position step; validation one-step R² remained 0.6221 (same as episode 1 submission #1), so no further model change was warranted.
- H3 bootstrap supports a positive conditional predictive x2→v1 acceleration coefficient (0.368, 95% block CI [0.235, 0.507]); H5 supports near-unit v1→x1 kinematics (0.990, CI [0.989, 0.992]). These are different evidentiary strengths; do not equate the cross-force association with direct causation when hidden causes are not ruled out.
- H4 found pairwise sine-difference terms add no LO-recording prediction after self-cubic terms (ΔR²=-0.00057); nonlinear features beat linear-only H2, but avoid assuming one expanded basis always helps.
- `check` passed the training-only trajectory test (10-step change R² 0.852); 1 SD push max 1.31× range, 3 SD push 3.22×. Keep an eye on large perturbation extrapolation.
- Graph includes all 64 self + ordered pairs. Scores distinguish supported kinematics, strong own-force terms, conditional cross-force links, and low-confidence untested pairs; low score is not a tested null.
```
