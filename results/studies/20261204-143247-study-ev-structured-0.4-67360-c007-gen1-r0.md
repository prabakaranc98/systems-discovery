# Study: ev · `20261204-143247-study-ev-structured-0.4-67360-c007-gen1-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0511 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.750 | – | 0.093 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.097 | 0.093 | 0.750 | – | Telemetry supports conditional one-step lag associations current_a→voltage_v (H1) and current_a→soc_pct (H5) after measured-state controls, with held-out recording-clustered evidence; these are not intervention-identifie |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (2 supported, 3 inconclusive), 5 tests, 1 decisions; 153 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | data/train.csv rows 151414 recordings 242 lengths [181.0, 525.0, 4116.0]; missing [0, 0, 0, 0, 0, 0, 0]; ranges [(0.0, 132.08), (-250.5, 113.5), (345.5, 395.5), (9.63415, 100.0), (-15.5, 36.0), (0.0, 4250.0), (0.0, 3100.0)]; level diagonal [0.996, 0.914, 0.988, 1.0, 1.0, 1.0, 0.999], level voltage-> | inconclusive |
| H1 | 1 | hypothesis | There is a nonzero lag-conditional association from current_a(t) to voltage_v(t+1) changes, conditional on all seven measured state levels at t and voltage's prior one-second change; this is observational direct-effect evidence only, not proof against unmeasured common causes. · predicts: In an OLS  | inconclusive |
| T1 | 1 | test | tests H1 with `test_current_voltage.py`: train coef_std=0.6146526371, cluster_t=25.17444756 (242 recordings); validation coef_std=0.6303612368, cluster_t=15.57496122 (81 recordings); registered statistic abs validation t=15.57496122. | supported |
| H2 | 1 | hypothesis | Ambient temperature has a nonzero conditional lag association with subsequent heater-power changes after controlling all measured state levels and the heater's immediately preceding change. · predicts: The standardized ambient-temperature coefficient for next heater change has absolute recording-clu | inconclusive |
| T2 | 1 | test | tests H2 with `test_ambient_heater.py`: train standardized coefficient=0.0246080, cluster_t=0.285674 (242 recordings); validation coefficient=-0.279476, cluster_t=-1.675290 (81 recordings); registered abs validation t=1.675290. | inconclusive |
| H3 | 1 | hypothesis | At least one of heater_w(t) and ac_w(t) has a nonzero conditional lag association with Δcurrent_a(t+1), controlling all seven state levels and Δcurrent_a(t). This is a two-driver group claim; it does not assert both edges individually. · predicts: Bonferroni-adjusted validation p-value for the joint | inconclusive |
| T3 | 2 | test | tests H3 with `test_loads_current.py`: Validation Bonferroni-adjusted p=0.044601; heater standardized coefficient/t/p=-0.12475/-1.59274/0.11516, AC=-0.17351/-2.33048/0.02230 (81 recordings). Train adjusted p=0.09041 (242 recordings). | inconclusive |
| H4 | 2 | hypothesis | Speed_kmh(t) has a nonzero one-step conditional lag association with Δcurrent_a(t+1), conditional on all seven measured state levels at t and Δcurrent_a(t); this is observational conditional association, not an intervention-identified causal effect. · predicts: Two-sided recording-clustered validati | inconclusive |
| T4 | 2 | test | tests H4 with `test_speed_current.py`: Train standardized speed coefficient=0.11503, cluster t=1.89661, p=0.05908 (242 recordings); validation coefficient=0.05079, cluster t=0.55887, p=0.57781 (81 recordings). Registered validation p=0.5778146063. | inconclusive |
| H5 | 2 | hypothesis | Current_a(t) has a nonzero one-step conditional lag association with Δsoc_pct(t+1), conditional on all seven measured levels and Δsoc_pct(t). It is an observational lag association, not identified as a direct causal effect. · predicts: Two-sided recording-clustered validation p-value for the standar | inconclusive |
| T5 | 2 | test | tests H5 with `test_current_soc.py`: Train standardized current coefficient=-0.00143124, cluster t=-4.06635, p=0.0000647 (242 recordings); validation coefficient=-0.00191599, cluster t=-3.19749, p=0.00198636 (81 recordings). | supported |
| D1 | 2 | decision | Episode 2 coverage advanced the previously untested load→current family (H3; inconclusive under planned Bonferroni .01 criterion), a separate speed→current branch (H4; inconclusive, not absence), and current→SOC battery-state branch (H5 supported as conditional lag association). Carry forward unreso | supported |

Sessions: [s01](20261204-143247-study-ev-structured-0.4-67360-c007-gen1-r0/s01.md) · [s02](20261204-143247-study-ev-structured-0.4-67360-c007-gen1-r0/s02.md)

## The agent's notes at the end

```
s
1. Re-run/confirm report and carry this ledger forward, do not restart. Test H3 with standalone script and record result; test speed_kmh -> current_a (driving regime/drivetrain) and current_a -> SOC change / voltage -> SOC rival, preferably controls and cluster inference with validation confirmation. Distinguish lag prediction from causal identification.
2. Investigate another driver class/rival before tuning a predictor: AC and heater loads may respond jointly with battery current; speed/current confounding by driver demand; voltage-SOC shared battery state. Non-significance is inconclusive unless an adequately powered equivalence design was planned.
3. Check model rollout/stability before final submit. Current candidate is a regularized linear change model using present levels only, with graph scores for untested pairs based on lag-change correlations; those scores are screens, not verified edges. `build.py` regenerates submission files. Fix model/graph as justified, run `check`, inspect and report deficiencies, then submit with supported hypothesis IDs only.

## Episode 2 (final)
- Reused O1/report.py; no re-report needed. New branch checks use within-drive differences and recording-clustered inference.
- H3 heater/ac→current group existence test: validation Bonferroni-adjusted p=.04460 versus preregistered .01; inconclusive (neither group presence nor absence established). Individual conditional coefficients were heater −.1247 (p=.1152), AC −.1735 (p=.0223); don't elevate AC alone absent a registered individual claim and selection adjustment.
- H4 speed→current: validation standardized coefficient .0508, clustered t=.559, p=.5778; inconclusive, not an edge absence. Script test_speed_current.py.
- H5 current→SOC: validation standardized coefficient −.001916, clustered t=−3.197, p=.001986; supported as a nonzero measured-state-conditional lag association. Train coefficient −.001431, p=.0000647. Script test_current_soc.py. Not intervention-identified; current/SOC measurement and hidden battery states may confound.
- H1 current→voltage remains supported by prior validation evidence; H2 ambient→heater stays inconclusive. No other pair received an existence test. Coverage ledger: supported conditional associations {current→voltage (H1), current→SOC (H5)}; tested inconclusive {heater→current / AC→current group (H3), speed→current (H4), ambient→heater (H2)}; all remaining 36 ordered pairs untested. Rank untested provisionally, do not claim absences.
- Model files use a ridge linear change-on-levels predictor. Training-only check after final graph: one-step change R²=.100, ten-step=.124; 1-SD and 3-SD pushes over 10 steps max .41 and .63 data ranges; 56 terms; graph lists all 42 ordered non-self pairs. Validation submit score .0971, equal to VAR(1) reference. Strong predictive baseline only; stability/push tests are not causal evidence. No second submission planned; avoid treating coefficients/equation terms or screen ranks as verified causal edges.
```
