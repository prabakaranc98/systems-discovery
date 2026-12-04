# Study: climate · `20261204-141501-study-climate-structured-0.4-90404-c005-v04-luna-r1`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0613 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.722 | – | 0.054 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.092 | 0.054 | 0.722 | – | A monthly linear change-VAR captures conditional coupling among the four ENSO indices, with particularly strong held-out predictive contribution from current WWV to next-month Niño 3.4 change. The training HAC conditiona |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (4 supported, 1 refuted), 5 tests, 1 decisions; 159 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed the native monthly files and intersected all four sources for 1980-2015: 432 complete months, 360 train and 72 validation rows. NINO and SOI are year + 12 monthly values; WWV uses YYYYMM and its anomaly column divided by 1e14; wind uses the ANOMALY section, not ORIGINAL DATA. No missing rows  | supported |
| H1 | 1 | hypothesis | The four-index system contains useful one-month cross-variable coupling: a joint linear VAR(1) for state changes predicts 2010-2015 changes better than independent self-history (diagonal) models. · predicts: The jointly fitted VAR(1) achieves at least 0.02 higher pooled change R² than the diagonal m | supported |
| T1 | 1 | test | tests H1 with `test_var.py`: n_train 359 n_validation 71 var_change_R2 0.1264777326506228 diagonal_change_R2 0.0777401829129446 delta 0.0487375497376782 | supported |
| H2 | 1 | hypothesis | Past Niño 3.4 anomaly provides predictive information for the next month's SOI change beyond SOI self-history and the other measured indices (a directed nino34 → soi edge). · predicts: On 2010-2015, full linear change regression for SOI has at least 0.01 greater target R² than the otherwise identica | supported |
| T2 | 1 | test | tests H2 with `test_var.py`: soi_R2_full 0.17651240461976037 soi_R2_without_nino 0.17779999894540455 nino_to_soi_delta -0.0012875943256441813 | refuted |
| H3 | 1 | hypothesis | Equatorial Pacific warm-water-volume anomaly at month t contributes to the next month's Niño 3.4 change conditional on the other three indices (wwv → nino34). · predicts: Including wwv(t) improves 2010-2015 target-specific change R² for nino34 by more than 0.01 relative to a model omitting wwv(t). · | supported |
| T3 | 2 | test | tests H3 with `test_h3.py`: nino34_R2_full 0.31518858866652666 nino34_R2_without_wwv 0.09530652611743107 wwv_to_nino34_delta 0.2198820625490956 | supported |
| H4 | 2 | hypothesis | Current Niño 3.4 anomaly has a nonzero conditional linear association with next-month SOI change after controlling for current SOI and the other measured indices (a one-month lagged edge candidate). · predicts: The coefficient on current nino34 in the SOI-change equation has a two-sided Newey-West H | inconclusive |
| T4 | 2 | test | tests H4 with `test_hac.py`: SOI-target HAC-screen nino34 coefficient -0.9321204203969434, t=-7.683049457387827, p=1.5400346572013613e-13; H4_pvalue 1.5400346572013613e-13 | supported |
| D1 | 2 | decision | Continue with a parsimonious change-VAR(1) as the submitted dynamics: the held-out ablation finds a strong conditional WWV→Niño 3.4 contribution; separate HAC screening shows multiple conditional linear signals, but a single validation interval and H2's near-zero SOI predictive gain caution against  | inconclusive |
| H5 | 2 | hypothesis | A self-history-only equation for wind850 changes generalizes better to 2010-2015 than the full four-predictor linear change equation. · predicts: Replacing the full model with the diagonal wind850 equation increases wind850 validation change-R² by more than 0.05 (both relative to persistence). · ref | inconclusive |
| T5 | 2 | test | tests H5 with `test_wind.py`: wind850_R2_full -0.12035039255133495 wind850_R2_own_only 0.050106830873276276 own_only_gain 0.17045722342461123 | supported |

Sessions: [s01](20261204-141501-study-climate-structured-0.4-90404-c005-v04-luna-r1/s01.md) · [s02](20261204-141501-study-climate-structured-0.4-90404-c005-v04-luna-r1/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

## What happened
- O1 already existed and parses the NOAA native formats correctly: common 1980–2015 coverage, train 1980–2009, validation 2010–2015; WWV uses the anomaly column / 1e14 and wind uses the ANOMALY block.
- Completed H3: conditional OLS trained through 2009 found validation Niño 3.4 change R² 0.3152 with WWV versus 0.0953 without it (gain 0.2199). Supported as held-out predictive contribution, not intervention evidence.
- Added H4 existence test for nino34→soi. A training change regression with Bartlett Newey–West HAC (12 lags) yielded coefficient −0.9321, t=−7.683, p≈1.54e−13. Supported conditional association. This is compatible with the earlier H2 *prediction* test being refuted: that ablation failed to improve 2010–2015 SOI R²; the two tests ask different questions.
- Tested H5: wind850 own-state-only change equation validation R² 0.0501 versus −0.1204 for the full equation, gain 0.1705. This suggests unstable cross-predictor generalization for that target, but the one-period tuning risk is substantial.
- `check` on the pre-existing linear change-VAR gave training rollout R² 0.220 at one step and 0.551 at ten, push stability checks passed (largest move 0.82× and 1.25× data range for 1 SD and 3 SD pushes), 20 equation terms, graph lists all 16 ordered pairs.
- Submitted #1 with the pre-existing full VAR model, validation one-step R² 0.0921, below the stated VAR(1) reference 0.155. A late attempt to replace the wind equation aborted before writing files, so it had no effect on the submission. No second submission was made.

## Next time
- Investigate why the official validation one-step score (0.0921) differs from the stated 0.155 linear-VAR reference before investing in nonlinear terms. Verify precisely whether scoring uses change R², averaged target R², transition alignment and the same parser/fit.
- Compare full and ablated models using exactly the official scoring function, especially for wind850; keep the one-step and multi-step stability checks.
- For the graph, distinguish conditional predictive association, robust existence inference and physical causality. All have different evidential strength. Do not label untested links absent; retain all pairs if only screening statistics exist.
```
