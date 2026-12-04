# Study: ev · `20261204-133503-study-ev-structured-5862-c003-five-systems-fresh-r1`

Experiment E007 · harness agent-study 0.3.2 · model `gpt-6-luna` · 2 episodes · $0.0462 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.562 | – | 0.123 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.128 | 0.123 | 0.562 | – | One-second telemetry changes are better predicted by a nonlinear degree-3 ridge model of the observed state than by a linear VAR; validation R² for changes rises from 0.0971 to 0.1281. The sparse causal account asserts c |

## Discovery trace (lab notebook)

2 observations, 7 hypotheses (3 supported, 4 refuted), 7 tests, 2 decisions; 159 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training report: 151,414 rows in 242 separate recordings (length mean 625.7 s, median 525, min 181, max 4116). All seven variables are complete. Ranges: speed 0–132.08 km/h; current −250.5–113.5 A; voltage 345.5–395.5 V; SOC 9.634–100%; ambient temperature −15.5–36 °C; heater 0–4250 W; AC 0–3100 W.  | inconclusive |
| H1 | 1 | hypothesis | Battery current at time t directly predicts the next one-second voltage change, beyond voltage's own level and SOC. · predicts: On held-out drive recordings, adding current_a to a voltage-change regression using voltage_v and soc_pct will improve voltage-change R² by more than 0.01. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Validation voltage-change R² was 0.01918 for voltage+SOC controls and 0.16883 after adding current; increment 0.14965. | supported |
| H2 | 1 | hypothesis | Vehicle speed helps predict the next current change, conditional on the other measured state variables (speed is a driver of traction demand). · predicts: Adding speed_kmh to a linear current-change model with the other six contemporaneous variables will increase validation R² by more than 0.005. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Current-delta validation R² was 0.06116 without speed and 0.06100 with speed; increment −0.000157. | refuted |
| H3 | 1 | hypothesis | Battery current at time t predicts the next SOC change, beyond the other measured state levels. · predicts: Adding current_a to a linear SOC-change model of the other six variables improves validation R² by more than 0.001. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: SOC-delta validation R² was 0.003032 without current and 0.003392 with current; increment 0.000360. | refuted |
| H4 | 1 | hypothesis | Heater electrical load predicts subsequent battery-current change beyond the other measured state levels. · predicts: Adding heater_w to a held-out current-change regression with the other six measured variables increases validation R² by more than 0.005. | inconclusive |
| T4 | 1 | test | tests H4 with `test_h4.py`: Current-delta validation R² was 0.05905 without heater and 0.06100 with heater; increment 0.001947. | refuted |
| O2 | 2 | observation | Episode 2 data report: train 151,414 rows/242 recordings (181–4116 s, median 525); validation 59,448 rows/81 recordings (186–2452 s, median 529). Units: speed km/h, current A (negative=discharge), voltage V, SOC %, ambient °C, heater/AC W, t seconds. No missing values. Train ranges: speed 0–132.08,  | inconclusive |
| H5 | 2 | hypothesis | A degree-3 polynomial ridge model of current state predicts one-second changes better than a linear VAR on unseen drives, reflecting nonlinear telemetry dynamics beyond linear dependence. · predicts: Using training-only standardized polynomial features through degree 3 with ridge alpha 100, validati | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: Validation per-variable delta R² linear=[0.39913, 0.06100, 0.21256, 0.00339, 0.00038, 0.00179, 0.00115], mean=0.09706; degree-3 ridge=[0.53331, 0.08650, 0.26444, 0.00370, 0.00066, 0.00597, 0.00179], mean=0.12805; increment=0.03100. | supported |
| H6 | 2 | hypothesis | Current is a direct predictor of one-step voltage change beyond the other observed state and load variables, consistent with battery load-induced voltage drop. · predicts: On held-out drives, adding current_a to a voltage-delta regression containing all six other contemporaneous state variables incr | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: Validation voltage-change R² without current (controls speed, voltage, SOC, ambient, heater, AC)=0.02934; adding current=0.21256; increment=0.18322. | supported |
| D1 | 2 | decision | Retain the degree-3 ridge transition predictor because its train-fitted validation gain over the linear VAR is 0.031 average delta R² and improves principally speed/current/voltage. Keep the graph sparse with current_a -> voltage_v only: this edge has strong controlled validation predictive evidence | inconclusive |
| H7 | 2 | hypothesis | Adding fourth-order interactions to the polynomial state-change model captures further smooth nonlinear dynamics and improves one-step change prediction. · predicts: A degree-4 polynomial ridge model with alpha=100 will exceed the submitted degree-3 model's validation average delta R² by more than 0 | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: Degree-3 mean delta R²=0.12805; degree-4=0.12100; increment=−0.00705. Degree-4 per target=[0.53770, 0.06199, 0.26340, −0.00061, −0.00449, 0.00111, −0.01206]. | refuted |
| D2 | 2 | decision | Do not replace submission #1 with degree four: the preregistered degree-4 model reduced validation mean delta R² by 0.00705, so degree 3 remains the better-supported complexity level. Keep the first submission (validation R² 0.1281) rather than use the second submission on an inferior candidate. | inconclusive |

Sessions: [s01](20261204-133503-study-ev-structured-5862-c003-five-systems-fresh-r1/s01.md) · [s02](20261204-133503-study-ev-structured-5862-c003-five-systems-fresh-r1/s02.md)

## The agent's notes at the end

```
Episode 2: Confirmed the data report across 242 training and 81 validation drives; all seven telemetry channels are complete and highly persistent, and transitions were constructed within recordings. Degree-3 polynomial ridge (total-degree features through 3, standardized, alpha 100) trained only on train transitions scored 0.12805 mean validation R² for changes, versus 0.09706 for an OLS linear VAR. This improvement is supported by H5 but concentrated in speed/current/voltage; tiny SOC, ambient, heater, and AC gains mean the model is primarily predictive, not a validated physical law. A degree-4 model at the same alpha scored 0.12100 (H7 refuted; worse by 0.00705), with degradation notably in other target channels. First and only submission uses degree 3 and received validation one-step R² 0.1281.

Causal evidence: H6 supported current_a -> voltage_v as a conservative edge. In validation, current increased voltage-change R² from .02934 to .21256 after controls for speed, voltage, SOC, ambient, heater, and AC (increment .18322); training fit only. This is evidence of conditional predictive direction consistent with battery loading, not proof of causality: unobserved drive demand, reciprocal electrical coupling, and autocorrelation remain possible. Keep other graph edges omitted absent stronger evidence. Submitted equations are a polynomial fit to deltas at 1 s; model.py returns X plus those changes. Next: if another opportunity exists, use grouped cross-validation by recording for regularization/degree selection; investigate interpretable direct load power/current effects using changes and stratified drive conditions, then reserve validation for a single final comparison. Keep graph claims more conservative than prediction features.
```
