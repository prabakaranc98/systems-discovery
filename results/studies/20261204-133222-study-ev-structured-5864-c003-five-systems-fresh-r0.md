# Study: ev · `20261204-133222-study-ev-structured-5864-c003-five-systems-fresh-r0`

Experiment E007 · harness agent-study 0.3.2 · model `gpt-6-luna` · 2 episodes · $0.0431 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.562 | – | 0.117 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.117 | 0.117 | 0.562 | – | The strongest supported predictive causal relation is battery current_a(t) driving voltage_v(t+1) via voltage sag/internal resistance (supported by held-out H3). H1's simple current-to-SOC incremental prediction, H2's co |
| 2 | 2 | 0.117 | 0.117 | 0.562 | – | One-step changes are only modestly predictable from contemporaneous state. Use standardized quadratic ridge-fit state-to-change equations for speed, current, voltage, SOC, and heater; ambient temperature and AC power are |

## Discovery trace (lab notebook)

2 observations, 6 hypotheses (3 supported, 3 refuted), 6 tests, 1 decisions; 133 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report from report.py: train has 151,414 rows across 242 recordings (length 181–4,116; median 525); validation 59,448 across 81 recordings (186–2,452; median 529). Variables/units and train ranges: speed_kmh km/h 0–132.08, current_a A −250.5–113.5, voltage_v V 345.5–395.5, soc_pct % 9.63415–100 | inconclusive |
| H1 | 1 | hypothesis | Battery current drives the next-step change in state of charge; in particular more-negative current predicts a more-negative SOC change. · predicts: Adding current_a(t) to a model conditioning on all other state variables improves held-out prediction of Δsoc_pct, with a negative coefficient. | inconclusive |
| T1 | 1 | test | tests H1 with `test_soc_current.py`: partial_r2_improvement=0.00011686994; coef_current_standardized=-0.00166067; full_r2=-0.00316126; ablated_r2=-0.00327813; n=29344 | refuted |
| H2 | 1 | hypothesis | Ambient temperature drives heater-power changes, with colder ambient conditions associated with higher heater demand. · predicts: Conditioning on the other six measured state variables, OAT at time t yields held-out improvement in predicting Δheater_w. | inconclusive |
| T2 | 1 | test | tests H2 with `test_oat_heater.py`: partial_r2_improvement=1.8513938488565466e-05; coef_oat_standardized=0.0948638452; full_r2=0.000859142696; ablated_r2=0.000840628757; n=29344 | refuted |
| H3 | 1 | hypothesis | Battery current drives voltage changes through internal resistance and electrochemical response; more-negative discharge current tends to produce lower voltage. · predicts: Current at t adds held-out predictive information for Δvoltage conditional on speed, voltage, SOC, OAT, heater and AC loads. | inconclusive |
| T3 | 1 | test | tests H3 with `test_current_voltage.py`: partial_r2_improvement=0.1591601399; coef_current_standardized=0.6557085983; full_r2=0.1877524538; ablated_r2=0.0285923139; n=29344 | supported |
| H4 | 1 | hypothesis | Vehicle speed is a meaningful driver of battery-current changes, reflecting traction demand and operating mode. · predicts: Speed_kmh at t improves held-out prediction of Δcurrent_a after conditioning on the other measured variables. | inconclusive |
| T4 | 1 | test | tests H4 with `test_speed_current.py`: partial_r2_improvement=-1.09653124715e-06; coef_speed_standardized=0.396162708; full_r2=0.0567368714; ablated_r2=0.0567379679; n=29344 | refuted |
| O2 | 2 | observation | Episode 2 report: train 151,414 rows/242 recordings and validation 59,448/81; lengths 181–4116 and 186–2452. Columns and units are speed_kmh (km/h), current_a (A, negative discharge), voltage_v (V), soc_pct (%), oat_c (°C), heater_w (W), ac_w (W); no missing values. Train ranges: speed 0–132.08, cur | inconclusive |
| H5 | 2 | hypothesis | A quadratic state-to-change model captures reproducible nonlinear within-step dynamics beyond the linear model for speed/current/voltage changes. · predicts: On entirely held-out train recordings, a standardized quadratic ridge model yields mean change-R² across speed_kmh, current_a, voltage_v at le | inconclusive |
| T5 | 2 | test | tests H5 with `test_quad.py`: linear best heldout ΔR² (speed,current,voltage)=[0.398107,0.056661,0.187886]; quadratic=[0.516741,0.066335,0.239715]; mean improvement 0.060046 | supported |
| H6 | 2 | hypothesis | Battery current has a direct short-timescale effect on terminal voltage: current_a(t) contributes to predicting voltage_v(t+1) after conditioning on other observed state variables. · predicts: On held-out whole train drives, current_a improves linear ridge prediction of Δvoltage by partial R² greate | inconclusive |
| T6 | 2 | test | tests H6 with `test_current_voltage.py`: partial_r2_improvement=0.1591601399, standardized current coefficient=0.6557085983, full_r2=0.1877524538, ablated_r2=0.0285923139, n=29344 | supported |
| D1 | 2 | decision | Retain the previous compact quadratic ridge state-to-change model rather than add untested complexity. In this episode, whole-drive heldout comparison showed quadratic terms beat linear regression by mean 0.060 in ΔR² for speed/current/voltage. Keep constant predictions for ambient temperature and A | inconclusive |

Sessions: [s01](20261204-133222-study-ev-structured-5864-c003-five-systems-fresh-r0/s01.md) · [s02](20261204-133222-study-ev-structured-5864-c003-five-systems-fresh-r0/s02.md)

## The agent's notes at the end

```
Episode 1 (EV telemetry): validation score 0.1174 vs VAR(1) reference 0.0971. Differenced-target fitting was useful: one-step R² is for changes, not levels. A quadratic ridge model on current states improved speed and voltage forecasts; persistence was preferable for ambient temperature and AC power. Be cautious: whole-recording heldout linear ablations of SOC/current, heater/OAT, and current-change/speed produced nearly zero incremental score, despite obvious physical intuition; do not assert those edges solely from domain assumptions. Current->voltage had strong held-out incremental predictive signal. For the next attempt: inspect residuals and nonlinear/threshold or within-recording dynamics, test lag/change features only if interface permits (predict receives current state only), consider sparse/physics-motivated equations; preserve recording boundaries. The submitted quadratic coefficients are broad and predictive rather than interpretable physics.

Episode 2 (EV telemetry): repeated the required full data report; same 242 train / 81 validation drives, complete data, with very high lag-one persistence. Registered fresh whole-drive tests: H5 quadratic ridge improves held-out ΔR² over linear by 0.060 mean for speed/current/voltage (speed .399 -> .517, current .057 -> .066, voltage .188 -> .240), but nonlinear regressors are predictive, not graph proof. H6 reaffirms current_a -> voltage_v conditional predictive edge: held-out partial Δvoltage R² gain .1592 and standardized coefficient +.6557. Current artifact achieved validation change R² .11743, same as prior attempt; it uses quadratic ridge for speed/current/voltage/SOC/heater and zero changes for OAT/AC. Avoid claiming other links from these equations. Per-target heldout quadratic penalties again favor about 1000 (speed), 100 (current/voltage/SOC), 0 (OAT/AC), 1000 (heater), matching model.
```
