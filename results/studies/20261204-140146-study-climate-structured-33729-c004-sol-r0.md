# Study: climate · `20261204-140146-study-climate-structured-33729-c004-sol-r0`

Experiment E009 · harness agent-study 0.3.2 · model `gpt-6-sol` · 2 episodes · $0.8731 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.917 | – | 0.287 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.155 | 0.212 | 1.000 | – | Four-index coupled linear one-month ENSO drift with bidirectional Niño–WWV recharge, and Niño-to-atmosphere feedback, fitted on the 1980–2009 train period. |
| 2 (chosen) | 2 | 0.240 | 0.287 | 0.917 | – | Linear coupled monthly ENSO drift with ten-year half-life recency weighting and ridge stabilization; bidirectional tropical temperature / warm-water feedback, atmospheric response to nino, and wind influence on WWV. Edge |

## Discovery trace (lab notebook)

2 observations, 8 hypotheses (6 supported, 2 refuted), 8 tests, 1 decisions; 126 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Native yearly matrices Niño/SOI, anomaly section of wind (not the normalized section), and dated WWV anomaly /1e14 aligned without missing months for 1980–2015. Data report includes units, ranges, acf, lagged correlations. | inconclusive |
| H1 | 1 | hypothesis | Coupled instantaneous state variables forecast month-ahead changes better than independent autoregressions; warm water and trade winds impart predictability beyond each variable's persistence. · predicts: Full coupled linear transition exceeds diagonal-only linear transition on 2005–2009 held-out mo | inconclusive |
| T1 | 1 | test | tests H1 with `test_linear.py`: full False mean 0.09119; full True mean 0.28756; difference 0.196371 (component scores printed by script). | supported |
| H2 | 1 | hypothesis | The ENSO monthly drift contains useful nonlinear interactions beyond a coupled linear VAR, captured by a regularized quadratic state model. · predicts: A degree-two ridge regression on the 1980–2004 states will improve held-out 2005–2009 mean change R² relative to unregularized full linear. | inconclusive |
| T2 | 1 | test | tests H2 with `test_nonlinear.py`: linear mean 0.287557, quadratic alpha10 mean 0.266579; difference -0.020978. Exploratory cubic alpha10 mean 0.29755 but unstable component changes. | refuted |
| D1 | 1 | decision | Quadratic nonlinearities worsened holdout performance; prefer a compact physically interpretable linear drift, then test individual directional recharge–discharge edges using out-of-sample ablations across multiple forward chronological folds. | inconclusive |
| H3 | 1 | hypothesis | Niño 3.4 and equatorial warm water volume exert bidirectional predictive influence at a one-month time step after accounting for concurrent winds and SOI. · predicts: Removing either nino34→wwv or wwv→nino34 reduces average forward-chaining out-of-sample change R² in the affected equation. · refines | inconclusive |
| T3 | 1 | test | tests H3 with `ablation.py`: Conditional ablation fold-mean nino34->wwv 0.27952; wwv->nino34 0.21163; minimum 0.211629. Fold-level 4x4 scores printed. | supported |
| H4 | 1 | hypothesis | Niño temperature anomalies lead subsequent changes in both the trade-wind and Southern Oscillation atmospheric indices conditional on the other measured indices. · predicts: Ablating nino34 from either atmospheric-index equation will degrade forward-chaining out-of-sample prediction. · refines H1 | inconclusive |
| T4 | 1 | test | tests H4 with `test_atmosphere.py`: mean fold ablation gains nino34->wind850 0.06216 and nino34->soi 0.16241; minimum 0.062156. | supported |
| O2 | 2 | observation | Re-read native source layouts and aligned 1980–2015 data; anomaly units explicitly checked. 432 complete monthly states, training 1980–2009, 359 transitions. Niño °C, WWV anomaly /1e14, wind anomaly m/s, SOI index. Strong autocorrelation and cross-lags; see script output. | inconclusive |
| H5 | 2 | hypothesis | A cubically saturating ENSO response improves out-of-time monthly change prediction over linear VAR(1). · predicts: Full degree-3 polynomial ridge drift (penalty 10 on standardized features) improves mean change R² over unregularized linear VAR on 3 expanding historical folds. · refines H2 | inconclusive |
| T5 | 2 | test | tests H5 with `test_cubic.py`: Three-fold mean linear change R² 0.28621; cubic ridge10 0.12490; improvement -0.161317. First fold cubic sharply degrades WWV and SOI. | refuted |
| H6 | 2 | hypothesis | Small ridge regularization stabilizes the full linear coupled ENSO drift across historical decades. · predicts: Penalty 10 on standardized linear predictors beats unpenalized VAR by >0.002 average change R² on expanding historical folds. · refines H1 | inconclusive |
| T6 | 2 | test | tests H6 with `test_ridge.py`: OLS forward-fold change R² [0.336576,0.234506,0.287557]; ridge10 [0.341204,0.235413,0.290385], improvement 0.002788. | supported |
| H7 | 2 | hypothesis | ENSO coupling parameters drift over decades; recency-weighted VAR estimation improves future prediction compared with full-history ridge10. · predicts: Exponentially downweight older samples by half every 120 months, relative to the linear ridge10 model, improves three-fold mean held-out change R². | inconclusive |
| T7 | 2 | test | tests H7 with `test_recency.py`: Uniform ridge fold R² [0.341204,0.235413,0.290385]; exponential recency fold R² [0.332938,0.248015,0.322169]; mean improvement 0.01204. | supported |
| H8 | 2 | hypothesis | Trade-wind anomaly is a predictive precursor to WWV change after conditioning on Niño34, SOI and WWV. · predicts: Dropping wind850 from WWV's monthly equation worsens forward-fold mean change R² by more than 0.03. · refines H3 | inconclusive |
| T8 | 2 | test | tests H8 with `test_windwwv.py`: Wind850->WWV OLS conditional ablation gains by chronological fold [0.100070,-0.006040,0.052045], average 0.048692. | supported |

Sessions: [s01](20261204-140146-study-climate-structured-33729-c004-sol-r0/s01.md) · [s02](20261204-140146-study-climate-structured-33729-c004-sol-r0/s02.md)

## The agent's notes at the end

```
Episode 1: See report.py, ablation.py, test_nonlinear.py and build.py. Baseline VAR(1) equation files in workspace, submitted validation R²=0.1550. In episode 2, seek genuine multi-fold improvements from shrinkage or selected nonlinear terms; do not fit on validation. Wind ANOMALY block is lines 42:84; WWV anomaly /1e14. Supported lab hypotheses H1, H3, H4; H2 refuted. Distinguish predictive from interventional causality. See playbook.md for strategy and findings.
Episode 2 submitted recency-weighted ridge10 linear dynamics (half-life 120 months): validation 0.2403; graph five supported cross-edges. Scripts test_cubic.py, test_ridge.py, test_recency.py, test_windwwv.py and build_recency.py. Full cubic fails historical chronological folds; wind->WWV ablation mostly positive. Data original layouts in report.py.
```
