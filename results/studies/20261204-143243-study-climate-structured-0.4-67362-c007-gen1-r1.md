# Study: climate · `20261204-143243-study-climate-structured-0.4-67362-c007-gen1-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0580 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.889 | – | 0.054 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.092 | 0.054 | 0.889 | – | The monthly indices show strongly persistent ENSO dynamics. Conditional VAR(2) tests with lagged full-state controls and HAC uncertainty support WWV(t-1)→Niño 3.4(t) and wind850(t-1)→WWV(t) predictive associations, with  |

## Discovery trace (lab notebook)

1 observations, 9 hypotheses (3 supported, 6 inconclusive), 9 tests, 2 decisions; 157 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed the native NOAA formats: annual year+12-month Niño and SOI tables with -99.99 missing codes; WWV YYYYMM rows using the third (anomaly) field divided by 1e14; and only the wpac850 ANOMALY section (not ORIGINAL). The four series align continuously for all 432 months 1980-01 through 2015-12. Niñ | inconclusive |
| H1 | 1 | hypothesis | WWV has a nonzero conditional lag-1 linear predictive coefficient for next-month Niño 3.4 after controlling both lag-1 and lag-2 values of all four indices and an intercept, in the 1980–2009 interval. · predicts: The Newey–West HAC two-sided p-value for the WWV lag-1 coefficient in the Niño VAR(2) r | inconclusive |
| H2 | 1 | hypothesis | West-Pacific wind has a nonzero conditional lag-1 linear predictive coefficient for next-month WWV anomaly after controlling both lag-1 and lag-2 values of all four indices and an intercept, in 1980–2009. · predicts: The HAC p-value for wind(t-1) in the WWV VAR(2) regression is below the familywise  | inconclusive |
| H3 | 1 | hypothesis | SOI has a nonzero conditional lag-1 linear predictive coefficient for next-month west-Pacific wind after controlling both lag-1 and lag-2 values of all four indices and an intercept, in 1980–2009. · predicts: The HAC p-value for SOI(t-1) in the wind850 VAR(2) regression is below the familywise Bonfe | inconclusive |
| T1 | 1 | test | tests H1 with `test_edges.py`: WWV->nino34 train_beta=0.14789327 train_t=5.19280 train_p=3.5269418e-07 validation_beta=0.22952258 validation_t=3.52460 validation_p=0.00079615989. Positive train and validation lag-1 coefficients; training p passes Bonferroni criterion. | supported |
| T2 | 1 | test | tests H2 with `test_edges.py`: wind850->wwv train_beta=-0.19127770 train_t=-5.64358 train_p=3.4504922e-08 validation_beta=-0.24032146 validation_t=-3.85760 validation_p=0.00027181015. Negative train and validation coefficients; training p passes Bonferroni criterion. | supported |
| T3 | 1 | test | tests H3 with `test_edges.py`: soi->wind850 train_beta=-0.06060688 train_t=-1.44752 train_p=0.14864968 validation_beta=-0.02726255 validation_t=-0.32190 validation_p=0.7485943. Does not meet training p<0.0167 criterion; no effect is established. | inconclusive |
| D1 | 1 | decision | Coverage ledger for episode 1: tested conditional VAR(2) branches WWV→Niño (H1/T1, supported, positive lag-1 association) and wind850→WWV (H2/T2, supported, negative association); SOI→wind850 (H3/T3, inconclusive, not an absence). Other nine directed non-self pairs are untested. Screening cross-lag  | inconclusive |
| D2 | 1 | decision | Ran truth-free checks before submission: mean training rollout-change R² was 0.220 at 1 step and 0.551 at 10 steps; 1-SD pushes moved at most 0.82 data ranges and 3-SD pushes 1.25 ranges over 10 steps; 20 equation terms; all 12 ordered pairs listed. Limitations: rollout metric is training-only and n | inconclusive |
| H4 | 2 | hypothesis | Niño 3.4 has a nonzero conditional lag-1 linear predictive coefficient for next-month SOI, controlling lag-1 and lag-2 values of all four indices; this is a direct conditional predictive association, not an intervention-identified cause. · predicts: In the untouched 2010–2015 validation segment, the | inconclusive |
| H5 | 2 | hypothesis | WWV has a nonzero conditional lag-1 linear predictive coefficient for next-month west-Pacific wind, controlling lag-1 and lag-2 values of all four indices; this is a direct conditional predictive association, not an intervention-identified cause. · predicts: In the untouched 2010–2015 validation seg | inconclusive |
| H6 | 2 | hypothesis | Niño 3.4 has a nonzero conditional lag-1 linear predictive coefficient for next-month west-Pacific wind, controlling lag-1 and lag-2 values of all four indices; this is a direct conditional predictive association, not an intervention-identified cause. · predicts: In the untouched 2010–2015 validatio | inconclusive |
| T4 | 2 | test | tests H4 with `test_episode2.py`: Validation VAR(2), n=70: nino34→soi beta=-0.74728995, HAC t=-0.950741, p=0.3453689353; family_min_p=0.01789936254. | inconclusive |
| T5 | 2 | test | tests H5 with `test_episode2.py`: Validation VAR(2), n=70: wwv→wind850 beta=-0.57011256, HAC t=-2.431343, p=0.01789936254; family_min_p=0.01789936254. | inconclusive |
| T6 | 2 | test | tests H6 with `test_episode2.py`: Validation VAR(2), n=70: nino34→wind850 beta=0.47488103, HAC t=1.121316, p=0.266409431; family_min_p=0.01789936254. | inconclusive |
| H7 | 2 | hypothesis | West-Pacific wind has a nonzero conditional lag-1 linear predictive coefficient for next-month Niño 3.4, controlling lag-1 and lag-2 values of all four indices; this is predictive directionality, not identified intervention causation. · predicts: Validation-only HAC p-value is below 0.0167 under a t | inconclusive |
| H8 | 2 | hypothesis | SOI has a nonzero conditional lag-1 linear predictive coefficient for next-month Niño 3.4, controlling lag-1 and lag-2 values of all four indices; it is distinct from the tested Niño-to-SOI direction. · predicts: Validation-only HAC p-value is below 0.0167 under a three-edge Bonferroni correction. | inconclusive |
| H9 | 2 | hypothesis | WWV has a nonzero conditional lag-1 linear predictive coefficient for next-month SOI, controlling lag-1 and lag-2 values of all four indices. · predicts: Validation-only HAC p-value is below 0.0167 under three-edge Bonferroni correction; this would establish conditional prediction but not an interve | inconclusive |
| T7 | 2 | test | tests H7 with `test_episode2.py`: Validation VAR(2), n=70: wind850→nino34 beta=-0.13411600, HAC t=-4.984710, p=5.140071324e-06; family_min_p=5.140071324e-06 (printed family minimum across six screened tests). | supported |
| T8 | 2 | test | tests H8 with `test_episode2.py`: Validation VAR(2), n=70: soi→nino34 beta=-0.03061803, HAC t=-2.054257, p=0.04410506052; family_min_p=5.140071324e-06 across six tests. | inconclusive |
| T9 | 2 | test | tests H9 with `test_episode2.py`: Validation VAR(2), n=70: wwv→soi beta=0.15476159, HAC t=0.265984, p=0.7911199704; family_min_p=5.140071324e-06 across six tests. | inconclusive |

Sessions: [s01](20261204-143243-study-climate-structured-0.4-67362-c007-gen1-r1/s01.md) · [s02](20261204-143243-study-climate-structured-0.4-67362-c007-gen1-r1/s02.md)

## The agent's notes at the end

```
prove prediction if feasible without sacrificing causal-evidence integrity.

## Episode 2 agenda / unresolved coverage ledger
- 2 supported conditional associations: WWV→nino34; wind850→WWV.
- 1 inconclusive conditional association: soi→wind850.
- Nine untested non-self ordered pairs (must not call absent): nino34→wwv, nino34→wind850, nino34→soi, wwv→wind850, wwv→soi, wind850→nino34, wind850→soi, soi→nino34, soi→wwv.
- Prioritize different branches/rivals before tuning prediction: investigate Niño→wind and Niño→SOI versus SOI→wind; then other untested directions, using conditional effects with lagged full-state controls, uncertainty robust to serial dependence, and a recording/time split for confirmation where possible. Explicitly account for the short validation period and multiple testing. Do not use observational conditional Granger evidence as proof of intervention causality.

## Episode 2 update (2025-ENSO study)
- Continued the coverage plan; tests used the 2010–2015 holdout (70 responses, VAR(2) controlling all four variables at lags 1 and 2; HAC lag 3). The planned family threshold was p<.0167.
- H4 nino34→soi: beta=-0.7473, p=.34537, inconclusive. H5 wwv→wind850: beta=-.5701, p=.017899, just above multiplicity threshold, inconclusive (not absent). H6 nino34→wind850: beta=.4749, p=.26641, inconclusive.
- H7 wind850→nino34: beta=-.13412, p=5.14e-6, supported as conditional lagged predictive association in the held-out segment. It is not intervention evidence; shared forcing/model misspecification remain.
- H8 soi→nino34: beta=-.03062, p=.04411, inconclusive under multiplicity correction. H9 wwv→soi: beta=.15476, p=.79112, inconclusive. Non-significance does not establish absence.
- The three initial tests (H4–H6) were selected from untested branches and tested on validation; the subsequent H7–H9 batch was also a group of three. HAC addresses short-range residual autocorrelation but not common causes, nonstationarity, or limited power. Only tested/prespecified conditional coefficients are discussed; evidence is predictive, not interventional.
- Graph retains all 12 non-self pairs (no verified absences); scores for H1 WWV→nino34, H2 wind850→WWV, H7 wind850→nino34 raised as the supported pairs; untested/inconclusive pairs remain provisional.
- Truth-free check of current model: training rollout-change R² .220 at 1 step, .551 at 10; 1 SD push largest movement .82 data range, 3 SD .1.25 ranges; 20 equation terms, all 12 graph pairs. Good rollout scores are training diagnostics only, not causal verification. No second submission was made in this episode.
- Next: secure confirmation of the three supported conditional associations on independent recordings/another method; investigate all still untested directions, especially nino34→wwv, wind850→soi, soi→wwv, and improve holdout prediction without using validation for fitting. Explore nonlinear/regime-dependent responses and report uncertainty; do not call the current inconclusive results absences.
```
