# Study: particles · `20261204-152716-study-particles-structured-0.4-5057-m001-g2c1-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0520 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 85% | 0.620 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.621 | 0.620 | 1.000 | 100% / 85% | The observed system is well approximated by Euler kinematics with positions advancing from their own velocities, while accelerations combine local cubic confinement, velocity damping, and primarily nearest-neighbor posit |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (5 supported), 5 tests, 1 decisions; 189 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 recordings × 4000 rows, validation 2 × 4000; dt=0.05 s exactly, no missing values. x ranges about [-1.84,1.71], v about [-3.08,3.44]. Lag-1 autocorrelations are ~0.998-0.999 for positions and ~0.968-0.978 for velocities. Cross-lag correlations show neighbor position relationships, but co | inconclusive |
| H1 | 1 | hypothesis | Local cubic confinement is a dominant part of acceleration dynamics beyond a linear VAR-like force model. · predicts: A cubic-feature regression will achieve mean held-recording acceleration R² above 0.20 on the three training recordings. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: mean held-recording R²=0.269837; per-target/fold R²=[0.27165,0.26350,0.22723,0.29827,0.28021,0.27095,0.29377,0.24052,0.30899,0.28018,0.22577,0.27701] | supported |
| H2 | 1 | hypothesis | Neighbor position x2 has a positive direct linear contribution to particle 1 acceleration, conditional on the other state variables and local polynomial self-forces. · predicts: The familywise-adjusted 99.6875% one-sided HAC lower confidence bound for the x2 coefficient in dv1/dt is above zero. · re | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: beta=0.366729, HAC SE=0.088512, Bonferroni one-sided lower bound=0.125092 (Newey-West lag 40; 16-edge family correction) | supported |
| H3 | 1 | hypothesis | Each particle's velocity directly determines its own position derivative (kinematic update); test the x1–v1 relation first. · predicts: The conditional coefficient of v1 in dx1/dt has a familywise-adjusted HAC lower bound above zero. | inconclusive |
| T3 | 2 | test | tests H3 with `test_h3.py`: beta 0.9904469681467356 hac_se 0.000852464856111652 lower_bound 0.9883158060064565 lag 40 | supported |
| H4 | 2 | hypothesis | Position x1 has a positive direct linear contribution to particle 2 acceleration after conditioning on the full state and local nonlinear confinement. · predicts: In a pooled conditional acceleration regression, beta(x1) minus 2.5 Newey-West standard errors will exceed zero. | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: beta 0.3324270634952787 hac_se 0.08548818903352251 lower_bound 0.1187065909114724 lag 40 | supported |
| H5 | 2 | hypothesis | Position x3 has a positive direct linear contribution to particle 2 acceleration, conditional on the full state and local cubic confinement. · predicts: The position coefficient's Newey-West lag-40 lower bound using the 2.5-SE corrected threshold will be above zero. | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: beta 0.3268921786593566 hac_se 0.08548818903352251 lower_bound 0.11317170607555033 lag 40 | supported |
| D1 | 2 | decision | Retain the compact Euler candidate with exact kinematic position updates, own-position cubic confinement, own-velocity damping, and nearest-neighbor linear position forces. H3 confirms the x1 kinematic relation; H2, H4, H5 independently support three adjacent position-to-acceleration links, while he | inconclusive |

Sessions: [s01](20261204-152716-study-particles-structured-0.4-5057-m001-g2c1-r1/s01.md) · [s02](20261204-152716-study-particles-structured-0.4-5057-m001-g2c1-r1/s02.md)

## The agent's notes at the end

```
 no missing values. Trajectories are strongly autocorrelated, so recording-level holdouts and within-recording robust uncertainty estimates were preferable to random row splits.
- A polynomial acceleration model with local square/cube features achieved mean leave-one-recording-out R² = 0.26984 across four acceleration targets and three held-out runs (H1 supported). This supports nonlinear predictive structure beyond a linear acceleration model, but does not prove every polynomial term is causal.
- Conditional regression of finite-difference acceleration, controlling for all current positions and velocities and local position squares/cubes, with Newey–West lag 40 and a conservative 2.5-SE cutoff, supported three positive position effects: x2→v1 (beta 0.36673, SE 0.08851; H2), x1→v2 (beta 0.33243, SE 0.08549; H4), and x3→v2 (beta 0.32689, SE 0.08549; H5). HAC controls serial error correlation but cannot rule out bias from omitted interactions or correlated state variables.
- The conditional estimate for v1→dx1/dt was beta 0.99045, HAC SE 0.00085, and adjusted lower bound 0.98832 (H3 supported), consistent with the kinematic update. Other particle kinematics were not individually tested this episode.
- Submitted equations used Euler updates, own-velocity damping, local cubic confinement, and nearest-neighbor linear position terms. Training checker: one-step change R² 0.640, 10-step 0.849, 1-SD perturbation stayed within 1.52 data ranges, but 3-SD perturbation diverged to 12.07 ranges. Do not rely on extrapolation.
- The submitted graph lists 56 distinct-variable directed pairs; omitting diagonal pairs fixed the checker’s graph coverage from 64/56 to 56/56. Unverified links remain screening/model-based guesses, not established edges.
- Submission #1 scored validation one-step change R² = 0.6207, above the VAR(1) reference 0.5231. No further submission was made.

## What to try next
- If another episode is available, test v2→x2, v3→x3, and v4→x4 individually with the same robust conditional procedure; replicate supported adjacent force effects in other recordings or via a second test design.
- Screen and then test the other neighbor position-to-acceleration links, using a prespecified multiple-comparison correction and HAC computed separately within recordings. Test non-edges only when the data have enough power to distinguish absence from uncertainty.
- Investigate whether pairwise relative-position terms (e.g. x_i−x_j) better express interactions than separate position coefficients. Compare held-recording prediction and stability, not in-sample fit alone.
- Seek better large-state stability: try regularization or a physically constrained force basis; preserve local validation performance while reducing extreme push divergence. Do not tune against validation repeatedly.
- Keep the submitted version as a useful baseline; use the second submission only if a clearly better candidate is supported by training checks and a principled validation comparison.
```
