# Study: particles · `20261204-152716-study-particles-structured-0.4-5044-m001-g2c1-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0654 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 82% / 41% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.523 | 0.522 | 1.000 | 82% / 41% | The system is a damped, approximately linear coupled oscillator: each position increment is approximately its own velocity times dt, and acceleration depends mainly on own position (restoring), adjacent positions (coupli |
| 2 | 2 | 0.523 | 0.522 | 1.000 | 82% / 41% | An approximately linear damped coupled-oscillator model best describes the measured dynamics: each particle's position is advanced from its own velocity, while acceleration depends on its own restoring position, adjacent |

## Discovery trace (lab notebook)

1 observations, 17 hypotheses (16 supported, 1 refuted), 17 tests, 2 decisions; 233 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training data report: three independent recordings, 4000 rows each, dt median 0.05 s, no missing values. All 8 variables are present (x1..x4 positions, v1..v4 velocities); positions span roughly [-1.84,1.71], velocities [-3.08,3.44]. Position lag-1 autocorrelations ~0.998–0.999; velocity ~0.968–0.97 | inconclusive |
| H1 | 1 | hypothesis | For particle 1, v1 at time t accounts for at least 98% of variance in the next 0.05 s position increment x1(t+dt)-x1(t), consistent with dx1/dt=v1. · predicts: Pooled training R² from predicting Δx1 using an intercept and current v1 exceeds 0.98. | inconclusive |
| H2 | 1 | hypothesis | For particle 2, v2 at time t accounts for at least 98% of variance in the next 0.05 s position increment x2(t+dt)-x2(t), consistent with dx2/dt=v2. · predicts: Pooled training R² from predicting Δx2 using an intercept and current v2 exceeds 0.98. | inconclusive |
| H3 | 1 | hypothesis | For particle 3, v3 at time t accounts for at least 98% of variance in the next 0.05 s position increment x3(t+dt)-x3(t), consistent with dx3/dt=v3. · predicts: Pooled training R² from predicting Δx3 using an intercept and current v3 exceeds 0.98. | inconclusive |
| H4 | 1 | hypothesis | For particle 4, v4 at time t accounts for at least 98% of variance in the next 0.05 s position increment x4(t+dt)-x4(t), consistent with dx4/dt=v4. · predicts: Pooled training R² from predicting Δx4 using an intercept and current v4 exceeds 0.98. | inconclusive |
| T1 | 1 | test | tests H1 with `kin_test.py`: pooled R²=0.989030807; slope=0.990564; intercept=-0.001185 | supported |
| T2 | 1 | test | tests H2 with `kin_test.py`: pooled R²=0.988559971; slope=0.990477; intercept=0.000495 | supported |
| T3 | 1 | test | tests H3 with `kin_test.py`: pooled R²=0.987550571; slope=0.989960; intercept=-0.000311 | supported |
| T4 | 1 | test | tests H4 with `kin_test.py`: pooled R²=0.987911467; slope=0.989259; intercept=0.000035 | supported |
| D1 | 1 | decision | The per-recording regressions suggest an approximately linear, damped, nearest-neighbor spring structure: each particle's own position has a strong restoring coefficient, adjacent positions have positive coefficients, and coefficients at greater distances are small. I will test specific position-to- | inconclusive |
| H5 | 1 | hypothesis | Adjacent position x2 has a positive conditional effect on particle 1's acceleration (and thus v1 dynamics), with mean coefficient over independent recordings >0.15. · predicts: The mean across three recording-specific OLS coefficients of x2 in acceleration v1, conditioned on the full state, exceeds  | inconclusive |
| H6 | 1 | hypothesis | Adjacent position x1 has a positive conditional effect on particle 2's acceleration, with mean coefficient over independent recordings >0.15. · predicts: The mean across recordings of the full-state OLS coefficient of x1 in acceleration v2 exceeds 0.15. | inconclusive |
| H7 | 1 | hypothesis | Adjacent position x3 has a positive conditional effect on particle 2's acceleration, with mean coefficient over independent recordings >0.15. · predicts: The mean across recordings of the full-state OLS coefficient of x3 in acceleration v2 exceeds 0.15. | inconclusive |
| H8 | 1 | hypothesis | Adjacent position x2 has a positive conditional effect on particle 3's acceleration, with mean coefficient over independent recordings >0.15. · predicts: The mean across recordings of the full-state OLS coefficient of x2 in acceleration v3 exceeds 0.15. | inconclusive |
| H9 | 1 | hypothesis | Adjacent position x4 has a positive conditional effect on particle 3's acceleration, with mean coefficient over independent recordings >0.15. · predicts: The mean across recordings of the full-state OLS coefficient of x4 in acceleration v3 exceeds 0.15. | inconclusive |
| H10 | 1 | hypothesis | Adjacent position x3 has a positive conditional effect on particle 4's acceleration, with mean coefficient over independent recordings >0.15. · predicts: The mean across recordings of the full-state OLS coefficient of x3 in acceleration v4 exceeds 0.15. | inconclusive |
| H11 | 1 | hypothesis | Particle 1's own position has a restoring effect on its acceleration, with mean conditional coefficient below -0.8. · predicts: The mean across recording-specific full-state OLS coefficients of x1 in acceleration v1 is below -0.8. | inconclusive |
| H12 | 1 | hypothesis | Particle 2's own position has a restoring effect on its acceleration, with mean conditional coefficient below -0.8. · predicts: The mean across recording-specific full-state OLS coefficients of x2 in acceleration v2 is below -0.8. | inconclusive |
| H13 | 1 | hypothesis | Particle 3's own position has a restoring effect on its acceleration, with mean conditional coefficient below -0.8. · predicts: The mean across recording-specific full-state OLS coefficients of x3 in acceleration v3 is below -0.8. | inconclusive |
| H14 | 1 | hypothesis | Particle 4's own position has a restoring effect on its acceleration, with mean conditional coefficient below -0.8. · predicts: The mean across recording-specific full-state OLS coefficients of x4 in acceleration v4 is below -0.8. | inconclusive |
| T5 | 1 | test | tests H5 with `coef_test.py`: recording coefficients 0.365398, 0.408131, 0.439212; mean=0.404247 | supported |
| T6 | 1 | test | tests H6 with `coef_test.py`: recording coefficients 0.368113, 0.406973, 0.413456; mean=0.396181 | supported |
| T7 | 1 | test | tests H7 with `coef_test.py`: recording coefficients 0.592192, 0.255811, 0.231085; mean=0.359696 | supported |
| T8 | 1 | test | tests H8 with `coef_test.py`: recording coefficients 0.384658, 0.294778, 0.258715; mean=0.312717 | supported |
| T9 | 1 | test | tests H10 with `coef_test.py`: recording coefficients 0.805723, 0.028015, 0.263280; mean=0.365673 | supported |
| T10 | 1 | test | tests H11 with `coef_test.py`: recording coefficients -1.216326, -1.257239, -1.415667; mean=-1.296411 | supported |
| T11 | 1 | test | tests H12 with `coef_test.py`: recording coefficients -1.592486, -1.242581, -1.236264; mean=-1.357110 | supported |
| T12 | 1 | test | tests H13 with `coef_test.py`: recording coefficients -1.475311, -1.477151, -1.134607; mean=-1.362356 | supported |
| T13 | 1 | test | tests H14 with `coef_test.py`: recording coefficients -1.509343, -0.972678, -1.086543; mean=-1.189521 | supported |
| T14 | 1 | test | tests H9 with `coef_test.py`: Three per-recording coefficients of x4 in dv3/dt are 0.651259, 0.098935, 0.240380; mean=0.330191. | supported |
| H15 | 2 | hypothesis | Particle 1's own velocity has a negative damping effect on its acceleration, with mean recording-specific coefficient below -0.3. · predicts: Mean of the three recording-specific full-state regression coefficients for v1 in dv1/dt is < -0.3. | inconclusive |
| T15 | 2 | test | tests H15 with `damping_test.py`: coefficients -0.601633,-0.540408,-0.451163 mean -0.531068 | supported |
| H16 | 2 | hypothesis | Dropping distant-position and cross-velocity terms from the acceleration model improves prediction of a held-out training recording versus the unrestricted full-state linear acceleration model. · predicts: Mean leave-one-recording-out R² of Δv/dt for a model using own position, adjacent positions, o | inconclusive |
| T16 | 2 | test | tests H16 with `cv_terms.py`: full fold means 0.064048,0.065977,0.064213; sparse fold means 0.065541,0.066066,0.065237; overall full 0.064746, sparse 0.065615, delta 0.000869 | refuted |
| H17 | 2 | hypothesis | Particle 2's own velocity has a negative damping effect on its acceleration, with mean recording-specific coefficient below -0.3. · predicts: Mean of the three recording-specific full-state regression coefficients for v2 in dv2/dt is < -0.3. | inconclusive |
| T17 | 2 | test | tests H17 with `damping2_test.py`: coefficients -0.530886,-0.506371,-0.556799 mean -0.531352 | supported |
| D2 | 2 | decision | Retain the full-state linear acceleration equations: the sparse nearest-neighbor model's leave-one-recording-out advantage was only 0.000869, below the preregistered meaningful-gain criterion. Keep all ordered graph pairs ranked rather than asserting untested absences; elevate v2→v2 alongside v1→v1  | inconclusive |

Sessions: [s01](20261204-152716-study-particles-structured-0.4-5044-m001-g2c1-r0/s01.md) · [s02](20261204-152716-study-particles-structured-0.4-5044-m001-g2c1-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

## What was learned
- Carried forward O1 and H1–H14 rather than rerunning the data report. The prior report found three training recordings of 4000 rows each, 0.05 s sampling and no missing values.
- Added H15: own-velocity damping for particle 1; full-state regressions by recording gave coefficients -0.601633, -0.540408, -0.451163 (mean -0.531068), supporting a negative conditional effect.
- Added H17: own-velocity damping for particle 2; coefficients -0.530886, -0.506371, -0.556799 (mean -0.531352), likewise supported. These are observational conditional estimates; thermal noise, hidden variables and state correlation remain caveats.
- Compared unrestricted full-state acceleration regression to a sparse model using own position, adjacent positions, own velocity and an intercept by leave-one-recording-out prediction (H16). Sparse-minus-full mean acceleration R² was +0.000869, below the preregistered +0.002 meaningful-gain criterion. H16 was therefore refuted; this small CV advantage is not evidence for a substantial improvement.
- `check` on the full-state model reported training rollout change-R² 0.534 at one and ten steps; largest 10-step movement under 1-SD and 3-SD pushes was 0.47 and 0.70 data ranges. Graph coverage included all ordered pairs. These are training-only diagnostics.
- First submission scored validation one-step change R² 0.5229, essentially the stated VAR(1) reference 0.5231. The second submission, after elevating v2 self-damping confidence in graph.json, scored the same 0.5229. No meaningful validation improvement over VAR(1) was demonstrated.

## Next steps if continuing
- Preserve uncertainty for untested ordered pairs; screened coefficients are not tests of non-edges. The supported position-to-acceleration tests and kinematic effects are conditional observational evidence, not intervention proof.
- If an additional episode were available, test the remaining own-velocity damping edges individually, and perform a carefully preregistered held-out-recording comparison for a physically structured/shared-parameter model. Do not over-interpret tiny CV differences with only three independent runs.
- Avoid spending submissions on near-identical fits without a train-only reason to expect improvement. Current full-state linear model is stable under the supplied check and achieved validation performance at the VAR(1) baseline.
```
