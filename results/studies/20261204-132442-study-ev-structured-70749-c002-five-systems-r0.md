# Study: ev · `20261204-132442-study-ev-structured-70749-c002-five-systems-r0`

Experiment E007 · harness agent-study 0.3.1 · model `gpt-6-luna` · 2 episodes · $0.0456 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.562 | – | 0.127 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.132 | 0.127 | 0.562 | – | The best-supported predictive account is a nonlinear, target-specific state-transition model: each variable's next value is its current value plus a polynomial ridge estimate of its one-second change. Grouped held-out te |
| 2 | 2 | 0.132 | 0.127 | 0.562 | – | The dynamics are best represented for one-step prediction by separate regularized nonlinear polynomial regressions of each variable's change on the current measured state. Recording-held-out tests show this improves on l |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (3 supported, 1 refuted), 4 tests, 2 decisions; 240 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 151,414 rows across 242 recordings (length 181–4116, median 525); validation 59,448 rows across 81 recordings (186–2452, median 529). No missing values. Variable units and ranges (train / validation): speed_kmh km/h 0–132.08 / 0–123.38; current_a A (negative=discharge) −250.5–113.5 / −249. | inconclusive |
| H1 | 1 | hypothesis | Current at time t has a direct/predictive contribution to voltage change at t+1 beyond the other measured state variables. · predicts: In five-fold held-out-by-recording linear regression of Δvoltage, adding current to a model containing the other six contemporaneous variables increases pooled held- | inconclusive |
| T1 | 1 | test | tests H1 with `test_current_voltage.py`: Five-fold recording-held-out pooled Δvoltage R²: full linear state model 0.19461648; model omitting current 0.02810753; increment 0.16650895. | supported |
| H2 | 1 | hypothesis | The target-specific low-degree polynomial state model specified by the playbook predicts one-step changes better than a linear VAR(1) on unseen drives. · predicts: On deterministic five-fold recording-held-out cross-validation of training drives, its equally weighted mean per-variable R² will exceed | inconclusive |
| T2 | 1 | test | tests H2 with `test_poly.py`: Five-fold group-held-out per-variable R² (linear VAR / fixed polynomial ridge): speed 0.407172/0.559437; current 0.060275/0.081886; voltage 0.194616/0.259836; SOC 0.002664/0.003291; OAT 0.000069/−0.000601; heater 0.000906/0.001667; AC 0.001120/0.002667. Equal-weight mea | supported |
| D1 | 1 | decision | Use the fixed targetwise polynomial ridge strategy because recording-held-out CV improves equally weighted R² by 0.0345 over linear VAR, but keep the graph sparse: add only current_a→voltage_v based on conditional held-out evidence. High lag correlations involving SOC, OAT, heater, etc. are not trea | inconclusive |
| O2 | 2 | observation | Fresh episode data report from report.py: train 151,414 rows across 242 recordings (length 181–4116, median 525), validation 59,448 rows across 81 recordings (186–2452, median 529); one-second sampling; no missing values. Train/validation ranges by variable: speed 0–132.08 / 0–123.38 km/h; current − | inconclusive |
| H3 | 2 | hypothesis | Recent within-drive changes contain incremental one-step predictive information beyond the benchmark polynomial model, especially for the high-frequency speed/current/voltage channels. · predicts: In deterministic five-fold recording-held-out CV, augmenting the benchmark targetwise polynomial regres | inconclusive |
| T3 | 2 | test | tests H3 with `test_history.py`: Baseline per-variable grouped CV R²=[0.558860, 0.081719, 0.259816, 0.003289, -0.000599, 0.001717, 0.002652]; augmented=[0.631379, 0.211992, 0.271330, 0.022849, 0.046928, 0.023935, 0.029203]; mean increment=0.04716603. | supported |
| H4 | 2 | hypothesis | The benchmark's degree-four polynomial state response for speed is underfit; a moderately regularized degree-five response generalizes better to unseen drives. · predicts: In five-fold recording-held-out CV using only current-state inputs, changing the speed target from degree four/alpha 300 to degr | inconclusive |
| T4 | 2 | test | tests H4 with `test_speed_degree.py`: degree4_speed_r2=0.55943747 degree5_speed_r2=0.52756756 increment=-0.03186991 | refuted |
| D2 | 2 | decision | Retain the established current-state targetwise polynomial model and sparse current_a→voltage_v graph rather than the lag-augmented CV model. H3 shows useful past-change signal, but the submission interface supplies only the present state row, so that feature cannot be implemented legally at inferen | inconclusive |

Sessions: [s01](20261204-132442-study-ev-structured-70749-c002-five-systems-r0/s01.md) · [s02](20261204-132442-study-ev-structured-70749-c002-five-systems-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

- Ran the mandated report on train/validation: 151,414 rows / 242 train drives and 59,448 rows / 81 validation drives, no missing data, one-second sampling. Per-drive transitions are essential; lag-one autocorrelation is extremely high and pairwise lagged correlations are not causal evidence.
- Reproduced the recommended grouped five-fold model comparison: deterministic recording-held-out CV gave linear VAR mean R² 0.09526 and target-specific polynomial ridge 0.12974 (gain 0.03448). Model settings are retained in playbook.md.
- Conditional Δvoltage test including all present-state variables except current: held-out grouped R² rose from 0.02811 to 0.19462 when current was added (increment 0.16651). Supports a predictive current_a→voltage_v edge; observational hidden-state confounding remains possible. Do not infer other graph edges from lagged correlation alone.
- Submitted one edge only and targetwise polynomial equations. Verified the polynomial expansion in equations.json against model.py on validation sample rows (RMSE ~1e-11 or less). Validation mean one-step R² was 0.131595, matching the submission result 0.1316; strongest skill is speed and voltage, weak auxiliary channels.
- Next: retain this model as the benchmark. If there is time and a new holdout, explore restrained additive/spline improvements for speed/current/voltage and carefully controlled predictive tests for other candidate edges. Do not spend effort expanding the graph on correlations alone; check any expanded equations numerically against inference code.

## Episode 2 follow-up
- A grouped held-out test found strong incremental signal in the prior one-second change vector (+0.04717 mean CV R²), including current and speed. Treat this as evidence of temporal momentum/drive context, not a graph edge; it cannot be used under the row-only `predict(X)` API.
- Degree-5 speed polynomial (alpha 300) hurt group-held-out speed R² by .03187 versus the degree-4 benchmark.
- Kept the already validated model/equations and current_a→voltage_v-only graph. Final submission returned .1316 validation R². Existing prediction gain and graph evidence are documented in episode 1 entries.
```
