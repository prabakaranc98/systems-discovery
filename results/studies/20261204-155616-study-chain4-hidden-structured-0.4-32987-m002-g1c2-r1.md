# Study: chain4-hidden · `20261204-155616-study-chain4-hidden-structured-0.4-32987-m002-g1c2-r1`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0503 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.875 | – | 0.005 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.014 | 0.005 | 0.875 | – | The best-supported observed conditional dependencies are u3→u2 and u1→u2; u3→u2 replicated with an alternative derivative-smoothing window, whereas u1→u2 is plausible but less robust under a corrected nested baseline. Ot |

## Discovery trace (lab notebook)

1 observations, 9 hypotheses (4 supported, 5 inconclusive), 9 tests, 1 decisions; 155 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 rows; validation has 2 of 2500. All three dimensionless variables complete, dt=0.1. Train ranges u1 .756–2.864, u2 .001–2.118, u3 .001–1.027. Lag-1 autocorrelations are about .993,.993,.981 (u1,u2,u3); strong serial dependence means raw lagged correlations  | inconclusive |
| H1 | 1 | hypothesis | u1 directly drives the instantaneous dynamics of u2, beyond u2's own state and u3; allowing u1-dependent terms improves prediction of smoothed u2 derivative out of time blocks. · predicts: A quadratic conditional derivative model for u2 using all observed states has lower held-out squared error than | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: 30 contiguous held-out blocks; baseline MSE 0.0243535, full MSE 0.0233886, fractional improvement 0.03710; block-bootstrap 95% interval [0.00936, 0.06362]. | supported |
| H2 | 1 | hypothesis | u2 directly drives u1 dynamics conditional on u1 and u3. · predicts: Adding u2-dependent quadratic terms improves held-out smoothed-derivative prediction, with a positive 95% block-bootstrap lower bound on fractional MSE reduction. | inconclusive |
| H3 | 1 | hypothesis | u3 directly drives u1 dynamics conditional on u1 and u2. · predicts: Adding u3-dependent quadratic terms improves held-out smoothed-derivative prediction, with a positive 95% block-bootstrap lower bound on fractional MSE reduction. | inconclusive |
| H4 | 1 | hypothesis | u1 directly drives u3 dynamics conditional on u2 and u3. · predicts: Adding u1-dependent quadratic terms improves held-out smoothed-derivative prediction, with a positive 95% block-bootstrap lower bound on fractional MSE reduction. | inconclusive |
| H5 | 1 | hypothesis | u2 directly drives u3 dynamics conditional on u1 and u3. · predicts: Adding u2-dependent quadratic terms improves held-out smoothed-derivative prediction, with a positive 95% block-bootstrap lower bound on fractional MSE reduction. | inconclusive |
| H6 | 1 | hypothesis | u3 directly drives u2 dynamics conditional on u1 and u2. · predicts: Adding u3-dependent quadratic terms improves held-out smoothed-derivative prediction, with a positive 95% block-bootstrap lower bound on fractional MSE reduction. | inconclusive |
| T2 | 1 | test | tests H2 with `screen_edges.py`: 30 blocks; base MSE 0.05729593, full MSE 0.05669910, mean fractional improvement -0.00671239, bootstrap 95% interval [-0.03346379, 0.02038285]. | inconclusive |
| T3 | 1 | test | tests H3 with `screen_edges.py`: 30 blocks; base MSE 0.05562342, full MSE 0.05669910, mean fractional improvement -0.02821405, bootstrap 95% interval [-0.05841170, -0.00316713]. | inconclusive |
| T4 | 1 | test | tests H4 with `screen_edges.py`: 30 blocks; base MSE 0.01610682, full MSE 0.01659697, mean fractional improvement -0.03298270, bootstrap 95% interval [-0.04855591, -0.01777892]. | inconclusive |
| T5 | 1 | test | tests H5 with `screen_edges.py`: 30 blocks; base MSE 0.01692235, full MSE 0.01659697, fractional improvement 0.00535014, bootstrap 95% interval [-0.02729465, 0.03470177]. | inconclusive |
| T6 | 1 | test | tests H6 with `screen_edges.py`: 30 blocks; base MSE 0.02495911, full MSE 0.02338862, fractional improvement 0.05781463, bootstrap 95% interval [0.02470035, 0.08771234]. | supported |
| H7 | 2 | hypothesis | The conditional u1 contribution to u2 dynamics found in H1 replicates with a wider derivative-smoothing window, reducing dependence on one filter choice. · predicts: Adding quadratic terms in u1 to a conditional quadratic model for the smoothed u2 derivative yields a positive 95% block-bootstrap low | inconclusive |
| H8 | 2 | hypothesis | The conditional u3 contribution to u2 dynamics found in H6 replicates with a wider derivative-smoothing window, reducing dependence on one filter choice. · predicts: Adding quadratic terms in u3 to a conditional quadratic model for the smoothed u2 derivative yields a positive 95% block-bootstrap low | inconclusive |
| T7 | 2 | test | tests H7 with `replicate.py`: 30 blocks; fractional improvement 0.03513513; bootstrap 95% CI [-0.00284478, 0.07277207] using 31-point smoothing and correctly nested baseline excluding all u1-dependent terms. | inconclusive |
| T8 | 2 | test | tests H8 with `replicate.py`: 30 blocks; fractional improvement 0.07703822; bootstrap 95% CI [0.03643711, 0.11428322] using 31-point smoothing and all non-u3 baseline terms. | supported |
| H9 | 2 | hypothesis | A quadratic state-dependent regression fitted directly to one-step changes predicts held-out state changes better than persistence, offering a robust alternative to a smoothed derivative field. · predicts: Blocked out-of-sample coefficient of determination for the direct one-step quadratic model's p | inconclusive |
| T9 | 2 | test | tests H9 with `directcv.py`: Blocked one-step quadratic prediction achieved overall held-out change R²=0.01287037 across 6297 transitions; recording-specific R² values printed by the script were positive but modest. | supported |
| D1 | 2 | decision | Kept the joint quadratic smoothed-derivative model because the truth-free check showed positive 1- and 10-step change R², stable responses to 1/3 SD pushes, and complete pair coverage; no stated stability or coverage failure required a change. A wider-filter replication strengthened u3→u2, while u1→ | inconclusive |

Sessions: [s01](20261204-155616-study-chain4-hidden-structured-0.4-32987-m002-g1c2-r1/s01.md) · [s02](20261204-155616-study-chain4-hidden-structured-0.4-32987-m002-g1c2-r1/s02.md)

## The agent's notes at the end

```
# Run notes

## Episode 1 carryover
- Train/validation each have respectively 3/2 independent recordings, 2500 rows each, dt=0.1. Variables are complete and positive with high lag autocorrelation (~.98-.99). Do not difference across recording boundaries.
- Initial blocked smoothed-derivative tests supported u1→u2 and u3→u2. They are conditional predictive evidence, not intervention proof. In particular, review baseline feature construction when testing incremental effects.
- The joint quadratic derivative model in `model.py` / `equations.json` was a provisional fit.

## Episode 2 results
- Tested robustness with a 31-point Savitzky–Golay derivative and a correctly nested baseline. For u1→u2, the fractional held-out MSE improvement was 3.51%, but its 95% block-bootstrap interval [-0.28%, 7.28%] crossed zero (H7/T7 inconclusive). This matters because the original H1 custom baseline accidentally included some u1-dependent terms while omitting some baseline quadratic terms; retain H1 as evidence but do not overstate it.
- For u3→u2, the wider-filter test gave 7.70% improvement, CI [3.64%, 11.43%] (H8/T8 supported), corroborating the earlier H6 result (5.78%, CI [2.47%, 8.77%]).
- Other directions remain unresolved. Their earlier tests were inconclusive; negative predictive gains are not proof of no causal edge. All six pairs are listed in graph.json, ranked by evidence rather than omitted.
- A blocked direct quadratic regression on one-step changes beat persistence modestly in train data (R² 0.01287; H9/T9). Current smoothed-derivative quadratic model passed truth-free checks: one-step change R² .024, 10-step .048, push response at 1 and 3 SD remained within .19 and .40 data ranges, with 30 terms and all six graph pairs covered.
- Submitted current model once; validation one-step change R² was 0.0141, below the stated VAR(1) reference 0.0198. This is an important limitation: the model's train check and supported derivative predictions did not translate into the best validation one-step score. No second submission was made.

## Next steps
- On a future run, use training-only blocked CV to compare simple ridge/linear VAR, polynomial direct-change regression, and smoothed derivative fields. Select for blocked one-step change prediction, not only derivative fit or truth-free rollout stability.
- Re-check all feature index sets for genuine nested comparisons. Replicate directional tests across filter widths and preferably independent recordings; use recording-level uncertainty in addition to block resampling.
- Consider regularization and lower-complexity models before submitting. Keep equations.json and model.py consistent, run check iteratively, and avoid using validation except for the permitted final submission feedback.
```
