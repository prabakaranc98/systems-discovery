# Study: common-cause · `20261205-214125-study-common-cause-structured-0.4-46372-c011-direct-r0`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0558 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.013 | 0.013 | 0.800 | – | A compact linear VAR(1) predicts changes modestly better than persistence across held-out recordings. In particular, u1→u2 and u2→u3 show conditional predictive associations after controlling the other observed current v |
| 2 | 2 | 0.013 | 0.013 | 0.800 | – | A compact pooled linear VAR(1) provides modest predictive value for one-step changes and is stable under training-data rollout checks. Conditional predictive links u1→u2 and u2→u3 are strongest: both were significant und |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (5 supported, 1 refuted), 6 tests, 3 decisions; 155 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Three independent training recordings (2,500 samples each) and two validation recordings (2,500 each), dt=0.1, all dimensionless, no missing values. Ranges vary across runs: train u1 [-2.99,2.50], u2 [-2.50,3.63], u3 [-1.05,1.28]; all series strongly autocorrelated (lag-1 roughly .962-.997). Lagged  | inconclusive |
| H1 | 1 | hypothesis | Predictive, not direct: u2's current value has a nonzero conditional association with the next change in u3, after conditioning on the current values of u1 and u3. · predicts: In a pooled within-recording regression of Δu3 on an intercept and current u1,u2,u3, the HAC-robust test of the u2 coefficie | inconclusive |
| T1 | 1 | test | tests H1 with `hac_test.py`: u2 coefficient in Δu3=0.0096043, HAC SE=0.0019417, z=4.9464, p=7.5600e-7 | supported |
| H2 | 1 | hypothesis | Predictive, not direct: current u1 has a nonzero conditional association with Δu2 after conditioning on current u2 and u3. · predicts: The coefficient of current u1 in the linear regression of Δu2 on an intercept and current u1,u2,u3 has a HAC p-value below 0.0017 (Bonferroni-adjusted screening leve | inconclusive |
| T2 | 1 | test | tests H2 with `hac_all.py`: u1 coefficient in Δu2=0.0182505, HAC SE=0.0019044, z=9.5833, p=9.3968e-22 | supported |
| H3 | 1 | hypothesis | A linear one-step model using the current observed state predicts changes better than persistence on an unseen training recording. · predicts: Leave-one-recording-out fits of Δu on (1,u1,u2,u3) achieve mean held-out R² across all target variables greater than 0.005, where persistence has R²=0. | inconclusive |
| T3 | 1 | test | tests H3 with `cv_linear.py`: held-out recording R²s: 0.002684,0.000386,0.023068; 0.000781,0.016703,0.021041; -0.000105,0.018701,0.023916; mean across 9 values=0.0119082 | supported |
| D1 | 1 | decision | Use a compact linear current-state model for one-step prediction: it achieves positive whole-recording held-out predictive R², whereas added quadratic/cubic terms did not improve leave-one-recording-out performance reliably. Treat u1→u2 and u2→u3 as the strongest conditional predictive links, not pr | inconclusive |
| H4 | 2 | hypothesis | A quadratic current-state model predicts held-out recording changes better than the linear VAR by at least 0.002 average per-target R². · predicts: The mean across three held-out recordings and three targets of (quadratic-model R² minus linear-model R²) exceeds 0.002. | inconclusive |
| T4 | 2 | test | Quadratic-feature leave-one-recording-out comparison. | refuted |
| H5 | 2 | hypothesis | Current u2 has a positive conditional association with Δu3 across the three training recordings after conditioning on current u1 and u3 and allowing run-specific intercepts. · predicts: The pooled run-fixed-intercept coefficient for u2 is positive, with a two-sided HAC p-value below 0.01, and all th | inconclusive |
| H6 | 2 | hypothesis | Current u1 has a positive conditional association with Δu2 after conditioning on current u2 and u3, consistently across runs. · predicts: The pooled run-fixed-intercept coefficient for u1 is positive, with a two-sided HAC p-value below 0.01, and all three run-specific coefficients are positive. · re | inconclusive |
| T5 | 2 | test | Replicated conditional cross-lag coefficients with run-specific intercepts and within-run HAC covariance. | supported |
| T6 | 2 | test | Replication of u1→Δu2 with run-specific intercepts. | supported |
| D2 | 2 | decision | Keep a compact pooled linear current-state model: quadratic features failed a preregistered leave-one-recording-out improvement criterion, and the current model is stable in truth-free rollouts. Rank u1→u2 and u2→u3 highest because their conditional predictive associations replicated with positive c | inconclusive |
| D3 | 2 | decision | Finalize submission #2 at validation one-step R²=0.0125, matching the VAR(1) reference. Do not spend the remaining submission on a model with no train-held-out evidence of improvement; quadratic expansion worsened held-out performance. Preserve all six ranked pairs because weaker predictive screenin | inconclusive |

Sessions: [s01](20261205-214125-study-common-cause-structured-0.4-46372-c011-direct-r0/s01.md) · [s02](20261205-214125-study-common-cause-structured-0.4-46372-c011-direct-r0/s02.md)

## The agent's notes at the end

```
 0.0096043, HAC SE 0.0019417, p=7.56e-7.
  - u2→Δu1: 0.0036548, SE 0.0019389, p=.0594.
  - u3→Δu2: -0.0035140, SE .0035165, p=.318.
  - u1→Δu3: -0.0007963, SE .0018195, p=.662.
  - u3→Δu1: .0009764, SE .0035231, p=.782.
  Non-significance is not evidence of absent direct edges; results cannot eliminate latent common causes.
- H1 and H2 supported predictive-existence hypotheses; H3 supported a prediction claim using whole-recording leave-one-run-out, mean R² on changes .011908 (positive but mostly attributable to u3). Results: H1/H2/H3.
- Fitting quadratic/cubic polynomial features gave no repeatable held-out gain over linear; avoid complexity given weak change predictability. Current-state VAR(1) is a compact baseline.
- Critical model implementation caution: for `predict(X)` returning next states, coefficient array must have rows=input variables and columns=output changes. An initial transposed implementation scored poorly in `check`; it was corrected before submission. Correct implementation has `return X + X @ A + c` with A equal to OLS design coefficient rows for u1,u2,u3, not target-by-input orientation.
- Final validation score was 0.0125, matching the stated VAR(1) reference. Thus this is a reasonable baseline, not a meaningful improvement.

## What to try next
1. If another episode allows testing, prioritize robustness beyond pooled HAC: estimate per-recording cross effects and/or use block bootstrap, plus explicit held-out recording predictive comparisons.
2. To claim direct edges, seek a design or test that can rule out hidden common inputs; conditional observed-state regression alone is insufficient.
3. Explore small nonlinear models only with run-held-out comparisons and stability checks, perhaps shrinkage; do not let in-sample fit choose complexity.
4. Re-run `check` after model edits when budget permits; verify matrix orientation, rollout stability, and graph ranking. The graph lists all six ordered cross-pairs because no absence was established.

## Episode 2 final update
- Replicated H1/H2 predictive effects with shared slopes and recording-specific intercepts; HAC lag 20 p-values were 1.19e-6 for u2→Δu3 and 4.43e-21 for u1→Δu2, and all three run-specific slopes were positive for each. This strengthens predictive robustness but still cannot establish direct causation in the presence of hidden common causes.
- Preregistered quadratic-vs-linear LO-recording test failed: mean per-target R² gain -0.0016575 (threshold +0.002). Keep the pooled linear model.
- Training-only `check`: 1-step change R² .009, 10-step .118, pushes stable (largest move .20 and .31 data range for 1 SD and 3 SD), 12 equation terms, all six ordered pairs listed. Submitted model #2 matched VAR reference on validation (R² .0125); no meaningful improvement demonstrated.
- Final graph ranks u1→u2 and u2→u3 first, with the other pairs lower but retained. This is an evidence ranking, not proof that first two are direct causes; unobserved confounding remains unresolved.
```
