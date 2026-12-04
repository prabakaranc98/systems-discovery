# Study: climate · `20261204-153304-study-climate-structured-0.4-32492-m001-g2c2-test-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0580 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.556 | – | 0.091 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.123 | 0.091 | 0.556 | – | NOAA records were aligned month by month over 1980–2015, using WWV anomaly / 1e14 and the wpac850 ANOMALY section; the four measures have strong persistence and ENSO-related associations. A state-only ridge-linear model  |
| 2 | 2 | 0.123 | 0.091 | 0.556 | – | The monthly system is represented provisionally by a stable ridge-linear state-to-change model in [nino34, wwv, wind850, soi] order. The tested support is for predictive value of the state over persistence (H1), a small  |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (3 supported, 3 refuted), 6 tests, 1 decisions; 161 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed NOAA-native files using NINO/SOI year-month tables, WWV date records and its anomaly field divided by 1e14, and specifically the ANOMALY section (not ORIGINAL) of wpac850. From 1980-01 to 2015-12 all 432 monthly rows are complete and contiguous; 0 missing cells. Ranges: Niño3.4 -2.08..2.61 °C | inconclusive |
| H1 | 1 | hypothesis | The current four-index state contains useful information about next-month changes beyond persistence, and a state-only linear coupled model should generalize across withheld multiyear blocks. · predicts: Six-fold blocked training-period prediction of monthly changes using all four current variables  | inconclusive |
| T1 | 1 | test | tests H1 with `test_var_cv.py`: n=359, six contiguous 60-transition folds; pooled change-skill R²=0.2908089856; SSE=673.2364363 vs persistence SSE=949.3019831. | supported |
| H2 | 1 | hypothesis | Trade-wind anomalies carry lagged predictive information for next-month Niño3.4 change beyond recent histories of all four indices. · predicts: Adding wind850's six lags to a conditional history model gives p<0.0042 (Bonferroni threshold for 12 directed pairs), supporting a directional predictive ed | inconclusive |
| T2 | 1 | test | tests H2 with `test_granger.py`: n=354, partial F=2.51498 on (6,327) df, p=0.0215239; SSE reduced=18.26044, full=17.45496. | refuted |
| H3 | 2 | hypothesis | Warm-water-volume anomalies carry lagged predictive information for next-month Niño3.4 change beyond recent histories of all four indices. · predicts: Adding the six current-through-five-month WWV lags to a conditional history model gives partial-F p<0.0042, consistent with a predictive edge wwv ->  | inconclusive |
| T3 | 2 | test | tests H3 with `test_wwv_nino.py`: n=354 F=1.3296428 df=(6,327) p=0.24326871 reduced_SSE=17.880808 full_SSE=17.454958 | refuted |
| H4 | 2 | hypothesis | Niño3.4 anomalies have lagged predictive information for next-month SOI change conditional on histories of all four indices. · predicts: The six-lag partial-F test gives p<0.0042 for nino34 -> soi. | inconclusive |
| T4 | 2 | test | tests H4 with `test_nino_soi.py`: n=354 F=33.783236 df=(6,327) p=1.1424377e-31 reduced_SSE=578.65042 full_SSE=357.21898 | supported |
| H5 | 2 | hypothesis | A modestly regularized state-to-change linear model generalizes better than unregularized OLS across blocked training folds. · predicts: Pooled blocked six-fold out-of-fold R² for ridge penalty 10 on standardized state features exceeds OLS by more than 0.001. · refines H1 | inconclusive |
| T5 | 2 | test | tests H5 with `test_ridge_cv.py`: OLS_R2=0.2908089856 ridge10_R2=0.2937169409 difference=0.0029079552 | supported |
| H6 | 2 | hypothesis | SOI carries lagged predictive information for next-month Niño3.4 change beyond six-month histories of all four indices. · predicts: The six-lag conditional partial-F test for soi -> nino34 has p<0.0042. | inconclusive |
| T6 | 2 | test | tests H6 with `test_soi_nino.py`: n=354 F=1.609547 df=(6,327) p=0.14371068 reduced_SSE=17.970454 full_SSE=17.454958 | refuted |
| D1 | 2 | decision | Keep the compact state-only ridge-linear transition: blocked training CV supports its modest advantage over OLS, while quadratic/cubic state expansions degrade pooled blocked CV. The six-lag conditional tests support nino34 -> soi predictive direction but do not pass the pre-registered threshold for | inconclusive |

Sessions: [s01](20261204-153304-study-climate-structured-0.4-32492-m001-g2c2-test-r0/s01.md) · [s02](20261204-153304-study-climate-structured-0.4-32492-m001-g2c2-test-r0/s02.md)

## The agent's notes at the end

```
 monthly indices

## Data handling
- Native formats are different: NINO34 and SOI are year + 12 monthly values; `wwv.dat` is YYYYMM with volume and anomaly columns; `wpac850.txt` has ORIGINAL and ANOMALY sections. Parse only the ANOMALY rows for wind and divide the WWV anomaly by 1e14.
- `data_report.py` aligns all four measures by (year, month), screens sentinels, reports summary statistics/lag correlations, and exports aligned/train/validation CSVs. 432 complete contiguous months from Jan 1980–Dec 2015, split 360 train and 72 validation rows.

## Evidence / results
- H1 supported: six contiguous five-year blocked CV folds, current-state VAR change regression pooled persistence-relative change skill R²=0.2908. This is predictive evidence only; adjacent-block dependence and shared drivers remain concerns.
- Polynomial terms did not generalize in blocked CV: degree 2 hurt and degree 3 hurt substantially. Standardized ridge with penalty 10 was best among tested linear ridge settings for average blocked per-variable change skill (~0.2774); OLS was ~0.2745. However, exploratory validation scores varied by penalty and must not be treated as an independent model-selection set.
- H2 refuted under its *preregistered threshold*, not evidence of no causal effect: six-lag conditional wind850 -> nino34 partial-F p=.0215, above Bonferroni .0042 for 12 directions. F reference ignores serial dependence and unmeasured drivers remain.
- Submission #1 used ridge-linear one-step state-to-change coefficients; validation R²=0.1235, below stated VAR(1) reference 0.155. Thus blocked CV did not translate to validation here. Files submitted: `model.py`, `equations.json`, `graph.json`.

## Next episode agenda
1. Reuse and inspect `data_report.py` and all aligned files; do not repeat raw parsing blindly. Preserve recording boundaries and month alignment.
2. Beat the validation reference by modeling monthly changes, with selection only on training blocked CV. Try lags in a stateful or augmented representation only if the model interface allows it; otherwise estimate single-state transitions carefully. Tune regularization / partial pooling by blocked CV, possibly per-output standardized scoring. Try a compact nonlinear/threshold model only with strong blocked-CV support; polynomial expansion was weak.
3. Verify the actual grading metric: one-step R² is for predicted changes, variables count equally. Don't tune on repeated feedback except in the explicitly allowed submission process.
4. For graph inference, preregister corrected conditional lag tests and robust/block-bootstrap uncertainty; ordinary partial-F significance can be anti-conservative for autocorrelated series. Failure to reject is not evidence of absent edge. Rank all pairs if untested, omit only tested absences.
5. If enough budget, call `check` before submit; submitted first-derivative/state-only equations can look stable or fit one step and still miss dynamics. Submit runnable files before the episode deadline.
```
