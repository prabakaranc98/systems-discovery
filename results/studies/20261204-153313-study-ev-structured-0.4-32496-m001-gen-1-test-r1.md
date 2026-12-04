# Study: ev · `20261204-153313-study-ev-structured-0.4-32496-m001-gen-1-test-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0546 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.729 | – | 0.117 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.117 | 0.117 | 0.729 | – | Real electric-vehicle drive telemetry has two robust conditional observational associations: current_a(t) predicts both SOC change and voltage change controlling the other measured t-state values and drive effects; curre |

## Discovery trace (lab notebook)

1 observations, 11 hypotheses (1 open, 4 supported, 6 inconclusive), 11 tests, 3 decisions; 190 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train/validation report: 242/81 separate drives, 151,414/59,448 rows; length min/median/max train 181/525/4116, validation 186/529/2452. No missing values. Variables and units: speed_kmh km/h [0,132.08] train; current_a A (negative discharge) [-250.5,113.5]; voltage_v V [345.5,395.5]; soc_pct % [9.6 | inconclusive |
| H1 | 1 | hypothesis | Conditional observational effect: among one-second transitions, current_a(t) predicts soc_pct(t+1)-soc_pct(t) after controlling for the other six measured state values at t and drive fixed effects. This is not an intervention claim. · predicts: The recording-cluster robust two-sided test of the curr | inconclusive |
| H2 | 1 | hypothesis | Conditional observational effect: current_a(t) predicts voltage_v(t+1)-voltage_v(t) after controlling for all other measured state values at t and drive fixed effects; the result would not by itself establish direct causation. · predicts: Recording-cluster robust two-sided p<0.01 for the current_a c | inconclusive |
| H3 | 1 | hypothesis | Conditional observational effect: heater_w(t) predicts current_a(t+1)-current_a(t), conditional on the other six state values and drive fixed effects; this is not a direct causal claim because latent climate/control modes may affect both. · predicts: Recording-cluster robust two-sided p<0.01 for hea | inconclusive |
| H4 | 1 | hypothesis | Conditional predictive association: oat_c(t) is associated with heater_w(t+1)-heater_w(t) after adjustment for all other t-state values and drive fixed effects. This tests telemetry association, not climate-controller causation. · predicts: Recording-cluster robust two-sided p<0.01 for oat_c coeffic | inconclusive |
| T1 | 1 | test | tests H1 with `tests.py`: beta_std=-0.00133099527; cluster_se=0.000401099047; t=-3.31837056; p=0.00104550495 | supported |
| T2 | 1 | test | tests H2 with `tests.py`: beta_std=0.739060316; cluster_se=0.0269520744; t=27.4212777; p=4.72961137e-76 | supported |
| T3 | 1 | test | tests H3 with `tests.py`: beta_std=-0.0630378665; cluster_se=0.0565627913; t=-1.11447588; p=0.266185266 | refuted |
| T4 | 1 | test | tests H3 with `tests.py`: beta_std=-0.0630378665; cluster_se=0.0565627913; t=-1.11447588; p=0.266185266 | inconclusive |
| T5 | 1 | test | tests H4 with `tests.py`: beta_std=0.0626934405; cluster_se=0.0637028117; t=0.984154999; p=0.32602629 | inconclusive |
| D1 | 1 | decision | The initial conditional tests support observational lagged effects current_a→soc_pct and current_a→voltage_v; the latter is a predictive conditional association and both remain vulnerable to within-drive latent confounding. Heater→current and OAT→heater are unresolved, not absent: nonsignificance is | inconclusive |
| H5 | 1 | hypothesis | A quadratic ridge transition predictor using all seven t-state variables predicts one-second changes better than a linear VAR(1) on held-out drives. · predicts: Mean five-fold recording-held-out R² improvement averaged across seven targets is greater than 0.005. | inconclusive |
| D2 | 2 | decision | Episode 2 coverage plan: before any more predictor tuning, test two distinct unexamined driver classes highlighted in the prior agenda—speed and AC load as conditional predictors of next-second battery-current change. Use unused validation drives for confirmation, adjust the two prespecified tests w | inconclusive |
| H6 | 2 | hypothesis | Conditional observational effect: speed_kmh(t) predicts current_a(t+1)-current_a(t), controlling the other six measured state values at t and drive fixed effects; validation drives provide confirmation, not an intervention effect. · predicts: In a within-drive regression of current change on all sev | inconclusive |
| H7 | 2 | hypothesis | Conditional observational effect: ac_w(t) predicts current_a(t+1)-current_a(t), controlling the other six measured state values at t and drive fixed effects; validation drives provide confirmation, not an intervention effect. · predicts: In a within-drive regression of current change on all seven cu | inconclusive |
| T6 | 2 | test | tests H6 with `confirm_loads.py`: speed_kmh: beta_standardized=0.248667970158, cluster_se=0.127709418524, t=1.94713884875, p=0.0550271885968; validation_recordings=81, transitions=59367. Conditional coefficient is positive, but fails multiplicity-adjusted significance criterion. | inconclusive |
| T7 | 2 | test | tests H7 with `confirm_loads.py`: ac_w: beta_standardized=-0.0380342550236, cluster_se=0.0795216424968, t=-0.478288096541, p=0.633749651845; validation_recordings=81, transitions=59367. The adjusted significance criterion is not met. | inconclusive |
| H8 | 2 | hypothesis | Prediction claim only: a degree-2 polynomial ridge model (alpha=10, selected during prior train-only exploration) fitted to training transitions improves mean validation R² for one-second changes across the seven variables over a linear VAR(1) fit to the same training transitions. · predicts: On the | inconclusive |
| T8 | 2 | test | tests H8 with `test_h8.py`: Held-out validation R² by target: linear=[0.399130154289,0.0610001717508,0.212562675935,0.00339178050915,0.00038159766642,0.00178855715354,0.00115066650199]; quadratic=[0.498683926637,0.0702046480005,0.246055751441,0.00449105205513,0.00146039100685,0.00603305134967,0.0031 | supported |
| H9 | 2 | hypothesis | Confirmatory conditional observational test for the prior unresolved heater_w→current_a branch: heater_w(t) predicts current_a(t+1)-current_a(t) given the other six measured state values and recording fixed effects on unused validation drives. · predicts: The validation-drive within-recording regres | inconclusive |
| T9 | 2 | test | tests H9 with `confirm_heater.py`: heater_w: beta_standardized=0.0873364569384, cluster_se=0.0785944698812, t=1.1112290352, p=0.269798339756; validation_recordings=81, transitions=59367. The registered .01 criterion is not met. | inconclusive |
| H10 | 2 | hypothesis | Independent-drive replication of H1: current_a(t) is conditionally associated with soc_pct(t+1)-soc_pct(t) after adjustment for the other six t-state values and drive fixed effects. · predicts: On validation drives, the all-state within-drive regression yields drive-cluster-robust p<0.01 for current | inconclusive |
| H11 | 2 | hypothesis | Independent-drive replication of H2: current_a(t) is conditionally associated with voltage_v(t+1)-voltage_v(t) after adjustment for the other six t-state values and drive fixed effects. · predicts: On validation drives, the all-state within-drive regression yields drive-cluster-robust p<0.01 for cur | inconclusive |
| T10 | 2 | test | tests H10 with `confirm_battery.py`: soc_pct: beta_standardized=-0.00185866951159, cluster_se=0.000728858731912, t=-2.55010941107, p=0.0126776055227; validation_recordings=81, transitions=59367. The replication p-value is just above the registered .01 threshold. | inconclusive |
| T11 | 2 | test | tests H11 with `confirm_battery.py`: voltage_v: beta_standardized=0.733243345592, cluster_se=0.0428804244143, t=17.0997222068, p=1.92002023372e-28; validation_recordings=81, transitions=59367. Meets the registered .01 threshold. | supported |
| D3 | 2 | decision | Keep the current 252-term quadratic ridge transition model: its independent validation mean R² gain over linear VAR is 0.02152 (H8), and training checks show 10-step change R² 0.136 versus 1-step 0.127. It is predictive, not a causal equation discovery result. Check found 252 terms and push response | inconclusive |

Sessions: [s01](20261204-153313-study-ev-structured-0.4-32496-m001-gen-1-test-r1/s01.md) · [s02](20261204-153313-study-ev-structured-0.4-32496-m001-gen-1-test-r1/s02.md)

## The agent's notes at the end

```
# EV telemetry study — handoff to episode 2

## What was learned / evidence
- Data report (`report.py`) reproduces: 242 train drives, 81 validation drives; no missing values. Lag-1 autocorrelation is extreme for speed, voltage, SOC, temperature and accessory loads (.988–.999996), so raw correlations are poor causal evidence. Preserve drive boundaries.
- Supported observational conditional-effect tests (training, drive fixed effects, drive-cluster robust errors; all seven t-state covariates): H1 current_a(t) associated with SOC increment, standardized beta −0.001331, p=.00105; H2 current_a(t) associated with voltage increment, beta +0.7391, p=4.73e−76. Both survive the prespecified .01 threshold (four tested coefficients; Bonferroni bound .04), but neither proves intervention/direct causation; serial dependence and latent battery state remain concerns.
- H3 heater_w→current_a test was nonsignificant (p=.266), H4 oat_c→heater_w nonsignificant (p=.326); both are inconclusive, not tested absences. OAT has little within-drive variation and HVAC transitions may be sparse. For H3, the first test row mistakenly labeled nonsignificance refuted; the subsequent correction properly records it inconclusive.
- Candidate quadratic ridge predictor compared via five-fold recording CV in `fit.py`: average fold scores about .119 versus reported reference linear VAR .097, but this was an exploratory comparison and H5 was preregistered without being tested/recorded. Do not cite H5 as supported.
- Current workspace model: degree-2 polynomial ridge one-step change model with all 7 state inputs, 252 equation terms. `check`: rollout change R² .127 at 1 step and .136 at 10 steps; largest 10-step movement .35 data range under 1-SD pushes and 1.72 ranges under 3-SD pushes (extrapolation caution). Graph lists all 42 directed non-self pairs; only current→SOC and current→voltage have tested support. Other scores are raw lag-correlation screening only, not decided edges.

## Next episode agenda
1. Carry unresolved branches forward: heater_w→current_a, oat_c→heater_w, and the many untested speed/current, AC-load/current, battery/voltage/SOC, and accessory-load branches. Prioritize a different driver class before predictor tuning (e.g. AC power and speed conditional effects), with recording-held-out confirmation and multiplicity control.
2. Test held-out recording prediction gain of quadratic vs linear with a prespecified statistic and script; avoid presenting a predictive result as causal existence evidence.
3. Validate/refine structural equations for SOC/current and battery voltage; investigate robust functional forms and simple baselines. Do not interpret the 252 polynomial terms as causal edges. Reduce terms if possible and rerun rollout/push checks.
4. Potentially improve inference with within-drive block/bootstrap or held-out drive confirmation, accounting for serial dependence, sparse state transitions, measurement quantization and latent controller/battery states.
```
