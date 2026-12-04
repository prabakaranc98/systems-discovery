# Study: ev · `20261204-132701-study-ev-structured-70751-c002-five-systems-r1`

Experiment E007 · harness agent-study 0.3.1 · model `gpt-6-luna` · 2 episodes · $0.0483 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.562 | – | 0.128 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.131 | 0.128 | 0.562 | – | Battery current provides strong recording-held-out predictive information for next-second voltage change after conditioning on the other measured current states (H1), and target-specific regularized polynomial dynamics o |
| 2 | 2 | 0.131 | 0.128 | 0.562 | – | The telemetry's next-step changes are best predicted by target-specific ridge polynomial functions of the current observed state, fitted on training recordings; this generalizes better than a linear VAR on held-out drive |

## Discovery trace (lab notebook)

2 observations, 6 hypotheses (4 supported, 2 refuted), 6 tests, 2 decisions; 193 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report for train and validation. Train has 242 recordings, 151,414 rows (length min/median/max 181/525/4116); validation has 81 recordings, 59,448 rows (186/529/2452). No missing values. Units/ranges: speed_kmh km/h 0–132.08 train, current_a A −250.5–113.5, voltage_v V 345.5–395.5, soc_pct % 9. | inconclusive |
| H1 | 1 | hypothesis | Battery current at time t has a direct predictive contribution to voltage change over the next second, beyond the other measured state values. · predicts: Adding current_a(t) to a model of Δvoltage_v based on the other six contemporaneous variables improves recording-held-out R² by more than 0.01. | inconclusive |
| T1 | 1 | test | tests H1 with `test_current_voltage.py`: baseline_r2 0.02804979546109887; full_r2 0.19468437585573195; incremental_r2 0.1666345803946331 | supported |
| H2 | 1 | hypothesis | Target-specific regularized polynomial models of current telemetry states predict one-second changes better than a linear VAR(1) on unseen drives. · predicts: Using the drive-grouped polynomial specifications and regularization in playbook.md yields mean seven-target validation ΔR² exceeding the lin | inconclusive |
| T2 | 1 | test | tests H2 with `test_poly.py`: linear_r2 [0.39913, 0.061, 0.212563, 0.003392, 0.000382, 0.001789, 0.001151]; polynomial_r2 [0.537849, 0.087396, 0.272099, 0.004902, 0.001805, 0.010256, 0.004426]; mean_linear 0.09705794340094369, mean_polynomial 0.13124764879780423, improvement 0.034189705396860545 | supported |
| D1 | 1 | decision | Use the target-specific polynomial model because it beat the linear baseline by +0.0342 held-out mean ΔR². Keep the causal graph conservative: the only tested edge is current_a → voltage_v; high lagged correlations and the remaining predictive features do not by themselves establish causal edges. Eq | inconclusive |
| H3 | 1 | hypothesis | The generated deployable model.py implementation reproduces the polynomial predictor and achieves positive useful validation skill. · predicts: The model.py next-state predictions have mean per-variable validation R² for changes above 0.12. · refines H2 | inconclusive |
| T3 | 1 | test | tests H3 with `test_artifact.py`: validation_r2 [0.537849, 0.087396, 0.272099, 0.004902, 0.001805, 0.010256, 0.004426]; mean_r2 0.13124764879780443; max_abs_predicted_change 68.8989984595708 | supported |
| O2 | 2 | observation | Episode 2 data report: report.py reads train and validation without missing values, keeps recording boundaries. Train 242 recordings/151,414 rows; validation 81/59,448. Train ranges: speed 0–132.08 km/h, current −250.5–113.5 A, voltage 345.5–395.5 V, SOC 9.63415–100%, OAT −15.5–36 °C, heater 0–4250  | inconclusive |
| H4 | 2 | hypothesis | Target-wise ridge polynomial models of observed state predict one-step changes better than the linear VAR(1) baseline on held-out drives, with an average R² improvement exceeding 0.02. · predicts: The polynomial model's validation mean one-step ΔX R² exceeds the linear VAR mean by more than 0.02. | inconclusive |
| T4 | 2 | test | tests H4 with `test_poly.py`: linear_r2=[0.399130,0.061000,0.212563,0.003392,0.000382,0.001789,0.001151]; polynomial_r2=[0.537849,0.087396,0.272099,0.004902,0.001805,0.010256,0.004426]; mean linear=0.09705794; mean polynomial=0.13124765; improvement=0.03418971 | supported |
| D2 | 2 | decision | Retain the target-specific polynomial model as the predictive candidate: its train-only fit improves held-out validation mean R² over linear VAR by 0.03419, consistent with the earlier recording-group cross-validation result. Keep the causal graph deliberately sparse; prediction gains do not establi | inconclusive |
| H5 | 2 | hypothesis | For speed_kmh one-step change, degree-4 state polynomial ridge with alpha=1000 generalizes better across whole-drive folds than the current alpha=300 setting. · predicts: On deterministic five-fold whole-recording cross-validation of training data, alpha=1000 raises pooled speed Δ R² by more than 0. | inconclusive |
| T5 | 2 | test | tests H5 with `cv_speed.py`: pooled speed ΔR² alpha=300: 0.56380637; alpha=1000: 0.55914683; difference 1000−300 = −0.00465954 | refuted |
| H6 | 2 | hypothesis | Reducing speed target ridge penalty from 300 to 100 improves whole-recording cross-validated one-step speed prediction. · predicts: Pooled five-fold speed Δ R² improves by >0.002 for alpha=100 versus 300. · refines H2 | inconclusive |
| T6 | 2 | test | tests H6 with `cv_speed_100.py`: pooled speed ΔR² alpha=300: 0.56380637; alpha=100: 0.56453221; difference 100−300 = 0.00072583 | refuted |

Sessions: [s01](20261204-132701-study-ev-structured-70751-c002-five-systems-r1/s01.md) · [s02](20261204-132701-study-ev-structured-70751-c002-five-systems-r1/s02.md)

## The agent's notes at the end

```
# Notes
```
