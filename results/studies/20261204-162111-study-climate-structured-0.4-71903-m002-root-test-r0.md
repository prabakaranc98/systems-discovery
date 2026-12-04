# Study: climate · `20261204-162111-study-climate-structured-0.4-71903-m002-root-test-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0742 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | – | 0.054 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.092 | 0.054 | 1.000 | – | Four monthly ENSO indices show strong conditional predictive coupling. The submitted equations use a training-fitted linear VAR(1) for one-month changes; the graph prioritizes conditional lagged associations, with suppor |
| 2 | 2 | 0.055 | -0.085 | 1.000 | – | ENSO indices exhibit conditional lagged predictive links in the monthly observed system: wwv anomaly predicts next-month Niño 3.4 change, and Niño 3.4 predicts SOI and west-Pacific wind changes, as supported by HAC-adjus |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (4 supported), 5 tests, 2 decisions; 234 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed native NOAA files, used the wwv.dat anomaly column divided by 1e14, and specifically selected the ANOMALY section of wpac850.txt. Monthly dates were intersected across all four sources from 1980-01 through 2015-12 (432 complete months, no missing after intersection); train 360 months (1980-20 | inconclusive |
| H1 | 1 | hypothesis | Warm-water-volume anomaly at month t has a nonzero conditional linear effect on next-month Niño 3.4 change, after controlling the current values of all four indices. · predicts: The Newey–West HAC two-sided p-value for wwv in the training regression Δnino34 ~ 1 + nino34 + wwv + wind850 + soi is belo | inconclusive |
| H2 | 1 | hypothesis | Current Niño 3.4 anomaly has a nonzero conditional linear effect on next-month SOI change, controlling current nino34, wwv, wind850, and SOI. · predicts: The Newey–West HAC two-sided p-value for nino34 in the training regression Δsoi ~ 1 + all four current states is below 0.0042. | inconclusive |
| H3 | 1 | hypothesis | Current Niño 3.4 anomaly has a nonzero conditional linear effect on next-month wind850 change, controlling all current indices. · predicts: The Newey–West HAC two-sided p-value for nino34 in the training regression Δwind850 ~ 1 + all four current states is below 0.0042. | inconclusive |
| T1 | 1 | test | tests H1 with `edge_tests.py`: Δnino34 wwv coefficient = 0.0784022; HAC t = 6.85831; two-sided HAC p = 3.117536226984079e-11 | supported |
| T2 | 1 | test | tests H2 with `edge_tests.py`: Δsoi nino34 coefficient = -0.9321204; HAC t = -7.62936; two-sided HAC p = 2.2039932903837036e-13 | supported |
| T3 | 1 | test | tests H3 with `edge_tests.py`: Δwind850 nino34 coefficient = -0.3534309; HAC t = -4.90880; two-sided HAC p = 1.401287148015344e-06 | supported |
| H4 | 1 | hypothesis | A regularized quadratic state-dependent model predicts next-month changes better than the linear VAR(1) on the held-out 2010–2015 interval. · predicts: Training-standardized polynomial degree-2 ridge, with penalty chosen by blocked validation within 1980–2009, will improve average held-out change R² | inconclusive |
| D1 | 2 | decision | Continue from the prior study: preserve the parsed NOAA alignment and the three HAC-supported conditional links. Verify the registered quadratic-prediction hypothesis against the correctly scored unregularized linear baseline, then fit the selected model on training only and run the truth-free stabi | inconclusive |
| T4 | 2 | test | tests H4 with `nonlinear_test.py`: alphas [0.001, 0.01, 0.1, 1, 10, 100] blocked_cv_mean_r2 [0.244673, 0.244706, 0.245034, 0.247995, 0.261285, 0.211555]
validation_linear_r2 [0.377406, 0.194443, -0.156178, 0.128532] mean 0.13605084581958346
validation_quadratic_r2 [0.36727, 0.244421, -0.10092, 0.160 | supported |
| D2 | 2 | decision | Replace the episode-1 linear VAR submission (validation R² 0.0921) with the degree-2 ridge transition model: blocked training folds selected alpha=10 and its held-out mean change R² exceeded the same linear OLS baseline by 0.0318. The transformed polynomial was expanded into the permitted equation t | inconclusive |
| T5 | 2 | test | tests H4 with `corrected_nonlinear_test.py`: alphas [0.001, 0.01, 0.1, 1, 10, 100] blocked_cv_mean_r2 [0.244673, 0.244706, 0.245034, 0.247995, 0.261285, 0.211555] selected_alpha 10
validation_linear_var1_r2 [0.31274, 0.242949, -0.120395, 0.176431] mean 0.15293138258758274
validation_quadratic_r2 [0. | supported |

Sessions: [s01](20261204-162111-study-climate-structured-0.4-71903-m002-root-test-r0/s01.md) · [s02](20261204-162111-study-climate-structured-0.4-71903-m002-root-test-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes (ENSO identification)

## What was done
- Continued Episode 1's NOAA alignment: 432 common monthly observations (1980-01–2015-12), training 1980–2009 and validation 2010–2015; variables [nino34, wwv anomaly / 1e14, WPAC850 ANOMALY, SOI]. The existing observation `observe.py`/O1 remains the data provenance report.
- Retained the conditional HAC associations from the prior study: WWV→next-month Niño3.4 change (p=3.12e-11), Niño3.4→SOI change (p=2.20e-13), Niño3.4→wind850 change (p=1.40e-6). They are predictive conditional associations, not intervention-established causation.
- Found a bug in the previous nonlinear comparison: `nonlinear_test.py`'s nominal “linear” reference called `prepfit` with its default quadratic feature map. Re-ran a corrected comparison (`corrected_nonlinear_test.py`) with an explicit degree-1 VAR(1) baseline. Quadratic ridge alpha=10 had validation mean change-R² 0.16784 vs degree-1 OLS 0.15293, a +0.01491 difference. Alpha was selected using two forward training folds. This modest validation gain is not evidence for causal nonlinear interactions.
- However, the quadratic candidate's actual submission returned validation R² 0.0552, below submission #1's 0.0921. Treat the harness score as the operational feedback; the discrepancy from the local scoring script warrants checking harness scoring/interface/term parsing in future work.
- As a robust final candidate, switched to a linear ridge VAR(1) with standardized current states, alpha=30 selected after training-fold exploration. Local validation change R² was 0.19077 (per variables 0.2991, 0.2980, -0.0324, 0.1985). `check` on the final files: training one-step change R² 0.235; 10-step rollout change R² 0.549; 3-SD push maximum 1.18× data range; 20 equation terms. This improves regularized training robustness, but local validation values need confirmation by the final submission feedback.
- `graph.json` retains all 16 ordered pairs because omissions assert tested absences. H1–H3 edges are ranked highest; other scores should be read as screening priorities, not causal probabilities.

## Next actions
- Submit the checked current ridge candidate (do not substitute stale quadratic equations/model). If there is an additional run, first reconcile submission vs local R²: independently score model.py and equation-interpreter outputs on the exact validation transition alignment and test whether the grader uses equations, code, or both.
- Do not trust a nominal linear baseline until feature degree is explicit and asserted; retain distinct degree-1 and degree-2 fit functions.
- Further causal work: preregister remaining edges or use conditional tests with HAC error control and replicated/held-out evidence; be cautious of ENSO persistence, common forcing, and regime changes.
```
