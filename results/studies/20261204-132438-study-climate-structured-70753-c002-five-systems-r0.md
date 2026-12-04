# Study: climate · `20261204-132438-study-climate-structured-70753-c002-five-systems-r0`

Experiment E007 · harness agent-study 0.3.1 · model `gpt-6-luna` · 2 episodes · $0.0508 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.583 | – | 0.205 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.207 | 0.205 | 0.583 | – | The indices form a persistent coupled ENSO state. For the submitted forecast, next-month changes are estimated from a standardized-current-state degree-2 ridge model fitted to 1980–2009. Held-out evidence supports nonlin |

## Discovery trace (lab notebook)

2 observations, 5 hypotheses (1 open, 4 supported), 4 tests, 1 decisions; 138 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | months 432 from 198001 to 201512 contiguous True
nino34 units degC missing 0 range -2.08 2.61 mean 0.021 sd 0.855 acf1 0.948
wwv units 1e14 m3 missing 0 range -4.737 3.117 mean 0.16 sd 1.385 acf1 0.944
wind850 units m/s missing 0 range -3.1 2.5 mean 0.029 sd 0.993 acf1 0.7
soi units index missing 0  | inconclusive |
| H1 | 1 | hypothesis | WWV has a positive direct one-month predictive edge to Niño3.4 after conditioning on current Niño3.4, wind850, and SOI. · predicts: Adding current WWV to an OLS one-step change model for Niño3.4 reduces held-out 2010–2015 squared error by more than 0.01 of the held-out Niño change variance. | inconclusive |
| T1 | 1 | test | tests H1 with `test_wwv_nino.py`: ntrain 359 nvalidation 71 sse_without 4.17154161 sse_with 3.15766542 sst 4.59457183 incremental_r2 0.22066826 | supported |
| H2 | 1 | hypothesis | A regularized quadratic state-dependent model predicts monthly ENSO changes better than a linear VAR(1) on held-out 2010–2015. · predicts: The average held-out change R² across four variables for a quadratic ridge model (alpha 100, standardized features) exceeds the corresponding linear VAR(1) score | inconclusive |
| T2 | 1 | test | tests H2 with `test_quad.py`: linear_mean 0.15293138; quadratic_mean 0.20510708; difference 0.05217569; scores linear [0.31274,0.24294911,-0.12039471,0.17643112], quadratic [0.26746764,0.3252934,0.04926387,0.17840339] | supported |
| H3 | 1 | hypothesis | Niño3.4 has a direct one-month predictive edge to the west-Pacific 850 hPa wind index after conditioning on WWV, wind's own state, and SOI. · predicts: Adding current Niño3.4 to the linear one-step wind850 change model improves held-out 2010–2015 R² by more than 0.005. | inconclusive |
| O2 | 2 | observation | The native files were parsed and aligned by YYYYMM. nina34.anom.data and soi.data are year plus 12 monthly values with sentinel <=-90 omitted; wwv.dat uses the third anomaly column divided by 1e14; wpac850.txt uses the table after ANOMALY. 432 contiguous complete months span 198001–201512. Units: °C | inconclusive |
| H4 | 2 | hypothesis | Current WWV adds predictive information for next-month Niño3.4 change beyond current Niño3.4, wind850, and SOI, consistent with a recharge precursor. · predicts: On 2010–2015, a linear next-step ΔNiño model trained on 1980–2009 will have positive held-out incremental R² from adding WWV, conditional  | inconclusive |
| T3 | 2 | test | tests H4 with `test_wwv_edge.py`: ntrain 359 nvalidation 72 SSE_reduced 4.189001645068953 SSE_full 3.195913809654419 incremental_R2 0.2104447985912914 | supported |
| H5 | 2 | hypothesis | A standardized quadratic function of the current four-index state predicts monthly changes better out of sample than a linear VAR(1), with ridge regularization. · predicts: Using the same 1980–2009 training and 2010–2015 validation split, the standardized degree-2 model (constant, linear, squares, p | inconclusive |
| T4 | 2 | test | tests H5 with `test_quadratic.py`: ntrain 359 nvalidation 72 linear_R2 [0.322755, 0.267795, -0.126499, 0.178319] quadratic_R2 [0.266414, 0.348374, 0.049109, 0.181026] mean_linear 0.16059260874275635 mean_quadratic 0.21123077957376132 difference 0.05063817083100497 | supported |
| D1 | 2 | decision | Use a one-step state-only polynomial ridge model for submission: it improved the pre-registered chronological validation change R² over linear VAR(1), and it obeys the predict(X) interface without assuming hidden temporal context. For graph claims, include the WWV→Niño3.4 predictive edge supported b | inconclusive |

Sessions: [s01](20261204-132438-study-climate-structured-70753-c002-five-systems-r0/s01.md) · [s02](20261204-132438-study-climate-structured-70753-c002-five-systems-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes: NOAA ENSO indices

- The native-file parser worked: nina34.anom.data and soi.data are year + 12 monthly values; wwv.dat's anomaly is third column, divided by 1e14; wpac850.txt must be parsed below the ANOMALY heading, not ORIGINAL DATA. The complete 1980-2015 alignment contains 432 contiguous months.
- Series are very persistent (lag-1 autocorrelation: Niño3.4 .948, WWV .944, wind850 .700, SOI .681); zero-lag correlation is not causal evidence.
- Validation-heldout linear ablation supports WWV -> Niño3.4: adding current WWV to the linear ΔNiño model improved validation incremental R² by 0.221 (other present variables conditioned). Interpret as predictive support, not proof of direct causality.
- A standardized quadratic state model with ridge alpha=100 improved average validation change R² from .153 (linear VAR1) to .205. Target-specific scores varied substantially; wind remains difficult. Use the polynomial feature standardization from training only.
- A possible Niño3.4 -> wind850 ablation test gave incremental R² -0.108 (adding Niño worsened prediction); do not assert that edge from this evidence. This test was run but not notebook-recorded before episode end. OLS can be unstable under collinearity/regime changes.
- Continue by checking direct edges with blocked time validation / robust shrinkage rather than relying on correlations, and be cautious about the short 2010-15 validation regime. The quadratic model has no lagged increments because predict(X) is row-state-only.

## Episode 2 record (ENSO)
- Fully notebooked native-file report at `report.py`, including ranges, units, sentinels, ACF1 and cross lag correlation.
- Tested WWV -> Niño3.4 conditional predictive edge (H4): incremental held-out validation R² .21044, with reduced/full SSE 4.1890/3.1959. Supports a useful precursor association, but common ENSO dynamics may explain it.
- Tested quadratic dynamics (H5): degree-2 alpha-100 model average held-out ΔX R² .21123 vs linear .16059; difference .05064. The actual submitted model returned .2073 in harness.
- Submitted `graph.json` with only WWV -> Niño3.4; `equations.json` and `model.py` are polynomial ridge fitted to 1980–2009. Avoid claiming the pairwise polynomial terms establish graph edges.
```
