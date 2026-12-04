# Study: particles · `20261204-150037-study-particles-structured-0.4-87367-c009-gen3-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0641 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.947 | 82% / 45% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.523 | 0.522 | 0.947 | 82% / 45% | A fitted pooled linear state-to-acceleration model combined with kinematic position updates predicts one-step changes well in training diagnostics (mean R² .533). It is a predictive model, not a verified causal graph. On |
| 2 | 2 | 0.523 | 0.522 | 0.947 | 82% / 45% | The recordings support a repeatable positive conditional predictive association between x2 and next-step v1 acceleration (H2, with prior-screen selection caveats), but this does not identify an intervention cause. Pairwi |

## Discovery trace (lab notebook)

3 observations, 3 hypotheses (3 supported), 3 tests, 3 decisions; 192 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report: train has 3 independent recordings of 4000 rows each (t=0..199.95 s), validation 2 of 4000; columns x1..x4,v1..v4, dt=.05s. Physical units unspecified beyond position/velocity. No missing values, duplicate recording-time pairs, or cleaning. Lag-1 autocorrelations x=.998-.999, v=.968-.97 | inconclusive |
| O2 | 1 | observation | Exploratory train-only regression screen (not edge decisions): regress within-recording acceleration Δv/0.05 on intercept and all eight current state variables separately per recording. Coefficients for x2→v1 were 0.365, 0.408, 0.439 across recordings; x1→v2 0.368, 0.407, 0.414; x2→v2 self-position  | inconclusive |
| H1 | 1 | hypothesis | In recording 2, x2 has a positive conditional predictive association with next-step acceleration v1 (Δv1/0.05), after controlling linearly for the intercept and all other current x and v coordinates. This does not claim an intervention effect. · predicts: The x2 regression coefficient is positive an | inconclusive |
| T1 | 1 | test | tests H1 with `confirm_x2_v1.py`: n=3999; bootstrap 2000 reps, block length 100, seed 2025; x2 coefficient=0.43921235; 95% percentile CI=[0.18940864,0.72208731]; bootstrap SD=0.13184877 | supported |
| D1 | 1 | decision | Important audit: the exploratory `screen.py` actually printed all three training recordings, including recording 2, before H1 was registered; the later statement that the screen used only recordings 0-1 was inaccurate. Therefore H1’s interval is a valid within-recording block-bootstrap summary condi | inconclusive |
| D2 | 1 | decision | Pooled linear acceleration model gives near-exact kinematic position changes and noisy-but-predictable accelerations; its training-data one-step change R² per coordinate was [.98894,.98847,.98745,.98779,.07406,.07443,.07050,.06299], mean .533. Keep acceleration coefficients (not causal claims) becau | inconclusive |
| H2 | 2 | hypothesis | In recording 0, the coefficient of x2 in the linear conditional model for Δv1/0.05 on all eight current states is positive. · predicts: The one-sided 95% moving-block bootstrap lower percentile for the x2 coefficient exceeds 0. · refines H1 | inconclusive |
| T2 | 2 | test | Fixed-pair block-bootstrap replication in recording 0 produced a positive x2 coefficient and one-sided lower bound above zero, meeting H2's registered criterion. This strengthens repeatability across runs, though the run was seen by the prior screen and thus does not remove selection concerns. | supported |
| H3 | 2 | hypothesis | Pairwise relative-position sine features add out-of-recording predictive information for acceleration beyond a linear model of all current states. · predicts: Across leave-one-recording-out folds, pairwise relative sine features will reduce pooled held-out acceleration SSE relative to linear current | inconclusive |
| T3 | 2 | test | The six-feature relative-sine class had a small positive pooled leave-one-recording-out gain (relative SSE reduction 0.00030545), satisfying the registered >0 prediction criterion, but it worsened one of three held-out recordings and its average benefit is negligible. This is weak class-level predic | supported |
| D3 | 2 | decision | Retain the pooled linear acceleration model plus exact kinematic position updates as the primary candidate: the relative-sine feature class's pre-registered LO-recording-out gain is only 0.03% and is inconsistent across held-out runs, so it does not justify replacing the stable parsimonious model. C | inconclusive |
| O3 | 2 | observation | A separate explicit rollout audit yielded lower 10-step score and larger extreme-push displacement than the harness check, reflecting a different implementation/metric and emphasizing sensitivity to horizon and push protocol. It found mean coordinate change R² 0.5293 one-step and 0.4910 for 10-step  | inconclusive |

Sessions: [s01](20261204-150037-study-particles-structured-0.4-87367-c009-gen3-r1/s01.md) · [s02](20261204-150037-study-particles-structured-0.4-87367-c009-gen3-r1/s02.md)

## The agent's notes at the end

```
 terms adds held-out-recording acceleration prediction over linear all-state model | Supported narrowly as prediction | `test_relative_sine.py`: pooled LO-recording-out SSE reduction .00030545; fold changes +.002491, -.005070, +.003535. Tiny, inconsistent gain; no individual pair or causal edge established. |

## Model / graph and unresolved limitations
- Kept simple pooled linear acceleration model with exact xdot=v; relative-sine group gave too little/inconsistent improvement to add. `check` reported mean change R² .533 (1-step), .537 (10-step), 1/3-SD pushes 0.48/0.70 ranges, 40 terms, 56/56 graph pairs.
- Additional `audit_candidate.py` endpoint metric differs: 0.5293 one-step, 0.4910 ten-step; simultaneous common-sign pushes reached .75 and 1.51 ranges. This is protocol-sensitive and finite-horizon, not identified intervention behavior. Do not claim repair or causal stability.
- Graph retains 56 ranked pairs, with x2→v1 high based on repeat predictive association and v_i→x_i high based on kinematic definition; all scores are rankings, not causal probabilities. No individual absence has been tested. Remaining neighboring-position coefficients are provisional, with major collinearity / omitted-variable / noise rivals.
- No validation observations used to confirm a claim. Submission #1 previously scored .5228 in episode 1; model not altered from pooled linear candidate. The model's accuracy does not establish graph truth.

## Episode 2 closeout
- Submission #2 used the same pooled linear model candidate as submission #1; validation one-step change R² again was 0.5228 (VAR(1) reference 0.5231). This is a score only, not confirmatory evidence for any hypothesis.
- Findings to carry: H2 fixed-pair repetition supports x2's positive conditional predictive association in another training run under its bootstrap criterion, but rec0 was already screened in episode 1; H1 has the same caveat. Neither identifies causal intervention effects. H3's nonlinear relative-sine group improves pooled leave-one-recording-out SSE by only 0.0305%, with one fold worse, and gives no individual edge support.
- Candidate linear model is modestly predictive; harness rollout/push diagnostics were acceptable, while a separate endpoint/push implementation was more pessimistic. Treat both as diagnostics with protocol dependence, not intervention proof. The graph has every directed off-diagonal pair, provisionally ranked; no absence claims have been verified.
- There is no further episode. For a later study with fresh data, preregister one or a small number of pairwise conditional hypotheses before looking at confirmation recordings; reserve runs prospectively; use intervention/randomized perturbation or defensible natural experiments for causal edges. Test nonlinear alternatives with a meaningful predeclared held-out gain threshold and independent replicates. Compare noise-aware dynamical models and multi-step behavior, and distinguish kinematic identities from learned forces.
```
