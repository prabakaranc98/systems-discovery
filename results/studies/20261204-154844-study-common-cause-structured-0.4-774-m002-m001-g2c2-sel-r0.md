# Study: common-cause · `20261204-154844-study-common-cause-structured-0.4-774-m002-m001-g2c2-sel-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0445 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.001 | 0.001 | 0.400 | – | Observed drift is weakly predictable from the current observed state. The most credible direct edges are u2→u1 and u1→u2, supported by conditional long-horizon drift coefficients; the other four directed pairs are untest |
| 2 (chosen) | 2 | 0.013 | 0.013 | 0.800 | – | The observed dynamics have supported conditional drift links u2→u1 and u1→u2 from the earlier grouped midpoint-drift tests, and u2→u3 from a strong one-step conditional HAC screen. These are observational direct-effect c |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (3 supported, 4 refuted), 7 tests, 2 decisions; 126 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Three training recordings (2500 rows each) and two validation recordings (2500 each); variables dimensionless, dt=0.1. No missing values. Train ranges u1 [-2.99,2.50], u2 [-2.50,3.63], u3 [-1.06,1.28]; strong lag-1 autocorrelations (roughly 0.962–0.997). Lagged correlations are large in both directi | inconclusive |
| H1 | 1 | hypothesis | u2 directly drives u1 in the observed-state drift. · predicts: A regression of the 10-step average drift of u1 on midpoint u1,u2,u3 has a negative partial coefficient for u2 with Newey–West /t/ > 3.5. | inconclusive |
| H2 | 1 | hypothesis | u1 directly drives u2 in the observed-state drift. · predicts: A regression of the 10-step average drift of u2 on midpoint u1,u2,u3 has a positive partial coefficient for u1 with Newey–West /t/ > 3.5. | inconclusive |
| H3 | 1 | hypothesis | u3 directly drives u2 in the observed-state drift. · predicts: A regression of the 10-step average drift of u2 on midpoint u1,u2,u3 has a negative partial coefficient for u3 with Newey–West /t/ > 3.5. | inconclusive |
| T1 | 1 | test | tests H1 with `test_edges.py`: u2->u1 coef=-0.07603 se=0.01714 t=-4.44 abs_t=4.44 | supported |
| T2 | 1 | test | tests H2 with `test_edges.py`: u1->u2 coef=0.08123 se=0.01638 t=4.96 abs_t=4.96 | supported |
| T3 | 1 | test | tests H3 with `test_edges.py`: u3->u2 coef=-0.11737 se=0.03395 t=-3.46 abs_t=3.46 | refuted |
| D1 | 2 | decision | The episode-1 midpoint-drift linear model produced only 0.0012 validation change R², so I will prioritize one-step predictive structure rather than interpret its coefficients as a complete dynamical law. I will evaluate candidate nonlinear/current-state and short-history predictors using training-on | inconclusive |
| H4 | 2 | hypothesis | A one-step predictor that uses recent observed increments in addition to the current state predicts held-out changes better than a predictor based only on the current state. · predicts: Across contiguous training holdouts, adding the previous 1-3 increments will increase pooled change R² by more tha | inconclusive |
| T4 | 2 | test | tests H4 with `test_history.py`: current_state_r2=0.01195443 history_r2=0.00947131 delta=-0.00248312 | refuted |
| H5 | 2 | hypothesis | u1 directly drives u3 in the observed-state one-step drift, beyond the linear effects of u2 and u3. · predicts: The coefficient of u1 in a pooled regression of one-step u3 change on current u1,u2,u3 has absolute HAC t statistic > 3.5. | inconclusive |
| T5 | 2 | test | tests H5 with `test_u1_u3.py`: u1_to_u3_coef=-0.00796285 se=0.01775430 t=-0.448503 abs_t=0.448503 | refuted |
| H6 | 2 | hypothesis | u2 directly drives u3 in the observed-state one-step drift, conditional on u1 and u3. · predicts: The u2 coefficient in the linear one-step u3 drift has absolute HAC t statistic > 3.5. | inconclusive |
| H7 | 2 | hypothesis | u3 directly drives u1 in the observed-state one-step drift, conditional on u1 and u2. · predicts: The u3 coefficient in the linear one-step u1 drift has absolute HAC t statistic > 3.5. | inconclusive |
| T6 | 2 | test | tests H6 with `test_remaining.py`: u2_to_u3_coef=0.09604272 se=0.01871116 t=5.132910 abs_t=5.132910; u3_to_u1_coef=0.00976375 se=0.03687027 t=0.264814 abs_t=0.264814 | supported |
| T7 | 2 | test | tests H7 with `test_remaining.py`: u2_to_u3_coef=0.09604272 se=0.01871116 t=5.132910 abs_t=5.132910; u3_to_u1_coef=0.00976375 se=0.03687027 t=0.264814 abs_t=0.264814 | refuted |
| D2 | 2 | decision | One-step pooled OLS on current states is a better-aligned model for the score than the earlier midpoint-drift estimator: the prior submission scored 0.0012, while direct training fit gives roughly 0.0125 on validation in a local check. The new conditional one-step screen supports u2→u3 strongly and  | inconclusive |

Sessions: [s01](20261204-154844-study-common-cause-structured-0.4-774-m002-m001-g2c2-sel-r0/s01.md) · [s02](20261204-154844-study-common-cause-structured-0.4-774-m002-m001-g2c2-sel-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

## What was learned
- Data are clean CSVs with 3 train and 2 validation independent recordings, 2500 samples each, dt=0.1. Dimensionless u1/u2/u3 have high lag-1 autocorrelation; their strong raw lagged correlation should not be read as direct causation.
- First-difference dynamics are extremely noisy. Regression of 10-step average drift on midpoint states with grouped Newey–West covariance (lag 100) produced significant conditional u2→u1 negative partial association (coef -0.076, HAC t=-4.44) and u1→u2 positive (coef 0.081, t=4.96). These support H1/H2, but hidden common causes are not excluded.
- u3→u2 yielded coef -0.117, abs HAC t=3.46, just under the pre-registered 3.5 threshold (H3 did not pass). Other directions were not tested as hypotheses; their estimates from this same screen were weak / uncertain.
- Linear equations based on h=10 drift gave a very poor one-step validation score (0.0012, vs stated VAR reference 0.0125). The training check showed one-step rollout R²=-0.005; 10-step rollout R²=0.017. The model was stable under pushes but inadequate for one-step prediction.

## Next episode agenda
1. Immediately inspect this episode's lab and submissions and build on supported H1/H2 rather than restart.
2. Try a strictly causal next-state regression using x[t] (not midpoint) for Δx[t], test validation performance against persistence and a train-only VAR. Compare with smoothing/latent-state estimation; cannot use validation to choose coefficients.
3. Investigate nonlinear features / delayed terms and repeated-run stability. Use block/HAC methods (the h=10 intervals overlap); distinguish association from causation and note latent common-driver confounding.
4. Keep a parsimonious submission even if graph unresolved. Use `check`, then submit. Do not interpret a good one-step score as proof of graph.

## Episode 2 update
- Important modeling lesson: for one-step change prediction, fit the current state directly to the next increment rather than estimating a coarse midpoint drift and using it as Euler dynamics. The former improved the validation score from 0.0012 to 0.0125 (same as supplied VAR(1) reference).
- An OLS test of adding three prior increments to current state was worse in leave-one-recording-out CV (R² 0.00947 vs 0.01195), so do not add lagged differences by default.
- New one-step HAC screening: u2→u3 was strong (coef 0.0960, abs t 5.13), u1→u3 was near zero (abs t 0.45), u3→u1 near zero (abs t 0.26). Earlier support remains for u2→u1 and u1→u2. These are conditional observational links; non-detection is not proof of absence.
- Submitted current-state linear equations fit pooled one-step drift. Further nonlinear/hidden-state structure was not established in this episode.
```
