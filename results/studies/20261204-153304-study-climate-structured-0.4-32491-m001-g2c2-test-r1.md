# Study: climate · `20261204-153304-study-climate-structured-0.4-32491-m001-g2c2-test-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0687 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.944 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.092 | 0.054 | 0.944 | – | A stable, one-step linear VAR(1) on monthly changes is a parsimonious predictive model for these four ENSO indices. Conditional predictive evidence supports WWV→Niño 3.4, Niño 3.4→wind850, and Niño 3.4→SOI. The system is |
| 2 (chosen) | 2 | 0.095 | 0.011 | 0.944 | – | A four-state monthly linear change model captures a strongly coupled ENSO system: conditional training regressions support WWV→Niño 3.4, Niño 3.4→wind850, and Niño 3.4→SOI predictive links (H2, H4, H5), while training-on |
| 3 | 2 | 0.029 | -0.078 | 0.944 | – | The system has predictive coupling among the measured indices, with conditional support for WWV→Niño 3.4, Niño 3.4→wind850, and Niño 3.4→SOI (H2, H4, H5). A recency-weighted full-state linear change model is preferred ba |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (5 supported, 3 refuted), 8 tests, 2 decisions; 215 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed the native NOAA files and intersected all four indices monthly from Jan 1980 through Dec 2015 (432 rows, complete). nino34 and SOI annual Jan–Dec tables; WWV YYYYMM column 3 is anomaly and divided by 1e14; wpac850 has ORIGINAL and ANOMALY blocks, and the ANOMALY section was used. Ranges (nino | inconclusive |
| H1 | 1 | hypothesis | The four-index monthly system has at least one cross-variable one-month predictive influence after conditioning on the complete current state (not merely self-persistence). · predicts: A joint nested linear regression of next-month changes, full-state predictors vs own-state-only predictors, has sig | inconclusive |
| H2 | 1 | hypothesis | WWV anomaly at month t has a direct one-month predictive effect on Niño 3.4 change, conditional on current Niño 3.4, wind850 and SOI. · predicts: The coefficient of current WWV in the Niño 3.4 change regression is nonzero after conditioning on all other current indices. · refines H1 | inconclusive |
| H3 | 1 | hypothesis | Wind850 at month t has a direct one-month predictive effect on Niño 3.4 change, conditional on the other three current indices. · predicts: The coefficient of current wind850 in the Niño 3.4 change regression is nonzero after conditioning on all other indices. · refines H1 | inconclusive |
| H4 | 1 | hypothesis | Niño 3.4 at month t has a direct one-month predictive effect on wind850 change, conditional on current wind850, WWV and SOI. · predicts: The coefficient of current nino34 in the wind850 change regression is nonzero conditional on all other indices. · refines H1 | inconclusive |
| H5 | 1 | hypothesis | Niño 3.4 at month t has a direct one-month predictive effect on SOI change, conditional on current SOI, WWV and wind850. · predicts: The coefficient of current nino34 in the SOI change regression is nonzero after conditioning on the other indices. · refines H1 | inconclusive |
| T1 | 1 | test | tests H1 with `edge_tests.py`: global_F=32.10949, df=(12,1416), p=6.8884e-66 | supported |
| T2 | 1 | test | tests H2 with `edge_tests.py`: wwv->nino34 F=68.487356, p=2.6344507e-15, beta=0.078402 | supported |
| T3 | 1 | test | tests H3 with `edge_tests.py`: wind850->nino34 F=8.311398, p=0.004180376, beta=-0.054418 | refuted |
| T4 | 1 | test | tests H4 with `edge_tests.py`: nino34->wind850 F=29.956411, p=8.3814569e-08, beta=-0.353431 | supported |
| T5 | 1 | test | tests H5 with `edge_tests.py`: nino34->soi F=85.893284, p=1.8968576e-18, beta=-0.932120 | supported |
| D1 | 1 | decision | The screening indicates strong conditional predictive links from WWV to Niño 3.4 and from Niño 3.4 to wind850 and SOI, while the tested wind850→Niño link narrowly misses a stringent multiplicity-adjusted threshold. Because conventional tests may overstate certainty under serial dependence, I will tr | inconclusive |
| H6 | 1 | hypothesis | Adding quadratic interactions to the one-month linear state equation improves out-of-sample prediction of changes over the linear VAR form. · predicts: Across expanding-window temporal folds within 1980-2009, the best ridge-regularized quadratic basis increases mean per-variable change R² by more th | inconclusive |
| T6 | 1 | test | tests H6 with `model_cv.py`: linear_mean=0.23808558, quadratic_mean=0.23618940, difference=-0.00189618; inner ridge choices: 10, 10, 1 | refuted |
| H7 | 2 | hypothesis | A mildly regularized linear state-change model predicts held-out training-period ENSO changes better than the unregularized VAR(1). · predicts: Across expanding temporal folds, ridge VAR with standardized current states and penalty alpha=1 improves pooled per-variable change R² by more than 0.02 ove | inconclusive |
| T7 | 2 | test | tests H7 with `ridge_cv.py`: OLS pooled mean R2=0.267047349; ridge alpha=1 pooled mean R2=0.267301395; difference=0.000254046. | refuted |
| H8 | 2 | hypothesis | Recency-weighting training transitions with a five-year exponential half-life improves one-step change prediction across temporal holdouts relative to uniform OLS. · predicts: Five-year half-life weighted linear VAR increases pooled equal-variable R² by more than 0.02 across the predefined expanding | inconclusive |
| T8 | 2 | test | tests H8 with `recency_cv.py`: Uniform OLS pooled mean R2=0.267047349; 60-month half-life weighted OLS=0.302993150; difference=0.035945801. | supported |
| D2 | 2 | decision | The first submission's ordinary VAR scored below the supplied reference, and the training-only blocked comparison found a material benefit from predeclared five-year recency weighting. I will fit the same full-state linear change equations with this weighting, keep the previously refuted quadratic m | inconclusive |

Sessions: [s01](20261204-153304-study-climate-structured-0.4-32491-m001-g2c2-test-r1/s01.md) · [s02](20261204-153304-study-climate-structured-0.4-32491-m001-g2c2-test-r1/s02.md)

## The agent's notes at the end

```
lations reported around .95 for nino34 and WWV, .70 for wind850, .68 for SOI). Do not treat consecutive monthly rows as independent.

## Episode-2 conclusions and tests
- Conditional one-step change regressions found cross-variable predictive coupling: global joint cross-lag test H1 p=6.89e-66. Bonferroni-screened links supported: WWV→nino34 (H2 p=2.63e-15), nino34→wind850 (H4 p=8.38e-8), nino34→SOI (H5 p=1.90e-18). They are predictive conditional associations, not identified physical causal effects; shared climate forcing, index overlap, and serial dependence remain concerns.
- Wind850→nino34 narrowly failed the pre-set Bonferroni criterion (H3 p=.004180 vs .004167). The conditional screening script also found very strong nino34→WWV and wind850→WWV signals; WWV→wind850 was weaker but nominally significant. Evidence for the remaining off-diagonal edges was weak. Graph scores retain every ordered cross-pair and are rankings, not proof of edge presence/absence.
- Quadratic terms did not beat a linear VAR in the episode-1 blocked comparison (H6 difference -0.00190). Mild ridge (alpha=1, standardized predictors) provided essentially no blocked-CV improvement over OLS (H7 +0.00025).
- Pre-registered five-year exponential recency weighting improved pooled blocked-fold training R² from .26705 to .30299 (H8, +.03595), across test blocks 2000–02, 2003–05, 2006–09. However this did NOT translate to validation: episode-2 submission with a 60-month-half-life weighted VAR scored only .0947 versus the provided VAR(1) reference .155.
- A training-CV grid selected 36-month half-life with pooled fold R²=.30631 (24 months .30288, 60 months .30299, 120 months .29123, uniform .26705). This modest within-training improvement was misleading: the 36-month model's training-only one-step check was negative (-.043), and its validation submission scored .0286. Do not optimize a few temporally correlated folds and trust them as representative of a different ENSO regime.
- Earlier episode-1 unweighted VAR submission scored .0921. Thus neither recency weighting nor finer half-life tuning improved validation meaningfully; 36 months greatly degraded it. The discrepancy from the stated .155 reference is unresolved and may reflect validation regime sensitivity or protocol/model differences.

## Files and final state
- `report.py` reproduces parsing and observation report; `edge_tests.py` runs joint and 12 conditional screens; `model_cv.py`, `ridge_cv.py`, `recency_cv.py`, `tune_half_life.py` contain model comparisons. Current `model.py` and `equations.json` are the 36-month weighted model, but the best observed validation among this study's submissions was the earlier 60-month weighted version (.0947); the episode-1 uniform VAR got .0921.
- The current graph ranks all 12 cross-pairs; most edges without direct supported hypotheses remain provisional. Current equation estimates are a linear first-order approximation only, with no established nonlinear or mechanistic interpretation.
```
