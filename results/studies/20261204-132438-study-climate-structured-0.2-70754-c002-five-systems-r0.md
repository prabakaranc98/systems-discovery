# Study: climate · `20261204-132438-study-climate-structured-0.2-70754-c002-five-systems-r0`

Experiment E007 · harness agent-study 0.2.1 · model `gpt-6-luna` · 2 episodes · $0.0582 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | – | 0.209 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.206 | 0.204 | 1.000 | – | A state-only quadratic ridge model for monthly changes captures the ENSO recharge oscillator and nonlinear coupled index dynamics; causal confidence is concentrated in WWV/wind forcing Niño, Niño discharge to WWV, and at |
| 2 (chosen) | 2 | 0.241 | 0.209 | 1.000 | – | The month-to-month ENSO indices have nonlinear state-dependent dynamics. I model their change using Gaussian-kernel ridge on standardized [nino34, wwv, wind850, soi] states, trained on 1980–2009 transitions. The inferred |

## Discovery trace (lab notebook)

3 observations, 3 hypotheses (3 supported), 4 tests, 2 decisions; 149 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Inspected native NOAA files: Niño 3.4 and SOI are year-plus-12-month tables, WWV has date/volume/anomaly columns, and wpac850 contains distinct ORIGINAL DATA and ANOMALY sections. The requested complete interval is expected to be 1980–2015; transitions must be formed only between consecutive months  | inconclusive |
| H1 | 1 | hypothesis | A shrinkage-regularized quadratic function of the current four-dimensional state predicts monthly changes better than a linear VAR(1), without lag context. · predicts: A quadratic ridge change model should score above the linear model on a late blocked interval; alpha around 100 should prevent sever | inconclusive |
| T1 | 1 | test | tests H1 with `fit.py`: Parsing yielded exactly 432 contiguous complete monthly rows, Jan 1980–Dec 2015. On transitions whose starting month is 2010–2015, unregularized linear VAR change-R² averaged 0.15475; quadratic ridge (degree 2, alpha=100, training-standardized features) averaged 0.20453 (per- | supported |
| H2 | 1 | hypothesis | The ocean recharge oscillator produces reciprocal predictive coupling: warm-water volume contributes to Niño 3.4 changes, and Niño 3.4 contributes to WWV changes; wind850 also provides atmospheric forcing information for Niño. · predicts: On the 2010–2015 block, ablating all feature terms involving  | inconclusive |
| T2 | 1 | test | tests H2 with `ablate.py`: Quadratic alpha-100 full model validation R²: Niño change 0.2648, WWV change 0.3251. For Niño change, excluding WWV terms reduced R² to 0.0920; excluding wind850 reduced it to 0.2121. For WWV change, excluding Niño terms reduced R² to 0.1772. In contrast, deleting wind850/ | supported |
| D1 | 1 | decision | Use the compact stateless quadratic ridge model because it materially beats the reference VAR and degree-3 behavior overfits. Keep the full regularized quadratic predictor to retain validation performance, but make the submitted graph sparser and physically interpreted: WWV and wind anomalies force  | inconclusive |
| O2 | 1 | observation | Submitted the generated stateless quadratic model (raw-state coefficients translated from training-standardized ridge features). Evaluator validation change-R² is 0.2056, above the linear VAR reference of 0.155. Local reproduction gave 0.2045; the discrepancy is small and likely evaluator scoring/pr | inconclusive |
| O3 | 2 | observation | Native files and prior-run notes indicate 432 aligned, contiguous monthly rows from Jan 1980 through Dec 2015. Current submission artifact is a stateless quadratic ridge model of monthly changes (alpha≈100), previously scored about 0.2056 validation change-R². Physical/predictive ablations support W | inconclusive |
| H3 | 2 | hypothesis | A smooth nonlinear state-only predictor can improve on the quadratic ridge by capturing bounded ENSO feedback without overfitting. · predicts: At least one regularized kernel/spline or cubic model will improve the 2010–2015 mean change-R² over the quadratic alpha-100 baseline, while showing comparab | inconclusive |
| T3 | 2 | test | Candidate comparison on parsed NOAA indices, including RBF kernel ridge versus quadratic ridge. | supported |
| D2 | 2 | decision | Switch the submitted predictive model from quadratic ridge to a Gaussian RBF ridge on standardized current states. Width 2 and α=3 scores 0.242 locally, better than quadratic α=100 at 0.207 and supported by blocked scores 0.249 (2000–04) and 0.269 (2005–09). Keep prediction stateless because predict | inconclusive |
| T4 | 2 | test | Final generated files were imported and checked with verify.py against the parsed 2010–2015 changes. | supported |

Sessions: [s01](20261204-132438-study-climate-structured-0.2-70754-c002-five-systems-r0/s01.md) · [s02](20261204-132438-study-climate-structured-0.2-70754-c002-five-systems-r0/s02.md)

## The agent's notes at the end

```
# Notes

Episode 1 this run: exact 432-row parse confirmed; quadratic ridge alpha=100 on monthly changes submitted for mean validation R² 0.2056. WWV/wind improve Niño prediction in late-block ablations and Niño improves WWV prediction, consistent with ocean recharge/discharge. Keep causal graph sparser than fitted polynomial due proxy confounding. Avoid output-specific penalties that the playbook found overfit.
```
