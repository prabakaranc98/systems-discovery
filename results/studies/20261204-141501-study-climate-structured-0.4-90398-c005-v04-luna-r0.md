# Study: climate · `20261204-141501-study-climate-structured-0.4-90398-c005-v04-luna-r0`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0555 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.750 | – | 0.054 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.092 | 0.054 | 0.750 | – | The fitted monthly change model is a stable first-order linear approximation from the four NOAA indices. Conditional distributed-lag tests support predictive WWV -> Niño 3.4 and wind850 -> Niño 3.4 relationships; graph c |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (5 supported, 1 refuted), 7 tests, 2 decisions; 148 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | columns: recording=single monthly series, t=calendar month index; variables units nino34=degC anomaly, wwv=anomaly/1e14 m3, wind850=m/s anomaly, soi=SOI
months 432 from (1980, 1) to (2015, 12) missing in aligned 0
nino34 range -2.08 2.61 mean/std 0.020671296296296292 0.8551620288913551 missing 0 lag | inconclusive |
| H1 | 1 | hypothesis | Warm-water-volume anomalies have a direct predictive influence on next-month Niño 3.4 changes, beyond the information in recent Niño 3.4, wind850 and SOI history. · predicts: A joint HAC-robust Wald test of WWV's three lagged coefficients in a regression of next-month nino34 change on 3 months of al | inconclusive |
| T1 | 1 | test | tests H1 with `granger.py`: HAC_WWv_to_nino_chi2 4.5488334532581955 df 3 p 0.20797559649645683 n 357 | inconclusive |
| H2 | 1 | hypothesis | Recent west-Pacific trade-wind anomalies carry conditional information about next-month Niño 3.4 changes beyond the other observed indices. · predicts: In the 3-month conditional distributed-lag regression, HAC Wald test for wind850 terms in delta nino34 has p < 0.01. | inconclusive |
| T2 | 1 | test | tests H1 with `granger.py`: HAC_WWv_to_nino_chi2 44.72635817303236 df 3 p 1.0578402670189588e-09 n 357 | supported |
| T3 | 1 | test | tests H2 with `screen.py`: wind850 -> nino34 chi2 15.14484166046378 p 0.0016969632397640278 (among the printed conditional pairwise screens) | supported |
| D1 | 1 | decision | Use a sparse, interpretable linear-in-state one-step update (fitted as a VAR(1) for monthly changes) for this episode. Conditional tests support WWV -> Niño 3.4 and wind850 -> Niño 3.4 predictive edges; the failed initial WWV test used incorrectly indexed lags and was corrected before the supported  | inconclusive |
| H3 | 2 | hypothesis | A nonlinear state-dependent change model predicts ENSO index increments better than a linear VAR(1) out of time within the training era. · predicts: On a chronological 2000–2009 test block, a ridge-regularized quadratic state model trained on 1980–1999 has higher mean change R² than the linear state | inconclusive |
| T4 | 2 | test | tests H3 with `model_explore.py`: Registered quadratic-minus-linear test-block mean R² = -0.012465182568224403 (quadratic 0.22985487272076838; linear at same ridge penalty 0.24232005528899278). | refuted |
| H4 | 2 | hypothesis | Niño 3.4 history carries conditional predictive information for next-month WWV changes after controlling the other three indices' three-month histories. · predicts: The HAC joint Wald test for the three nino34 lag coefficients in the conditional WWV-change regression has p < 0.000833 (12-pair Bonfer | inconclusive |
| T5 | 2 | test | tests H4 with `screen.py`: nino34 -> wwv chi2 30.646555749942987 p 1.0089058112662978e-06; the script also screened the other ordered pairs. | supported |
| H5 | 2 | hypothesis | Niño 3.4 history carries conditional predictive information for next-month SOI changes after controlling the other indices' three-month histories. · predicts: The HAC joint Wald test for the three nino34 lag coefficients in the conditional SOI-change regression has p < 0.000833 (12-pair Bonferroni t | inconclusive |
| T6 | 2 | test | tests H5 with `screen.py`: nino34 -> soi chi2 32.70264435308715 p 3.7210112134779363e-07. | supported |
| D2 | 2 | decision | The first episode's linear OLS update had a disappointing validation score, and the within-training chronological comparison found no quadratic gain. I will retain a compact linear state-update architecture, but test ridge shrinkage against OLS on several forward-only training-era blocks before choo | inconclusive |
| H6 | 2 | hypothesis | Ridge shrinkage improves linear state-change prediction over unregularized OLS across forward-held-out blocks in the training era. · predicts: Mean equal-variable R² averaged across the three forward test blocks will be higher for ridge alpha=10 than OLS alpha=0. | inconclusive |
| T7 | 2 | test | tests H6 with `ridge_test.py`: Block mean R² differences ridge10 minus OLS were 0.0018735537575683692 (origin 120), 0.01595658078334683 (origin 180), and 0.013421863127787148 (origin 240); registered mean difference = 0.010417332556234116. | supported |

Sessions: [s01](20261204-141501-study-climate-structured-0.4-90398-c005-v04-luna-r0/s01.md) · [s02](20261204-141501-study-climate-structured-0.4-90398-c005-v04-luna-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes (ENSO)

- Carried forward episode 1 observation and tests; no re-parsing needed. Parsed/aligned data are 432 monthly points 1980-2015, variables [nino34, wwv, wind850, soi]. Training 1980-2009 only.
- Existing HAC conditional 3-lag screens: WWV -> Niño change p=1.06e-9 and wind850 -> Niño change p=.00170 (H1/H2); interpreted as conditional predictive evidence, not intervention causality.
- Episode 2 added Bonferroni-controlled (12 ordered pairs, alpha .000833) screens. nino34 -> wwv p=1.0089e-6 and nino34 -> soi p=3.7210e-7, both supported as conditional predictive links (H4/H5). Other screen p values appear in screen.py. Non-significance does not establish absence.
- Nonlinear polynomial degree 2 failed to beat linear on forward test 2000-09 (mean R2 difference -0.01247; H3/T4). Linear ridge alpha=10 exceeded OLS by mean +0.01042 R2 over three forward training-era blocks (H6/T7); caveat: one series, short blocks, modest tuning.
- Submitted model is a ridge-regularized linear change equation from all 359 training transitions, alpha=10; no explicit seasonal or nonlinear terms. Pre-submit check: training change R2 .232 one step, .550 10-step rollout; largest 10-step movement 0.81 data range under 1SD push, 1.23 ranges under 3SD. 20 equation terms, all 12 graph pairs ranked.
- Current validation R2 unavailable this episode (submission needed). Episode 1 VAR OLS scored .0921, below stated .155 VAR(1) reference; ridge tested in-sample forward blocks only, do not assume it fixes held-out regime shift.
- Future work if possible: inspect validation score only after a principled single submission; distinguish score mismatch from regime shift; use additional forward-origin folds, robust HAC/block bootstrap and physically informed seasonality/lagged-state modeling if interface allows. Do not equate Granger screens with direct causal edges; tests condition on measured histories but leave common forcing possible.
```
