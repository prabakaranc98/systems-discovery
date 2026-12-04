# Study: ev · `20261204-153313-study-ev-structured-0.4-32490-m001-g2c2-test-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0478 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | – | 0.118 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | – | – | – | – | The supported result (H2) is that a regularized quadratic model of the contemporaneous seven-variable state predicts next-second changes on entirely held-out drives, especially speed, voltage, and current. The submitted  |
| 2 (chosen) | 2 | 0.119 | 0.118 | 1.000 | – | A standardized quadratic ridge map from present telemetry to next one-second changes captures repeatable predictive structure across heldout drives (H2, replicated by H4). The voltage_v → current_a pair has conditional p |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (1 open, 3 supported, 2 refuted), 5 tests, 2 decisions; 173 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training report: 151,414 rows across 242 separate recordings (length 181–4,116 s), 7 variables, no missing values. Units are as brief. Ranges: speed 0–132.08 km/h; current −250.5–113.5 A; voltage 345.5–395.5 V; SOC 9.634–100%; OAT −15.5–36°C; heater 0–4,250 W; AC 0–3,100 W. Lag-1 autocorrelations ar | inconclusive |
| H1 | 1 | hypothesis | Any apparent state-to-next-change predictability fails to generalize to entirely held-out drive recordings; temporal persistence and drive-specific patterns account for it. · predicts: A held-out-drive degree-2 model's average change R² will not exceed 0.01. | inconclusive |
| H2 | 1 | hypothesis | The current seven-variable state contains reproducible information about the next one-second changes beyond persistence, across held-out drives. · predicts: A degree-2 regularized state-to-change model will yield positive average change R² on held-out recordings; the group-bootstrap 5th percentile e | inconclusive |
| T1 | 1 | test | tests H2 with `test_predict.py`: Held-out recordings=48; mean change R²=0.12395423328657477; bootstrap q05=0.11743064971910949; STATISTIC 0.11743064971910949 | supported |
| H3 | 1 | hypothesis | Speed provides incremental one-step predictive information for current changes after conditioning on the rest of the telemetry state; this is a candidate speed_kmh → current_a edge. · predicts: On unseen drives, including speed-related terms improves current-change R² by more than 0.001; a grouped-d | inconclusive |
| T2 | 1 | test | tests H3 with `test_edge.py`: 48 heldout recordings; current-change R² improvement full vs no-speed = 0.00182770508545; paired bootstrap q05 = 0.00032328482609782775. | refuted |
| D1 | 2 | decision | Use this episode to audit the inherited model, replicate its grouped-recording predictive result, and test a small number of high-priority conditional edges. The prior polynomial model is stable at one step but has 252 equation terms and no validation feedback yet; graph scores remain screening rank | inconclusive |
| H4 | 2 | hypothesis | The inherited nonlinear state-to-next-change predictability replicates on a separately selected set of whole training recordings, rather than depending on the original holdout partition. · predicts: For a new seeded 20% grouped-recording holdout, the 5th percentile of the recording-bootstrap mean ac | inconclusive |
| T3 | 2 | test | tests H4 with `test_replicate.py`: On 48 newly selected heldout recordings: mean change R² = 0.11451366889236714; grouped-record bootstrap q05 = 0.10650812359609849 (speed 0.52794, current 0.06545, voltage 0.19707, SOC 0.01218, OAT -0.00061, heater 0.00316, AC -0.00359). | supported |
| H5 | 2 | hypothesis | Prior voltage adds reproducible conditional predictive information for the next change in battery current after conditioning on all other recorded variables (candidate voltage_v → current_a link). · predicts: On a new grouped training-recording holdout, removing voltage main and interaction terms fr | inconclusive |
| T4 | 2 | test | tests H5 with `test_voltage_current.py`: Across 48 heldout recordings, full-minus-no-voltage current-change R² improvement = 0.0119235679758; paired recording-bootstrap q05 = 0.0043330241489030544. | supported |
| H6 | 2 | hypothesis | Prior battery current adds conditional predictive information for the next voltage change after conditioning on the remaining telemetry (candidate current_a → voltage_v link), a direction competing with the predictive voltage_v → current_a link tested in H5. · predicts: On the same new grouped train | inconclusive |
| T5 | 2 | test | tests H6 with `test_current_voltage.py`: Across 48 heldout recordings, full-minus-no-current voltage-change R² improvement = -0.0170501772745; paired recording-bootstrap q05 = -0.020295420159621446. | refuted |
| D2 | 2 | decision | Keep the submitted quadratic ridge model: it passed the training rollout/stability checks and achieved validation change R² 0.1186, above the supplied VAR(1) reference 0.0971. Retain the complete ranked pair list; elevate voltage_v→current_a as conditionally predictive (H5), keep current_a→voltage_v | inconclusive |

Sessions: [s01](20261204-153313-study-ev-structured-0.4-32490-m001-g2c2-test-r1/s01.md) · [s02](20261204-153313-study-ev-structured-0.4-32490-m001-g2c2-test-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes — EV telemetry

- Training files have 151,414 rows / 242 recordings and no missing values; validation has 81 recordings. Keep each recording separate when building lags.
- Predicting one-second changes, rather than levels, is useful because many levels are extremely autocorrelated. A degree-2 ridge model based on the current state, evaluated on a deterministic 20% recording holdout, yielded average change R² 0.124; grouped-record bootstrap q05 0.1174 (H2 supported). Strongest per-variable gains were speed .533, voltage .245, current .070. SOC/accessory changes were near zero.
- A nested heldout test dropping speed features for current changes showed improvement 0.00183 but paired bootstrap q05 only 0.000323, below the pre-registered 0.001 criterion (H3 refuted). Do not assert this edge on this evidence.
- Model/equations/graph files were produced. First submission failed due to a naming bug: `PAIRS` was emitted as `_PAIRS`; patched model.py to define `PAIRS`. The model is quadratic ridge and graph scores are predictive feature importance, not causal identification. Next episode: check model executes, run check(), then submit; consider validating/fixing equations schema and improve model/graph inference.
- Raw lag correlations for slow variables are not causal evidence. Use grouped-drive holdout and incremental conditional tests. Save time for check and submit.

# Episode 2 results

- Inherited degree-2 ridge `model.py` passed `check()`: training one-step mean change R² .129, 10-step .145; 3-SD push max movement 1.21× range. It has 252 terms and the graph lists all 49 directed pairs including self-pairs (so no untested absences encoded).
- Repeated grouped recording holdout with new seed 2025: mean change R² .1145 and recording-bootstrap q05 .1065, supporting stability of predictive result H2 (replication H4), though both splits are from training data.
- Conditional grouped holdout on same new split: removing voltage features for current changes reduced performance (full-minus-reduced R² +.01192, q05 +.00433), supporting predictive voltage→current H5; removing current features for voltage changes worsened performance in opposite direction (delta −.01705, q05 −.02030), refuting H6's predictive improvement criterion. Treat as predictive, not causal direction: unobserved load/controller state, telemetry coupling and model dependence remain.
- Submission #2 achieved validation change R² .1186 versus reference VAR(1) .0971. Kept model, equations, and full ranked graph; graph scores are predictive feature importance, not causal effect sizes. Voltage→current high; current→voltage low. Other links provisional.
```
