# Study: climate · `20261204-153304-study-climate-structured-0.4-32498-m001-gen-1-test-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0650 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.722 | – | 0.055 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.093 | 0.055 | 0.722 | – | A linear discrete one-month change model (Δx = c + Bx) fits state persistence and cross-index predictive association; validation change R² is 0.692 overall. Causal interpretation is limited to measured-history conditiona |

## Discovery trace (lab notebook)

2 observations, 7 hypotheses (4 supported, 3 inconclusive), 7 tests, 1 decisions; 175 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Script output exactly:
columns nino34 (°C), wwv (anomaly / 1e14 m^3), wind850 (anomaly m/s), soi (index)
requested months 432 observed complete months 432 range (1980, 1) (2015, 12)
nino34 n= 432 missing= 0 min/max/mean/sd= -2.08 2.61 0.0207 0.8552 lag1= 0.9483
wwv n= 432 missing= 0 min/max/mean/sd= | inconclusive |
| H1 | 1 | hypothesis | WWV has a nonzero direct conditional lagged effect on Niño 3.4 dynamics, beyond its own history and histories of wind850 and SOI. · predicts: In 1980–2009, coefficients on wwv lags 1–3 in regression of nino34 on all four indices' lags 1–3 and calendar-month indicators are jointly nonzero, with HAC W | inconclusive |
| H2 | 1 | hypothesis | Wind850 has a nonzero direct conditional lagged effect on WWV, beyond the histories of all four indices. · predicts: In 1980–2009, coefficients on wind850 lags 1–3 in regression of wwv on all four indices' lags 1–3 and calendar-month indicators are jointly nonzero, with HAC Wald p<0.05/12. | inconclusive |
| H3 | 1 | hypothesis | Niño 3.4 has a nonzero direct conditional lagged effect on wind850, beyond the histories of all four indices. · predicts: In 1980–2009, coefficients on nino34 lags 1–3 in regression of wind850 on all four indices' lags 1–3 and calendar-month indicators are jointly nonzero, with HAC Wald p<0.05/12. | inconclusive |
| T1 | 1 | test | tests H1 with `test_edges.py`: WWV->nino34 Wald3=7.278655 p=0.063526994 Bonferroni-adjusted p=0.762323928. Registered criterion p<0.0041667 not met. | inconclusive |
| T2 | 1 | test | tests H2 with `test_edges.py`: wind850->wwv Wald3=16.271649, raw HAC p=0.000997445684; family-adjusted p=0.0119693482. The registered raw-p criterion p<0.0041667 is met. | supported |
| T3 | 1 | test | tests H3 with `test_edges.py`: nino34->wind850 Wald3=138.425208, raw HAC p=8.26037341e-30; family-adjusted p=9.91244809e-29. Registered raw-p criterion p<0.0041667 is met. | supported |
| H4 | 1 | hypothesis | WWV has a nonzero direct conditional lagged effect on wind850, beyond other measured index histories and calendar month. · predicts: In 1980–2009, WWV lags 1–3 jointly predict change in wind850 after conditioning on lags 1–3 of all variables and month; HAC p<0.05/12. | inconclusive |
| T4 | 1 | test | tests H4 with `test_edges.py`: wwv->wind850 Wald3=2.265112, raw HAC p=0.519237465; family-adjusted p=1. The registered threshold is not met. | inconclusive |
| H5 | 2 | hypothesis | At least one of the unexamined SOI→{nino34, wwv, wind850} directions has a nonzero direct conditional 1–3 month lag effect on monthly change, controlling for 1–3 month histories of all four indices and calendar month in the 1980–2009 series. · predicts: For at least one target, the SOI lag block has | inconclusive |
| T5 | 2 | test | tests H5 with `test_soi.py`: SOI→nino34 Wald3=2.95183618 p=0.399110857 (adjusted 1); SOI→wwv Wald3=3.96616643 p=0.265140797 (adjusted 0.79542239); SOI→wind850 Wald3=0.462101516 p=0.927135068 (adjusted 1). Minimum raw p=0.265140797; group Bonferroni p=0.79542239. No result meets the pre-registered mi | inconclusive |
| H6 | 2 | hypothesis | The previously supported wind850→wwv relationship is robust as a nonzero direct conditional one-month lag effect on WWV change, controlling for one-month histories of all indices and calendar month in 1980–2009. · predicts: HAC Wald(1) p<0.025 for the wind850(t−1) coefficient in the WWV change equat | inconclusive |
| H7 | 2 | hypothesis | The previously supported nino34→wind850 relationship is robust as a nonzero direct conditional one-month lag effect on wind850 change, controlling for one-month histories of all indices and calendar month in 1980–2009. · predicts: HAC Wald(1) p<0.025 for the nino34(t−1) coefficient in the wind850 ch | inconclusive |
| T6 | 2 | test | tests H6 with `test_replicate.py`: H6 coefficient=-0.161322079, HAC SE=0.0291713822, Wald1=30.5825437, p=3.19959607e-08; threshold p<0.025 met. | supported |
| T7 | 2 | test | tests H7 with `test_replicate.py`: H7 coefficient=-0.353324622, HAC SE=0.0716284736, Wald1=24.3319219, p=8.10841426e-07; threshold p<0.025 met. | supported |
| D1 | 2 | decision | Episode 2 tested the distinct SOI-as-proxy branch as a group and found it inconclusive, then performed one-lag HAC robustness checks for the two previously supported links; those same-recording checks reinforce those conditional lag associations but are not independent-recording replications. Retain | supported |
| O2 | 2 | observation | build_model.py output: validation variable R2 [0.9494568457 0.8247014949 0.4134375834 0.578592827 ] mean 0.6915471877518213. The listed check output is separately from check(). The HAC p-values printed by build_model.py were wind850→wwv=0.0009974456837913504; wwv→wind850=0.5192374650203342; nino34→w | supported |

Sessions: [s01](20261204-153304-study-climate-structured-0.4-32498-m001-gen-1-test-r0/s01.md) · [s02](20261204-153304-study-climate-structured-0.4-32498-m001-gen-1-test-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 carry-forward

## Coverage ledger / unresolved
- Screened all 12 cross-variable directions using a 3-month lag, month-dummy, all-index conditional regression and HAC Wald tests. These are observational association screens, not interventions; estimates are from a single continuous recording.
- Supported by family-corrected tests: wind850 -> wwv; nino34 -> wind850. Do not generalize these as intervention effects.
- WWV -> nino34 was not significant after controls, but inconclusive rather than absent. Wind850 -> nino34 also inconclusive. SOI and other screened branches were not recorded as individual hypotheses; their screening is exploratory only.
- Candidate ENSO structure to pursue: distinguish shared ENSO history and atmospheric feedback from direct ocean-atmosphere edges; explicitly investigate SOI as a potentially redundant atmospheric proxy and longer delays/nonlinearities.
- Episode 2 should test an unexamined driver class or rival before tuning prediction: e.g. use a blocked/recording-heldout or lagged conditional independence test for the SOI-related edges, and test robustness to seasonality / longer lags. Further validation data are not independent recordings.

## Model / check
- Model is an OLS one-step linear change model, coefficients fitted on 1980-2009. Validation one-step mean R² printed by build_model.py is ~0.692 (check itself is training-only).
- check: training rollout R² 1 step .220 and 10 steps .552; 1 SD / 3 SD pushes remain finite over 10 steps (max move .81 / 1.25 data ranges); 20 equation terms, all 12 graph pairs included.
- Equations are predictive, not edge confirmation. No terms were selectively restricted to the two supported causal associations. Check has not tested validation behavior or intervention correctness.
- Data report: all 432 months complete; raw native layouts parsed, WWV anomaly / 1e14, WPAC ANOMALY section; training 1980-2009, validation 2010-2015.
```
