# Study: climate · `20261204-153304-study-climate-structured-0.4-32494-m001-root-test-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0565 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1992398, Requested 16746. Please try again in 275ms. Visit

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.667 | – | 0.054 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.092 | 0.054 | 0.667 | – | The recorded data support a strongly coupled monthly ENSO system. Conditional VAR(6) screening supports a wind850 -> nino34 predictive direction (H3), but the WWV -> nino34 direction and nino34 -> SOI component were not  |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (2 supported, 3 refuted, 2 inconclusive), 7 tests, 0 decisions; 172 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed the four native NOAA sources and aligned 432 complete monthly observations, Jan 1980–Dec 2015. Year×12 files parsed for Niño 3.4 and SOI, selecting finite values and rejecting -99.99 sentinels; WWV date records used third (anomaly) field divided by 1e14; wind data used year×12 rows after the  | inconclusive |
| H1 | 1 | hypothesis | Past WWV anomalies add predictive information for Niño 3.4 beyond Niño, wind and SOI history (a recharge/preconditioning direction). · predicts: A joint conditional Granger test of WWV lags 1–6 in a VAR(6), controlling all four variables' lags 1–6, will have p < 0.01 for the Niño equation on 1980–20 | inconclusive |
| H2 | 1 | hypothesis | Niño 3.4 anomalies drive subsequent west-Pacific wind and SOI changes, even conditioning on the other indices' histories. · predicts: Joint conditional Granger tests of Niño lags 1–6 will yield p < 0.01 in both wind850 and SOI equations. | inconclusive |
| H3 | 1 | hypothesis | West-Pacific wind anomalies drive later Niño 3.4 anomalies after conditioning on the recent history of Niño, WWV and SOI. · predicts: Omitting wind lags 1–6 will worsen the Niño equation at conditional Granger p < 0.01. | inconclusive |
| T1 | 1 | test | tests H1 with `granger_test.py`: VAR(6) conditional partial F for WWV -> nino34: F=1.0139, p=0.41599707, incremental RSS fraction=0.0182. | inconclusive |
| T2 | 1 | test | tests H2 with `granger_test.py`: VAR(6) conditional partial-F p-values: nino34 -> wind850 = 1.3327993e-05; nino34 -> soi = 0.3081593; pre-registered maximum = 0.3081593. | inconclusive |
| T3 | 1 | test | tests H3 with `granger_test.py`: VAR(6) conditional partial F wind850 -> nino34: F=4.8113, p=0.00010081902, partial RSS fraction=0.0807. | supported |
| H4 | 1 | hypothesis | A quadratic instantaneous state-response model predicts monthly changes better than a linear VAR(1) state model, indicating useful nonlinearity at one-month resolution. · predicts: In a forward holdout within the training era (fit 1980–1999, test 2000–2009), quadratic features improve mean change-R² | inconclusive |
| T4 | 1 | test | tests H4 with `nonlinear_test.py`: Forward training-era holdout: linear per-variable change-R² [0.197134, 0.248717, 0.076996, 0.387458]; quadratic [0.137477, 0.314912, -0.080953, 0.377207]; mean gain -0.0404151 (threshold was > 0.01). | refuted |
| H5 | 2 | hypothesis | Wind850 history improves forward prediction of Niño 3.4 beyond histories of Niño, WWV and SOI, replicating H3 on a later training-era holdout. · predicts: Adding six lags of wind850 to an otherwise identical six-lag regression increases held-out Niño change R² by more than 0.01 on 2000–2009, when bo | inconclusive |
| T5 | 2 | test | tests H5 with `replicate_wind.py`: 119 held-out months; Niño change R² with six lags of all four variables = 0.2080213433468101; restricted model excluding all six wind850 lags = 0.18454226871452617; gain = 0.023479074632283936. | supported |
| H6 | 2 | hypothesis | A regularized cubic instantaneous state-response model predicts ENSO monthly changes better than the linear VAR(1), despite the earlier unregularized quadratic model's failure. · predicts: A cubic polynomial ridge model with regularization chosen on a pre-2000 inner time split improves mean change R | inconclusive |
| T6 | 2 | test | tests H6 with `cubic_model_test.py`: Selected ridge alpha=100 on 1995–1999 inner split (inner mean R² 0.14818982585207152); 2000–2009 linear OLS mean change-R²=0.23244066599026825, cubic ridge=0.18152591157209114, gain=-0.05091475441817711. | refuted |
| H7 | 2 | hypothesis | A shrinkage-regularized linear state-response model generalizes better than unregularized VAR(1), because ENSO index regressors are correlated and the training sample is short. · predicts: Ridge regression with alpha selected using 1995–1999 improves mean 2000–2009 change R² by more than 0.01 agains | inconclusive |
| T7 | 2 | test | tests H7 with `ridge_linear_test.py`: Selected alpha=10 (inner mean R² 0.34468043579714513); 2000–2009 linear OLS mean change-R²=0.23244066599026825, ridge=0.24108179954137116, gain=0.008641133551102909. | refuted |

Sessions: [s01](20261204-153304-study-climate-structured-0.4-32494-m001-root-test-r1/s01.md) · [s02](20261204-153304-study-climate-structured-0.4-32494-m001-root-test-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes (ENSO)

- Parsed native files with a script: yearly 12-month tables for Niño3.4 and SOI, WWV date records (third field anomaly / 1e14), and wind rows specifically after the ANOMALY section. Aligned all four complete months from 1980-01 through 2015-12 (432 observations). Training analysis used only 1980–2009; validation is 2010–2015.
- Strong month-to-month persistence: lag-1 autocorrelation about .95 for Niño3.4 and WWV and .70/.68 for wind/SOI. Correlations alone are not enough for causal claims.
- Conditional VAR(6) screening (training only): wind850 -> nino34 p=.0001008; nino34 -> wind850 p=.0000133; nino34 -> wwv p=8.1e-10; wind850 -> wwv p=6.1e-57; soi -> wwv p=.00122; wwv -> wind850 p=.00910. H3 supported under nominal partial-F criterion, but it is not intervention evidence. WWV -> Niño p=.416, and nino34 -> SOI p=.308; treat these non-significant results as inconclusive, not absent edges. Conventional VAR F reference assumes well-behaved errors; serial persistence may inflate apparent significance.
- A quadratic instantaneous state model failed a chronological within-training holdout (mean R² gain vs linear = -0.0404), likely overfit. Simple current-state linear delta equations were submitted. Truth-free check found moderate multi-step stability, but the actual validation score was only 0.0921, below the VAR(1) reference 0.155. This is a key negative result: do not simply repeat this model in Episode 2.
- Next: inspect the runner brief/notebook state and build on this work. Prioritize a better one-step change predictor, preferably regularized state features and carefully chosen training window, evaluate on temporal splits inside 1980–2009 (not 2010–15), and check multi-step rollout before the next submission. Model output only receives the current row, so cannot directly include lagged state unless represented through predictors available in the row. Could try compact ridge/feature selection or robustly estimable interaction / cubic terms, but only retain them if time-forward training holdouts improve. Preserve raw-file parsing and explicit units/sentinel checks. Keep every graph pair unless its absence has genuinely been tested.
```
