# Study: grid · `20261204-132444-study-grid-structured-70752-c002-five-systems-r0`

Experiment E007 · harness agent-study 0.3.1 · model `gpt-6-luna` · 2 episodes · $0.0656 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.955 | 93% / 93% | 0.576 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.588 | 0.576 | 0.955 | 93% / 93% | Relative angles obey dphi_i/dt = w_i-w1. Frequency dynamics are swing-like, with bus-specific bias and damping plus reciprocal sine coupling on lines 1-2, 1-5, 2-3, 2-4, 3-4, and 4-5; fitted shared line strengths are app |
| 2 | 2 | 0.588 | 0.576 | 0.955 | 93% / 93% | The relative phase dynamics satisfy dphi_i/dt = wi-w1, and frequency dynamics follow swing equations with bus-specific bias and damping plus reciprocal sine coupling on lines 1-2, 1-5, 2-3, 2-4, 3-4, and 4-5. These are r |

## Discovery trace (lab notebook)

2 observations, 5 hypotheses (1 open, 3 supported, 1 refuted), 4 tests, 1 decisions; 178 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train: 3 recordings × 4000 samples; validation: 2 × 4000; dt=0.05 s, t runs 0–199.95 s per recording. Nine columns are w1..w5 (rad/s) and phi2..phi5 (rad); no missing values. Values span roughly -1.51 to 1.45 for w and -1.36 to 0.58 for angles. In train, lag-1 autocorrelations are about 0.974–0.978  | inconclusive |
| H1 | 1 | hypothesis | Each relative angle obeys the kinematic relation d(phi_i)/dt = w_i - w1 for i=2..5. · predicts: On held-out validation recordings, the one-step phase increment is predicted by dt times the trapezoidal average of (wi-w1), with pooled phase-increment R² greater than 0.95. | inconclusive |
| T1 | 1 | test | tests H1 with `test_kinematics.py`: n=31992; heldout_trapezoid_increment_R2=0.9965725202742467; rmse=0.0014616776938083465 | supported |
| H2 | 1 | hypothesis | Frequency dynamics are swing-like: each bus has self-damping and pairwise sine coupling only on the six lines {1-2, 1-5, 2-3, 2-4, 3-4, 4-5}; each true line has a reciprocal positive coupling visible in both endpoint frequency equations. · predicts: In validation data, bus-local regressions of wdot_ | inconclusive |
| T2 | 1 | test | tests H2 with `test_topology.py`: minimum_true=1.8018240008610809; maximum_abs_nonedge=0.1989104621317461; gap=1.6029135387293347. True endpoint estimates range 1.8018–2.2219; nonedge estimates range -0.1296–0.1989. | supported |
| H3 | 1 | hypothesis | The frequency derivatives follow a damped swing equation: bus-specific constant torque/bias and self-damping, plus the six reciprocal sine-coupling terms from H2, with time-invariant coefficients across recordings. · predicts: A joint shared-coupling fit on training recordings will reduce held-out v | inconclusive |
| T3 | 1 | test | tests H3 with `test_swing.py`: train_n=59985; val_n=39990; validation_SSE_full=71159.51265691646; validation_SSE_base=96602.69014824566; relative_SSE_reduction=0.26337959587133986. Bias=[1.47051,-0.47649,-0.50703,0.98101,-1.52361]; w coefficients=[-0.49666,-0.55514,-0.48613,-0.51346,-0.49663]; K[(1, | supported |
| D1 | 1 | decision | Keep the submitted swing-equation model rather than spend the second submission on a flexible alternative. The phase identity is strongly validated (R²≈0.997), the held-out reciprocal line coefficients clearly separate six edges from nonedges, and the physics model's validation score 0.5883 essentia | inconclusive |
| O2 | 2 | observation | Separate recordings have high state persistence, substantial phase-to-phase lag correlations, and lower cross-variable frequency correlations. No missing states. Report includes ranges and lagged-correlation summaries per recording. | inconclusive |
| H4 | 2 | hypothesis | A pooled blend of the mechanistic swing predictor and a regularized VAR(1) predictor generalizes better to unseen recordings than the swing predictor alone, because VAR captures residual cross-frequency predictive structure while swing provides the phase-informed coupling. · predicts: Leave-one-reco | inconclusive |
| T4 | 2 | test | tests H4 with `test_blend.py`: OOF_physics_R2=0.58294435 OOF_VAR_R2=0.58241373 best_swing_weight=0.849 blend_R2=0.58296182 gain=0.00001747 | refuted |
| H5 | 2 | hypothesis | Using midpoint phase differences rather than phase-at-start in the sinusoidal coupling features gives a better discretization of the swing equations and improves one-step prediction on unseen recordings. · predicts: Leave-one-recording-out mean one-step change R² improves by more than 0.0002 versus  | inconclusive |

Sessions: [s01](20261204-132444-study-grid-structured-70752-c002-five-systems-r0/s01.md) · [s02](20261204-132444-study-grid-structured-70752-c002-five-systems-r0/s02.md)

## The agent's notes at the end

```
Five-bus power-grid system (two-episode investigation)

Data: train 3 recordings × 4000, validation 2 × 4000, dt=0.05 s, state order w1..w5, phi2..phi5. No missing values; do not difference across recording boundaries. Frequency is rad/s and phase is radians. Lag-1 persistence is high (w about .97, phi about .994), so raw lag correlations are not causal evidence.

Supported model: phi_i derivative is w_i-w1 (held-out trapezoid phase increment R²=.99657). Frequency derivatives fit swing-like equations: bus-specific constant and self-damping, with reciprocal sine coupling along 1-2, 1-5, 2-3, 2-4, 3-4, 4-5. Held-out local candidate regressions separated edge coefficients (1.80–2.22) from nonedges (absolute max .199); joint shared line estimates were approximately [1.959, 2.019, 2.031, 1.911, 1.931, 2.027]. Estimated biases [1.471,-.476,-.507,.981,-1.524], damping [0.497,0.555,0.486,0.513,0.497].

Prediction: trapezoidal phase stepping + Euler frequency stepping gives validation one-step change R²=.5883, slightly above the linear VAR(1) reference .588. One-step fit is dominated by stochastic/load variation; don't expect a large gain from increasingly complex deterministic equations.

Episode 2 probes: OOF leave-one-recording-out blending of swing and VAR yielded only +0.000017 R² over swing (below preregistered .001); reject blending. Midpoint-phase coupling rather than start-phase coupling gave OOF R² .582987 vs .583025 (gain -0.000037); no support for changing the discretization. Midpoint test script is test_midpoint.py. Keep the start-phase model. Current submitted files still encode the physics model and the submission scored .5883.
```
