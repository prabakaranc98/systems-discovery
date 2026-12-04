# Study: particles · `20261204-152716-study-particles-structured-0.4-5052-m001-g2c2-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0371 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1990041, Requested 12658. Please try again in 81ms. Visit 

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 82% / 45% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.523 | 0.522 | 1.000 | 82% / 45% | A useful provisional model is a kinematic update for positions and a linear, damped, locally coupled acceleration field. The supported evidence is that own-position acceleration coefficients are negative and nearest-neig |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (3 supported, 5 refuted), 8 tests, 0 decisions; 173 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 4,000-row recordings, dt exactly 0.05 s; 12,000 rows, no missing state values. Position ranges roughly [-1.84,1.71], velocities [-3.08,3.44], means near zero. Position lag-1 autocorrelations ~0.9986 and velocity ~0.971–0.975. Cross-correlation positions form a chain-like patt | inconclusive |
| H1 | 1 | hypothesis | Positions evolve kinematically: each x_i's one-step change is primarily 0.05*v_i, and there are no cross-particle velocity terms in the position update. · predicts: Across within-recording transitions, the through-origin one-step prediction x_i(t+1)-x_i(t)=0.05 v_i(t) explains >99% of the variance i | inconclusive |
| T1 | 1 | test | tests H1 with `test_kin.py`: particle R² [0.988939, 0.988468, 0.987448, 0.987795]; minimum 0.987448 | refuted |
| H2 | 1 | hypothesis | Acceleration is coupled mainly through nearest-neighbor position differences: adding the adjacent particles' positions to an own-state acceleration model improves prediction for particles 1–4 on held-out recordings. · predicts: Leave-one-recording-out linear acceleration models using (x_i,v_i) plus  | inconclusive |
| T2 | 1 | test | tests H2 with `test_neighbors.py`: Fold target relative-MSE reductions: [[-0.00250,0.00664,0.01511,0.00670],[0.00618,0.00898,0.00553,-0.00648],[0.00726,0.00504,0.00255,0.00317]]; mean 0.00484861 | refuted |
| H3 | 1 | hypothesis | Each particle's own velocity contributes a dissipative term to its acceleration, beyond the instantaneous positions of all four particles. · predicts: Across leave-one-recording-out folds, adding v_i to the all-position acceleration regression reduces mean held-out acceleration MSE by more than 2%. | inconclusive |
| T3 | 1 | test | tests H3 with `test_damp.py`: Fold target relative-MSE reductions: [[0.01527,0.01337,0.01668,0.01343],[0.01436,0.01329,0.00889,0.01470],[0.01228,0.01457,0.01677,0.01463]]; mean 0.0140196 | refuted |
| H4 | 1 | hypothesis | The mean mechanical force has a local spring-like structure: acceleration of particle i has a negative coefficient on its own position and positive coefficients on immediate-neighbor positions. · predicts: In each leave-one-recording-out training fit, at least 90% of tested own-position and adjacent | inconclusive |
| T4 | 1 | test | tests H4 with `test_signs.py`: Across three leave-one-recording-out fits, all 30 own-position/adjacent-position coefficients had spring-consistent signs (fraction 1.0). | supported |
| H5 | 2 | hypothesis | A nonlinear polynomial feature library for accelerations predicts held-out recordings better than a linear state model, consistent with nonlinear forces or damping. · predicts: The mean relative held-out acceleration MSE reduction from adding nonlinear terms exceeds 0.01 across recording folds. | inconclusive |
| T5 | 2 | test | Tested H5 on all three leave-one-recording-out folds; degree-three polynomial features materially improved held-out acceleration prediction. | supported |
| H6 | 2 | hypothesis | Acceleration contains nonlinear cubic spring terms based on adjacent displacement differences, beyond linear position/velocity effects. · predicts: Adding adjacent relative-position cubics (x_j-x_i)^3 to each acceleration equation reduces mean leave-one-recording-out acceleration MSE by more than 1% | inconclusive |
| T6 | 2 | test | The adjacent-extension cubic spring specification failed to improve held-out prediction; all folds were slightly worse. | refuted |
| H7 | 2 | hypothesis | The acceleration of each particle contains a nonlinear own-velocity contribution beyond linear damping and positions. · predicts: Adding each particle's v_i^3 feature to its own acceleration equation improves mean leave-one-recording-out acceleration MSE by more than 1%. · refines H5 | inconclusive |
| T7 | 2 | test | Own-velocity cubes did not yield held-out acceleration prediction gains. | refuted |
| H8 | 2 | hypothesis | Adding nonlinear position polynomial terms to the linear acceleration equations improves held-out prediction. · predicts: A cubic polynomial of the four positions added to linear all-state accelerations yields a mean relative held-out MSE reduction above 0.01. · refines H5 | inconclusive |
| T8 | 2 | test | Position-polynomial forces improved acceleration prediction substantially and consistently across held-out recordings. | supported |

Sessions: [s01](20261204-152716-study-particles-structured-0.4-5052-m001-g2c2-r1/s01.md) · [s02](20261204-152716-study-particles-structured-0.4-5052-m001-g2c2-r1/s02.md)

## The agent's notes at the end

```
Episode 1 summary (four-particle, 0.05 s data)

- Training: 3 independent 4,000-sample recordings, no missing values; position autocorrelation ~0.9986 and velocity ~0.97. Position cross-correlations were strongest for adjacent particles.
- The strict kinematic magnitude test (increment R² > .99) narrowly failed: minimum particle R² = .98745 for Δx = 0.05v. Treat this as a useful approximation, not a verified exact relationship.
- Linear neighbor positions only improved held-out acceleration MSE by 0.485% on average (below preregistered 2%); adding own velocity improved it 1.40% (also below 2%). These misses do not show absence: thermal innovations make Δv noisy.
- Strongest positive structural result: in three leave-one-recording-out OLS fits, all 30 own/adjacent position coefficients had spring-consistent signs (own position negative, neighboring positions positive). This is associational/predictive evidence, not an intervention; hidden common forcing or collinearity remain possibilities.
- Submitted provisional OLS acceleration equations with kinematic position updates. Validation one-step R² = 0.5228, essentially equal to VAR(1) reference 0.5231; no material gain demonstrated.

Next episode: first inspect current brief and build on notebook. Try more robust identification of acceleration amid thermal noise: regress Δv directly (avoid treating the noisy divided acceleration as high precision), use grouped/whole-recording validation, block-bootstrap uncertainty, and assess force terms with simpler parameterized local spring/damping forms. Compare models on the score's change targets and avoid claiming graph absences without screening. Before submitting, run the training-only stability/rollout check. Consider a second submission only if a changed model has a defensible expected improvement; validation feedback is only aggregate one-step R².
```
