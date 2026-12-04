# Study: climate · `20261204-153304-study-climate-structured-0.4-32487-m001-root-test-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0562 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1998818, Requested 19674. Please try again in 555ms. Visit

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.833 | – | 0.054 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.092 | 0.054 | 0.833 | – | A stable linear first-order conditional change law is the best-supported parsimonious predictor. Training-only checks favored linearity over the tested quadratic and cubic expansions and found no practically meaningful r |

## Discovery trace (lab notebook)

1 observations, 15 hypotheses (5 supported, 3 refuted, 7 inconclusive), 15 tests, 1 decisions; 174 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed NOAA annual 12-month tables and wwv.dat date/volume/anomaly columns; selected wpac850's ANOMALY section, converted WWV anomaly from m^3 to 1e14 m^3, aligned monthly from 1980 onward. 432 complete months 1980-01 through 2015-12, 360 train and 72 validation; no missing values in common range. V | inconclusive |
| H1 | 1 | hypothesis | WWV anomalies have a lagged predictive effect on Niño 3.4 changes, conditional on three months of history of all four indices. · predicts: A joint Newey-West HAC Wald test of the three WWV lag coefficients in a train-only Δnino regression gives p<0.0025. | inconclusive |
| H2 | 1 | hypothesis | Niño 3.4 anomalies have a lagged predictive effect on western Pacific wind changes, conditional on three months of history of all four indices. · predicts: A joint Newey-West HAC Wald test of the three nino lag coefficients in a train-only Δwind regression gives p<0.0025. | inconclusive |
| H3 | 1 | hypothesis | Niño 3.4 anomalies have a lagged predictive effect on SOI changes, conditional on three months of history of all four indices. · predicts: A joint Newey-West HAC Wald test of the three nino lag coefficients in a train-only ΔSOI regression gives p<0.0025. | inconclusive |
| H4 | 1 | hypothesis | SOI has a lagged predictive effect on Niño 3.4 changes, conditional on three months of history of all four indices. · predicts: A joint Newey-West HAC Wald test of the three SOI lag coefficients in a train-only Δnino regression gives p<0.0025. | inconclusive |
| T1 | 1 | test | tests H1 with `granger_test.py`: HAC Wald chi2(df=3)=47.7902, p=2.35999e-10; lag coefficients [0.1303,-0.0356,-0.0361]. | supported |
| T2 | 1 | test | tests H2 with `granger_test.py`: HAC Wald chi2(df=3)=4.73399, p=0.192344; lag coefficients [-0.1520,-0.0029,-0.0226]. | inconclusive |
| T3 | 1 | test | tests H3 with `granger_test.py`: HAC Wald chi2(df=3)=33.0034, p=3.21538e-7; lag coefficients [-0.5705,-0.4546,0.2062]. | supported |
| T4 | 1 | test | tests H4 with `granger_test.py`: HAC Wald chi2(df=3)=5.28262, p=0.152234; lag coefficients [-0.0322,0.0078,0.0022]. | inconclusive |
| H5 | 1 | hypothesis | Quadratic state interactions in the one-month change law improve predictions over a linear VAR(1) when evaluated on forward-held-out chunks of the training period. · predicts: Across three contiguous forward-chaining train-only validation blocks, quadratic polynomial Δ-state regression increases mea | inconclusive |
| T5 | 1 | test | tests H5 with `nonlinear_cv.py`: mean_linear=0.308035; mean_quadratic=0.264932; mean_delta_r2_improvement=-0.0431031. | refuted |
| D1 | 2 | decision | Episode 2 strategy: retain the existing properly aligned NOAA data report and conditional-HAC findings; do not redo them. H5 gives no support for quadratic dynamics, so focus on whether parsimonious lagged linear dynamics improve genuine forward prediction, and screen the previously untested ordered | inconclusive |
| H6 | 2 | hypothesis | Cubic state dependence in the one-month change law improves forward-held-out prediction beyond a linear VAR(1). · predicts: Across three chronological train-only forward folds, a standardized degree-3 polynomial ridge model will improve equally averaged pooled change R² over linear VAR(1) by more th | inconclusive |
| T6 | 2 | test | tests H6 with `cubic_cv.py`: folds=[(1997,2000, linear=[0.3805,0.5617,0.1638,0.2868], cubic=[0.1619,-4.1558,0.0488,-0.5882], delta=-1.4815), (2001,2004, linear=[0.1992,0.2101,0.3410,0.3919], cubic=[0.0405,0.2967,0.0612,0.4070], delta=-0.0842), (2005,2009, linear=[0.2021,0.3744,0.1376,0.4471], cubic= | refuted |
| H7 | 2 | hypothesis | Niño 3.4 has a lagged predictive effect on WWV changes conditional on three months of all four indices. · predicts: Three lagged Niño 3.4 coefficients in the WWV-change regression jointly have HAC Wald p<0.00625. | inconclusive |
| H8 | 2 | hypothesis | WWV has a lagged predictive effect on wind850 changes conditional on three months of all four indices. · predicts: Three lagged WWV coefficients in the wind850-change regression jointly have HAC Wald p<0.00625. | inconclusive |
| H9 | 2 | hypothesis | WWV has a lagged predictive effect on SOI changes conditional on three months of all four indices. · predicts: Three lagged WWV coefficients in the SOI-change regression jointly have HAC Wald p<0.00625. | inconclusive |
| H10 | 2 | hypothesis | Wind850 has a lagged predictive effect on Niño 3.4 changes conditional on three months of all four indices. · predicts: Three lagged wind850 coefficients in the Niño-change regression jointly have HAC Wald p<0.00625. | inconclusive |
| H11 | 2 | hypothesis | Wind850 has a lagged predictive effect on WWV changes conditional on three months of all four indices. · predicts: Three lagged wind850 coefficients in the WWV-change regression jointly have HAC Wald p<0.00625. | inconclusive |
| H12 | 2 | hypothesis | Wind850 has a lagged predictive effect on SOI changes conditional on three months of all four indices. · predicts: Three lagged wind850 coefficients in the SOI-change regression jointly have HAC Wald p<0.00625. | inconclusive |
| H13 | 2 | hypothesis | SOI has a lagged predictive effect on WWV changes conditional on three months of all four indices. · predicts: Three lagged SOI coefficients in the WWV-change regression jointly have HAC Wald p<0.00625. | inconclusive |
| H14 | 2 | hypothesis | SOI has a lagged predictive effect on wind850 changes conditional on three months of all four indices. · predicts: Three lagged SOI coefficients in the wind850-change regression jointly have HAC Wald p<0.00625. | inconclusive |
| T7 | 2 | test | tests H7 with `allpairs.py`: nino34->wwv: HAC Wald chi2(3)=33.0026, p=3.216604823077024e-07 | supported |
| T8 | 2 | test | tests H8 with `allpairs.py`: wwv->wind850: HAC Wald chi2(3)=10.5109, p=0.01468719298246319 | inconclusive |
| T9 | 2 | test | tests H9 with `allpairs.py`: wwv->soi: HAC Wald chi2(3)=2.68435, p=0.44289393237336794 | inconclusive |
| T10 | 2 | test | tests H10 with `allpairs.py`: wind850->nino34: HAC Wald chi2(3)=15.6981, p=0.0013075831691454736 | supported |
| T11 | 2 | test | tests H11 with `allpairs.py`: wind850->wwv: HAC Wald chi2(3)=40.7878, p=7.253106525797755e-09 | supported |
| T12 | 2 | test | tests H12 with `allpairs.py`: wind850->soi: HAC Wald chi2(3)=2.93057, p=0.40245441018126704 | inconclusive |
| T13 | 2 | test | tests H13 with `allpairs.py`: soi->wwv: HAC Wald chi2(3)=5.87657, p=0.11777240363242165 | inconclusive |
| T14 | 2 | test | tests H14 with `allpairs.py`: soi->wind850: HAC Wald chi2(3)=2.33669, p=0.50552947685839 | inconclusive |
| H15 | 2 | hypothesis | A modestly regularized VAR(1) improves forward-held-out change prediction over unregularized VAR(1), indicating coefficient variance harms generalization. · predicts: Across the three prespecified forward train-only folds, standardized-feature ridge VAR(1) (alpha=1, intercept unpenalized) improves t | inconclusive |
| T15 | 2 | test | tests H15 with `ridge_cv.py`: fold deltas ridge-minus-OLS equal-weighted R2: 0.0005590842, -0.0005900715, 0.0004651419; mean_delta_r2=0.00014471817295246456 | refuted |

Sessions: [s01](20261204-153304-study-climate-structured-0.4-32487-m001-root-test-r0/s01.md) · [s02](20261204-153304-study-climate-structured-0.4-32487-m001-root-test-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes — ENSO indices

## What I learned
- NOAA parsing details: nina34.anom.data and soi.data are annual rows with year + 12 months; wwv.dat is YYYYMM, volume, anomaly, with anomaly converted from m^3 to 1e14 m^3; wpac850.txt has ORIGINAL, ANOMALY, and other sections, so explicitly select the ANOMALY table. Aligned data are complete from 1980-01 to 2015-12 (360 train, 72 validation).
- All series are persistent, especially nino34 and wwv. Raw lagged correlations can be misleading due to persistence and ENSO-wide co-movement.
- Three-lag conditional Granger tests of differences with Newey-West HAC (bandwidth 6) found evidence for wwv -> nino34 (p=2.36e-10) and nino34 -> soi (p=3.22e-7). Candidate nino34 -> wind850 and soi -> nino34 tests did not reach significance; do not interpret this as evidence of no effect.
- Quadratic features did not improve forward-chaining train-only prediction; the quadratic-vs-linear mean R² difference was -0.043. Linear VAR(1)-style change fit was retained.
- Training-only check of linear current-state change law: one-step change R²=0.220; 10-step rollout R²=0.551. 3-SD push caused a move 1.25 times data range over 10 steps (check was moderate, not disastrous). Check noticed self-edges inflate graph list: self links removed; graph now lists the 12 non-self ordered pairs.

## Next episode agenda
- Start from the exact NOAA parser and report script, confirm month coverage and units before any inference.
- Use more conditional lag tests to screen other directed links; robustly correct for serial correlation and multiple comparisons. Treat nonsignificance as inconclusive, not absence.
- Try alternate lag windows / bootstrap or blocked out-of-sample checks; evaluate whether contemporaneous VAR(1) or simple state-change model generalizes without instability.
- Use check before submission, inspect graph coverage/pair semantics, then submit only after the required model files are ready.
```
