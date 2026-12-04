# Study: climate · `20261204-143851-study-climate-structured-0.4-94472-c008-gen2-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0600 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.944 | – | 0.054 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.092 | 0.054 | 0.944 | – | NOAA raw files were parsed as documented (Niño3.4 and SOI annual tables, WWV anomaly scaled by 1e14, wind850 ANOMALY section). On the 1980–2009 training screen, lagged cross-index associations were broad; the 2010–2015 u |
| 2 | 2 | 0.092 | 0.054 | 0.944 | – | The data support conditional, lagged associations in the measured-state/month-controlled regressions for wwv→nino34 (positive), nino34→wwv (negative), nino34→soi (negative), and wind850→wwv (negative). These are not iden |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (5 supported), 5 tests, 4 decisions; 177 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed NOAA native formats per supplied layouts: annual 12-month tables for Niño3.4/SOI; wwv.dat YYYYMM with third (anomaly) column divided by 1e14; wpac850 ANOMALY section, not ORIGINAL/STANDARDIZED. Report output: units: nino34=degC anomaly; wwv=anomaly/1e14 m^3; wind850=ANOMALY m/s; soi=index; re | inconclusive |
| H1 | 1 | hypothesis | Exploratory screen: at least one of the 12 cross-variable one-month lagged predictors improves a conditional linear prediction of a different variable's monthly change in 1980–2009, controlling all four lagged indices and calendar-month fixed effects. This is a group prediction claim only; it does n | inconclusive |
| T1 | 1 | test | tests H1 with `screen.py`: Cross-pair HAC t values: nino34->wwv -10.618478; nino34->soi -7.277161; wwv->nino34 6.834220; nino34->wind850 -4.763009; wind850->wwv -4.511464; wwv->wind850 -3.888181; wind850->nino34 -3.129058; soi->nino34 -2.273838; soi->wind850 -1.588357; soi->wwv -1.429661; wind850->s | supported |
| H2 | 1 | hypothesis | In the held-out 2010–2015 confirmation period, lagged warm-water-volume anomaly has a positive conditional association with next-month Niño3.4 change, conditional on all four previous-month indices and calendar-month fixed effects. · predicts: The wwv coefficient is positive and its one-sided lag-3  | inconclusive |
| H3 | 1 | hypothesis | In the held-out 2010–2015 confirmation period, lagged Niño3.4 anomaly has a negative conditional association with next-month warm-water-volume anomaly change, conditional on all four previous-month indices and calendar-month fixed effects. · predicts: The nino34 coefficient is negative and its one-s | inconclusive |
| T2 | 1 | test | tests H2 with `confirm.py`: wwv->nino34 coefficient_t=4.383807 one_sided_p=0.000005831; nino34->wwv coefficient_t=-4.722810 one_sided_p=0.000001163. H2 registered one-sided p=0.000005831 < 0.01; sign positive. | supported |
| T3 | 1 | test | tests H3 with `confirm.py`: wwv->nino34 coefficient_t=4.383807 one_sided_p=0.000005831; nino34->wwv coefficient_t=-4.722810 one_sided_p=0.000001163. H3 registered one-sided p=0.000001163 < 0.01; sign negative. | supported |
| D1 | 1 | decision | Submitted a simple linear VAR(1) change model after fitting on 1980–2009; validation one-step change R² was 0.0921, below the 0.1550 reference VAR(1), so this candidate is not a good predictive model. Submission occurred before the truth-free check due the episode step limit; multi-step rollout, pus | inconclusive |
| D2 | 2 | decision | Episode 2 prioritizes an unresolved SOI branch before model tuning. I select nino34→soi because its training-only screen was the strongest untested directional pair (H1 t=-7.277161); validation 2010–2015 is treated as the confirmation interval for this pair, with all four lagged indices and month in | inconclusive |
| H4 | 2 | hypothesis | In 2010–2015, lagged Niño3.4 has a negative conditional association with next-month SOI change, controlling lagged Niño3.4, WWV, wind850, SOI and month-of-year indicators. This is a conditional-effect claim, not identified causation. · predicts: The coefficient on nino34(t) in the SOI-change regress | inconclusive |
| T4 | 2 | test | tests H4 with `confirm_soi.py`: n=71 coefficient=-0.738883807 HAC_se=0.285505701 t=-2.587983 one_sided_p=0.004826992 | supported |
| D3 | 2 | decision | H4 narrowly passes the pre-registered threshold, so I retain it as conditional association evidence only. To broaden coverage rather than retune predictors, next I will test a distinct atmospheric-to-ocean storage branch, wind850→wwv, selected from training screen H1 (t=-4.511464). The same validati | inconclusive |
| H5 | 2 | hypothesis | In 2010–2015, lagged wind850 has a negative conditional association with next-month WWV change, controlling lagged Niño3.4, WWV, wind850, SOI and month-of-year indicators. This is conditional-effect evidence, not identified causation. · predicts: The coefficient on wind850(t) in the WWV-change regre | inconclusive |
| T5 | 2 | test | tests H5 with `confirm_wind_wwv.py`: n=71 coefficient=-0.348419448 HAC_se=0.073773766 t=-3.585275 one_sided_p=0.000168361 | supported |
| D4 | 2 | decision | Final audit: four individually tested pairs have conditional-effect support (H2–H5), but none is an identified causal effect. Eight cross-pairs remain untested beyond the training prediction screen H1; all are retained as provisional rankings, not absences. Keep the full training-fitted linear VAR a | inconclusive |

Sessions: [s01](20261204-143851-study-climate-structured-0.4-94472-c008-gen2-r0/s01.md) · [s02](20261204-143851-study-climate-structured-0.4-94472-c008-gen2-r0/s02.md)

## The agent's notes at the end

```
lagged associations under measured controls, not identified causal effects. Every test regressed next-month change on intercept, all four prior-month indices and month indicators; one-sided lag-3 HAC tests used the preregistered direction and multiplicity threshold.
- `wwv → nino34`: conditional-effect supported, H2; positive coefficient, HAC t=4.383807, one-sided p=0.000005831.
- `nino34 → wwv`: conditional-effect supported, H3; negative coefficient, HAC t=-4.722810, one-sided p=0.000001163.
- `nino34 → soi`: conditional-effect supported, H4; coefficient=-0.738883807, HAC SE=0.285505701, t=-2.587983, p=0.004826992. Just passes one-sided Bonferroni .05/10=.005.
- `wind850 → wwv`: conditional-effect supported, H5; coefficient=-0.348419448, HAC SE=0.073773766, t=-3.585275, p=0.000168361. Passes .05/9=.005555555555555556.
- No pair is identified causally. Unmeasured common climate forcing/shared ENSO mode, dependence beyond HAC lag 3, measurement/temporal aggregation, regime changes, selection, finite-sample inference, and linear misspecification remain plausible rivals.
- H1 is only a training prediction screen, not an individual pair test. Eight remaining pairs are untested as conditional effects/absence: `nino34→wind850` (|t|=4.763009), `wwv→wind850` (3.888181), `wind850→nino34` (3.129058), `soi→nino34` (2.273838), `soi→wind850` (1.588357), `soi→wwv` (1.429661), `wind850→soi` (0.948023), `wwv→soi` (0.917338). These are ranked provisionally in graph.json; none is an absence claim.

## Model performance and what to try next
- Submitted training-fitted linear VAR(1) change equations. Check: 1-step training change R²=0.220, 10-step=0.551; 10-step push largest move 0.82× data range at 1 SD, 1.25× at 3 SD; 20 equation terms; all 12 directed pairs listed. These truth-free diagnostics are not causal validation. Model terms are predictive components, not all edge-supported laws.
- Both submitted models scored validation one-step change R²=0.0921, under the 0.155 VAR(1) reference. Hence good training rollout did not transfer to validation; prediction remains weak. Do not claim this is repaired.
- Next: use truly new recordings or future intervals for confirmation; test remaining pairs under a preregistered multiplicity scheme, with selection on training and reserved confirmation. Consider block bootstrap/robust inference and out-of-time regime checks; contrast models with/without lagged candidates, nonlinear forms only if enough data. Compare stability and held-out rollout before increasing terms; investigate why the simple VAR's training diagnostics did not yield expected validation performance. Keep causal wording conditional unless stronger identification/intervention exists.

## Submission
- Final graph ranks H2–H5-supported conditional associations highest, then unresolved pairs by training-screen statistic; it includes all 12 to avoid implying absence. Score ordering is not causal certainty. Model/equations remain full VAR(1), with limitations above.
```
