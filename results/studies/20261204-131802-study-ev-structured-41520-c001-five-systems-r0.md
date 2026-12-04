# Study: ev · `20261204-131802-study-ev-structured-41520-c001-five-systems-r0`

Experiment E007 · harness agent-study 0.3 · model `gpt-6-luna` · 2 episodes · $0.0565 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.562 | – | 0.127 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | – | – | – | – | A recording-group held-out test supports target-specific polynomial ridge dynamics over linear VAR for one-step prediction (H1). A separate conditioned whole-drive test finds a substantial predictive contribution from ba |
| 2 (chosen) | 2 | 0.132 | 0.127 | 0.562 | – | Drive-level predictive dynamics are nonlinear: targetwise regularized polynomial models for next-state changes outperform a linear VAR on whole-recording cross-validation. For causal interpretation, the most defensible o |

## Discovery trace (lab notebook)

2 observations, 7 hypotheses (5 supported, 1 refuted, 1 inconclusive), 7 tests, 2 decisions; 193 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 242 recordings/151,414 rows; validation 81 recordings (report script output gives rows and summaries). No missing values. Variables and units are speed_kmh (km/h), current_a (A, negative discharge), voltage_v (V), soc_pct (%), oat_c (°C), heater_w (W), ac_w (W). Training ranges: speed 0–13 | inconclusive |
| H1 | 1 | hypothesis | A target-specific nonlinear polynomial ridge model of current state predicts one-step changes better than a pooled linear VAR(1) on unseen drives. · predicts: Across five recording-group folds within training, the mean of seven held-out per-variable change R² scores is at least 0.01 higher for targe | inconclusive |
| T1 | 1 | test | tests H1 with `cvtest.py`: poly_r2=[0.560852, 0.083049, 0.265168, 0.003701, -0.001128, -0.013574, -0.001446]; linear_r2=[0.407298, 0.059874, 0.19602, 0.002684, -0.000050, 0.001004, 0.001022]; mean_poly=0.12808895645127757; mean_linear=0.09540723944385175; difference=0.03268171700742582 | supported |
| H2 | 1 | hypothesis | Battery current causally influences SOC change: with the convention that negative current is discharge, larger (more positive) current predicts a more positive SOC change, so current_a -> soc_pct is present. · predicts: Adding current_a to a state-conditioned linear model yields positive held-out in | inconclusive |
| T2 | 1 | test | tests H2 with `test_current_soc.py`: r2_without_current=0.0024508370447744454; r2_with_current=0.002683661179431085; increment=0.00023282413465663954; mean_current_slope_pct_per_A=-5.9209617666993204e-05 | inconclusive |
| H3 | 1 | hypothesis | Battery current directly affects terminal voltage on the next sample (current_a -> voltage_v), with load/discharge current associated with voltage sag. · predicts: Conditioning on the other observed state variables, adding current improves held-out Δvoltage R² by more than 0.01 across whole-drive fo | inconclusive |
| T3 | 1 | test | tests H3 with `test_current_voltage.py`: r2_without_current=0.028157465941667348; r2_with_current=0.1960199549650531; increment=0.16786248902338574; mean_current_slope_V_per_A=0.025239131924655905 | supported |
| H4 | 1 | hypothesis | Vehicle speed is a driver of subsequent battery-current change (speed_kmh -> current_a), reflecting changing traction demand. · predicts: Adding speed to a linear state-conditioned Δcurrent model gives held-out incremental R² greater than 0.01 across recording-group folds. | inconclusive |
| T4 | 1 | test | tests H4 with `test_speed_current.py`: r2_without_speed=0.05924722156996787; r2_with_speed=0.0598738371143791; increment=0.0006266155444112353; mean_speed_slope_A_per_kmh=0.013659066336018145 | refuted |
| D1 | 1 | decision | Use recording-group validated targetwise polynomial ridge for one-step prediction because it exceeded linear VAR by 0.03268 mean change-R². Keep the causal graph sparse: current -> voltage has strong conditional predictive support; current -> SOC remains unresolved (tiny signal with opposite expecte | inconclusive |
| O2 | 2 | observation | Train: 242 recordings, 151,414 rows; validation: 81 recordings, 49,? rows (lengths and exact counts in report output). No missing values. Variables and units are speed_kmh (km/h), current_a (A, negative=discharge), voltage_v (V), soc_pct (%), oat_c (°C), heater_w (W), ac_w (W). Train ranges: speed 0 | inconclusive |
| H5 | 2 | hypothesis | Past battery current contains reproducible information about the next voltage change beyond the other recorded state variables; this is a predictive edge consistent with the battery's internal-resistance response. · predicts: Adding current to a linear next-Δvoltage model improves whole-recording he | inconclusive |
| H6 | 2 | hypothesis | Targetwise nonlinear polynomial ridge dynamics generalize better to unseen drives than a linear VAR(1), especially for the strongly nonlinear speed/current/voltage transitions. · predicts: Five-fold drive-group held-out average Δ-state R² of preconfigured targetwise polynomial ridge exceeds linear V | inconclusive |
| T5 | 2 | test | tests H5 with `test_current_voltage.py`: r2_without_current=0.028157465941667348; r2_with_current=0.1960199549650531; increment=0.16786248902338574; mean_current_slope_V_per_A=0.025239131924655905 | supported |
| T6 | 2 | test | tests H6 with `cvtest.py`: poly_r2=[0.560852,0.083049,0.265168,0.003701,-0.001128,-0.013574,-0.001446]; linear_r2=[0.407298,0.059874,0.19602,0.002684,-0.00005,0.001004,0.001022]; mean_poly=0.12808895645127757; mean_linear=0.09540723944385175; difference=0.03268171700742582 | supported |
| D2 | 2 | decision | Retain the targetwise standardized polynomial-ridge predictor already generated from all training transitions: drive-group CV supports an average +0.03268 change-R² advantage over linear VAR, with most improvement on speed/current/voltage. Keep the causal graph deliberately sparse with only current_ | inconclusive |
| H7 | 2 | hypothesis | Using linear state dependence instead of the high-degree polynomial model for OAT, heater and AC dynamics improves recording-held-out mean change-R², because these slowly varying accessory/climate targets show little nonlinear predictive signal and polynomial overfit. · predicts: A hybrid retaining  | inconclusive |
| T7 | 2 | test | tests H7 with `test_hybrid_cv.py`: poly_r2=[0.5608524312239122,0.08304936671173391,0.26516783670086974,0.0037009131400635997,-0.0011283394620653642,-0.013573521455197746,-0.0014459917003732947]; hybrid_r2=[0.5608524312239122,0.08304936671173391,0.26516783670086974,0.0037009131400635997,-0.0000499875 | supported |

Sessions: [s01](20261204-131802-study-ev-structured-41520-c001-five-systems-r0/s01.md) · [s02](20261204-131802-study-ev-structured-41520-c001-five-systems-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes (EV telemetry)

- Data: 242 training drives / 151,414 rows and 81 validation drives, no missing values; construct transitions only within a recording. All series have very high autocorrelation (lag-1 from 0.914 for current to nearly 1 for SOC/OAT), so lagged correlations alone are weak causal evidence.
- Tested targetwise standardized polynomial ridge using whole-recording folds. It beats linear VAR by mean held-out change-R² 0.03268 (0.12809 vs 0.09541), principally speed/current/voltage. Use the targetwise settings in playbook. Full-training fit matched the prior best validation score: per-target R² [0.53785, 0.08740, 0.27453, 0.00490, 0.00180, 0.01026, 0.00443], mean 0.13159.
- Conditional test current -> voltage: adding current raised held-out Δvoltage R² from .02816 to .19602 (increment .16786), partial slope +.02524 V/A. This supports a predictive edge consistent with battery electrical response but is not intervention-level causal identification. Sparse graph has current_a -> voltage_v only.
- Current -> SOC was inconclusive: incremental held-out ΔSOC R² only .000233, partial slope −5.92e-5 pct/A (opposite the simple physical expectation), perhaps due to SOC quantization/estimation and collinearity. Do not claim this edge from this test.
- Speed -> current failed its preregistered threshold: ΔR² increment .000627 (< .01), though slope was positive. This does not negate physical traction demand; measured speed alone does not identify it after conditioning.
- `fit_artifacts.py` generates `model.py` and expanded `equations.json`; full model uses stable standardized polynomial features in inference. Do not threshold/prune tiny raw equation coefficients. Important operational gotcha: submit requires `graph.json` as well as equations/model; the first submission attempt failed only because graph.json was missing. One submission may remain; submit all three files.

## Next attempt
Try a restrained grouped holdout comparison of additive splines / locally linear models for speed and voltage, the dominant outputs. Keep identical whole-drive folds and compare against the current poly model. For causal structure, test load/thermal-control associations only if a credible quasi-intervention or robust conditional test can be designed; avoid promoting cross-correlation or weak tiny score gains to graph edges. Always create/check all three submission files before submit.
```
