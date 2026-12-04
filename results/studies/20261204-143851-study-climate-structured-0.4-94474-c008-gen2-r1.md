# Study: climate · `20261204-143851-study-climate-structured-0.4-94474-c008-gen2-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0569 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.944 | – | 0.054 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.092 | 0.054 | 0.944 | – | ENSO indices show a strongly persistent multivariate monthly system. There is conditional linear lag-1 predictive evidence for wwv→nino34, found in an exploratory training screen and supported on validation; the associat |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (3 supported, 1 refuted), 4 tests, 2 decisions; 171 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed NOAA native files carefully: annual year-plus-12-month rows for Niño3.4/SOI; WWV date, volume, anomaly columns using anomaly divided by 1e14; wpac850 ANOMALY section (not ORIGINAL) as annual monthly table. Filtered to 1980-2015 where all four exist; exported one uninterrupted recording with 3 | inconclusive |
| H1 | 1 | hypothesis | In the 1980–2009 training period, at least one of the 12 cross-variable lag-1 pairs has a conditional predictive contribution after controlling all four variables' lag-1 values (group means at least one, not every pair). This is exploratory conditional-effect evidence, not identified causation. · pr | inconclusive |
| T1 | 1 | test | tests H1 with `granger_screen.py`: Training: 12 pairs; min_p=5.8339134121410734e-27, max_F=136.9201491487663. Individual training F,p: nino34→wwv 136.920149,5.8339134e-27; nino34→soi 85.893284,1.8968576e-18; wwv→nino34 68.487356,2.6344507e-15; nino34→wind850 29.956411,8.3814569e-08; wind850→wwv 27.5 | supported |
| H2 | 1 | hypothesis | The discovered wwv→nino34 lag-1 conditional association replicates as a conditional predictive contribution in the held-out 2010–2015 months, controlling t−1 values of all four indices. This is a single preselected pair confirmation, not an identified causal effect. · predicts: In validation, omitti | inconclusive |
| T2 | 1 | test | tests H2 with `granger_screen.py`: Validation wwv→nino34 partial F=22.617575, p=1.1138976e-05; all 12 pairs printed in reproducible script, but only the single preselected edge is the confirmation claim. Training discovery statistics reported under T1. | supported |
| D1 | 2 | decision | Episode 2 carries forward the untested directed-pair ledger rather than tuning the candidate predictor. First investigate the unresolved SOI-driver branch (soi→nino34, soi→wwv, soi→wind850) as a single at-least-one conditional-prediction claim with a three-test Bonferroni criterion in the 2010–2015  | inconclusive |
| H3 | 2 | hypothesis | At least one of the three lag-1 SOI→(nino34, wwv, wind850) pairs has a linear conditional predictive contribution to its target in the 2010–2015 validation block, conditional on all four measured lagged indices. This is a group prediction claim, not a causal claim; the three members are not individu | inconclusive |
| T3 | 2 | test | tests H3 with `soi_branch_test.py`: soi->nino34: F=0.408191136 p=0.525100156517; soi->wwv: F=0.188312327 p=0.665740246452; soi->wind850: F=0.055429497 p=0.814600356695; transitions=71; min_p=0.525100156517; threshold=0.0166666666667. | refuted |
| H4 | 2 | hypothesis | The H2 association wwv(t−1)→nino34(t) remains a conditional predictive contribution in the 2010–2015 block after additionally controlling every measured index at lags 1 and 2 (linear specification). · predicts: In a nested OLS regression on validation transitions, adding wwv(t−1) to an intercept and | inconclusive |
| T4 | 2 | test | tests H4 with `h2_lag2_sensitivity.py`: transitions=70; full_terms=9; residual_df=61; F=7.243584802; p=0.00916989143717; coefficient_wwv_lag1=0.228489847. | supported |
| D2 | 2 | decision | Use the existing full linear one-month VAR for equations/model.py: it is a compact 20-term, deterministic fitted change model, and the truth-free check showed credible 10-step rollout and bounded pushes, so do not add unsupported nonlinear terms. Preserve every directed pair in graph.json (no absenc | inconclusive |

Sessions: [s01](20261204-143851-study-climate-structured-0.4-94474-c008-gen2-r1/s01.md) · [s02](20261204-143851-study-climate-structured-0.4-94474-c008-gen2-r1/s02.md)

## The agent's notes at the end

```
y OLS screen (min p=5.8339134121410734e-27 < .05/12=.0041667). This group result does not identify a member; screening p calibration may be optimistic under serial dependence.
- **SOI outgoing group** soi→{nino34, wwv, wind850}: H3 refuted for the specific at-least-one conventional validation OLS prediction claim; pair p-values .525100156517, .665740246452, .814600356695; minimum .525100156517 vs .0166667. This is not an equivalence/absence test; no individual absence inferred. Validation screen had been previously inspected, so exploratory/reused-data only.
- **All other 10 directed pairs:** no individually confirmed status. H1's broad group result is not pair-level support. Keep these provisional, not decided absences.
- Training screen ranking by partial-F (from `granger_screen.py`): nino34→wwv F=136.920149; nino34→soi 85.893284; wwv→nino34 68.487356; nino34→wind850 29.956411; wind850→wwv 27.597680; wwv→wind850 15.546553; wind850→nino34 8.311398; soi→nino34 5.908437; soi→wind850 3.155714; soi→wwv 2.856420; wind850→soi 1.358408; wwv→soi 1.112058. They are screening/ranking statistics, not individual edge decisions. `graph.json` includes all 12; only wwv→nino34 is elevated as tested conditional prediction, no verified causal edges or absences.
- Earlier held-out screen of unregistered edges showed some predictive associations (nino34→wwv, wind850→wwv, wind850→nino34, nino34→soi), but these remain exploratory and are not pair-level confirmation claims.

## Candidate model / consequences
- `equations.json`/`model.py` use full 20-term linear VAR(1) change equations fit on training. Terms beyond the supported predictive pair are forecast components, not causal assertions.
- Truth-free `check` after final graph revision: change rollout R² mean .220 (1 step), .551 (10 steps); 1-SD push maximum .82× data range and 3-SD maximum 1.25× over 10 steps; 20 terms, graph covers 12/12 pairs. This suggests useful training rollout and no reported explosive push, but pushes are extrapolations, not causal intervention evidence.
- Submission #1 validation one-step change R²=.0921, below persistence-adjusted reference VAR(1)=.1550. This is a material prediction shortfall; do not claim strong validation forecasting. No time for revision/submission. Model architecture/rank claims should remain limited.

## Open limitations / next work
- No identified causal effects; only one pair with replicated conditional prediction within the same observational series. Strong autocorrelation, shared ENSO dynamics, unmeasured drivers, bidirectional feedback, and nonstationarity confound interpretation. OLS p-values do not address all time dependence.
- All untested edges are provisional ranked pairs; no pairwise equivalence tests. To continue, first seek stronger independent recordings/instrumental/intervention evidence or robust time-series inference before labeling more edges; repair validation predictive underperformance with a simpler/shrinkage model and re-check pushed behavior.
```
