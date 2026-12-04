# Study: ev · `20261204-141505-study-ev-structured-0.4-90405-c005-v04-luna-r1`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0568 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.875 | – | 0.116 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.117 | 0.116 | 0.875 | – | The telemetry dynamics are highly persistent with meaningful instantaneous nonlinear changes. I model one-step state changes using a ridge-fitted quadratic map of the current seven variables. Current_a has a robust condi |
| 2 | 2 | 0.117 | 0.116 | 0.750 | – | Telemetry changes are forecast modestly better with a quadratic state-dependent transition than a linear baseline. The strongest supported measured-state associations are current_a→voltage_v, replicated in disjoint drive |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (5 supported, 1 refuted), 6 tests, 1 decisions; 190 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Ran report.py. It prints the train and validation row counts, drive counts and length min/max; units; each variable's min, max, and missing count; within-drive lag-one autocorrelation; and the full lagged-correlation matrix (source at t, target at t+1). Training has 151414 rows in 242 recordings, le | inconclusive |
| H1 | 1 | hypothesis | current_a(t) is associated with voltage_v(t+1)-voltage_v(t) conditional on the other listed state variables and drive identity. · predicts: The coefficient on current_a in a drive-fixed-effect regression for Δvoltage_v is nonzero with a drive-cluster-robust two-sided p-value below 0.01. | inconclusive |
| T1 | 1 | test | The conditional current coefficient is positive and far from zero; cluster-robust p=3.843139191307355e-76. | supported |
| H2 | 1 | hypothesis | Degree-2 polynomial regression on the seven current state values improves held-out-drive mean change R² over linear regression by at least 0.01. · predicts: On a deterministic 20% recording-level holdout, Δ-score mean R² for ridge degree 2 minus degree 1 exceeds 0.01; intercept and feature scaling a | inconclusive |
| T2 | 1 | test | Degree-2 polynomial regression beat linear on the precommitted grouped holdout by about 0.0264 macro-R². | supported |
| H3 | 1 | hypothesis | The within-drive coefficient of current_a(t) in a fixed-effect model for Δsoc_pct is nonzero. · predicts: A recording-cluster-robust two-sided test of the current coefficient has p<0.01 in OLS of ΔSOC on SOC(t), current(t), voltage(t) with recording fixed effects. | inconclusive |
| T3 | 1 | test | The conditional current coefficient on ΔSOC is positive; recording-cluster robust p=4.822016210167025e-07. | supported |
| H4 | 2 | hypothesis | Ambient temperature has a negative within-drive effect on subsequent heater power changes, consistent with warmer air reducing cabin-heating demand (oat_c→heater_w). · predicts: In a within-recording fixed-effect regression of Δheater_w on all seven current state variables, the oat_c coefficient is  | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: coef_oat=0.1302246, SE=0.1323213, t=0.984155, p=0.3260263 | refuted |
| H5 | 2 | hypothesis | The current_a association with Δvoltage_v is reproducible in both disjoint halves of the training drives after adjusting for measured state and drive fixed effects. · predicts: The fixed-effect coefficient on current_a is positive in each half and each half's drive-cluster-robust two-sided p-value i | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: half0 coef=0.02867985, SE=0.00159374, t=17.9953, p=7.02135e-36; half1 coef=0.02891687, SE=0.00137664, t=21.0054, p=5.19126e-42; max_p=7.02135e-36 | supported |
| H6 | 2 | hypothesis | A cubic polynomial state-to-change model predicts better on unseen drives than the quadratic model, with a practically positive mean change-R² gain. · predicts: On a fixed 20% whole-recording holdout, degree 3 with ridge penalty 100 improves mean per-variable Δ-state R² over degree 2 with the same p | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: degree2 mean R²=0.1173515157790496; degree3 mean R²=0.12461141297470266; gain=0.007259897195653051 | supported |
| D1 | 2 | decision | Retain the quadratic ridge state-to-change model for submission rather than the cubic challenger. A single held-out-drive comparison showed a modest cubic gain (+0.00726 R²; H6), but the truth-free check showed 10-step rollout R²=-189.174 and catastrophic divergence under a 3-SD push. Restore the ea | inconclusive |

Sessions: [s01](20261204-141505-study-ev-structured-0.4-90405-c005-v04-luna-r1/s01.md) · [s02](20261204-141505-study-ev-structured-0.4-90405-c005-v04-luna-r1/s02.md)

## The agent's notes at the end

```
## Episode 2 notes
- Reproduced current_a→voltage_v on two disjoint alternating halves of training drives with within-drive fixed effects and drive-clustered SEs. Coefficients were 0.028680 (p=7.02e-36) and 0.028917 (p=5.19e-42); both positive. This replicates H1 and remains observational evidence.
- Registered oat_c→heater_w as a negative effect on Δheater_w. The full within-drive model gave coefficient +0.1302, SE 0.1323, p=0.326. The predicted negative relation was not supported; the null does not establish absence due to HVAC controls/hysteresis, occupancy, and other unmeasured confounding.
- A degree-3 model beat degree-2 by 0.00726 mean change-R² on one seed-42, 20%-of-drives holdout (0.12461 vs 0.11735). However, a truth-free check of the cubic showed 10-step rollout R²=-189.174 and huge divergence under 3-SD pushes. It was rejected.
- The quadratic model was restored and submitted. Validation one-step change R² was 0.1173, still above the provided VAR(1) reference of 0.097. Its previous truth-free check showed 10-step rollout change R²=0.132; 3-SD push maximum move was 1.21 data ranges.
- Graph rankings retain all 49 pairs as ranked entries (including self-pairs); current_a→voltage_v and current_a→soc_pct are highest on the available evidence. Unscreened edge rankings remain heuristic, and the nonsignificant OAT test is not an absence test.
- Next: use repeated nested drive-level holdouts to assess cubic and regularization stability, possibly using constrained/low-rank nonlinear terms. Seek a second-method replication for current_a→soc_pct. Test plausible HVAC/electrical edges using held-out incremental prediction plus cluster-aware inference, and avoid calling observational dependencies causal without interventions or strong controls.
```
