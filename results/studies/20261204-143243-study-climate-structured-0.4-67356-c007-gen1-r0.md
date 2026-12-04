# Study: climate · `20261204-143243-study-climate-structured-0.4-67356-c007-gen1-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0586 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | – | 0.212 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.155 | 0.212 | 1.000 | – | Use a fitted linear one-month change model for predictive equations, with tested conditional lagged predictive evidence (not intervention causality) for WWV→Niño, Niño→WWV, and wind850→Niño, supported by H1, H3, and H4.  |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (3 supported, 1 inconclusive), 4 tests, 1 decisions; 138 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed the raw NOAA formats, aligning 432 monthly observations from 1980–2015. Annual files contain year + 12 months; WWV is YYYYMM with anomaly column converted by /1e14; wind is specifically the second ANOMALY table (not ORIGINAL nor trailing duplicate table); SOI/Niño missing sentinels accounted  | inconclusive |
| H1 | 1 | hypothesis | WWV anomaly at month t has a direct conditional linear effect on next-month Niño 3.4 change, after controlling for Niño, wind and SOI at t (a first-order state-conditioned predictive effect; not by itself proof of intervention causality). · predicts: The coefficient of WWV(t) in a regression of ΔNiñ | inconclusive |
| H2 | 2 | hypothesis | SOI at month t has a direct conditional linear effect on next-month Niño 3.4 change, conditional on all four indices at t, in the 1980–2009 training period. · predicts: The SOI coefficient in ΔNiño(t+1) regressed on intercept and all four current indices is nonzero with two-sided Newey–West HAC infe | inconclusive |
| T1 | 2 | test | tests H1 with `test_wwv_nino.py`: Training β=0.07857, HAC p=3.79e-11; held-out 2010–2015 β=0.15224, HAC p=3.786e-05, both positive. Corrected the transition alignment in the standalone script (359 transitions for 360 states). | supported |
| T2 | 2 | test | tests H2 with `test_soi_nino.py`: SOI→Niño β=-0.03240, raw HAC p=0.01681; Holm adjusted across the 12 non-self directed coefficients p=0.08406. The threshold was not met, so the test does not decide existence. | inconclusive |
| H3 | 2 | hypothesis | Niño 3.4 at month t has a direct conditional linear effect on next-month WWV change, conditional on all four indices at t, in the held-out 2010–2015 period. · predicts: The Niño coefficient in ΔWWV(t+1) is nonzero by Newey–West HAC inference and survives Holm correction across the 12 non-self coeffi | inconclusive |
| H4 | 2 | hypothesis | West Pacific wind anomaly at month t has a direct conditional linear effect on next-month Niño 3.4 change, conditional on all four indices at t, in the held-out 2010–2015 period. · predicts: The wind coefficient in ΔNiño(t+1) is nonzero by Newey–West HAC inference and survives Holm correction across | inconclusive |
| T3 | 2 | test | tests H3 with `test_validation_edges.py`: Validation Niño→WWV β=-0.37043, raw HAC p=9.19e-7; Holm adjusted over all 12 non-self coefficients p=1.1033e-5. | supported |
| T4 | 2 | test | tests H4 with `test_validation_edges.py`: Validation wind→Niño β=-0.06147, raw HAC p=1.2884e-6; Holm adjusted across all 12 non-self coefficients p=1.4173e-5. | supported |
| D1 | 2 | decision | Episode 2 prioritizes closure of the inherited WWV→Niño conditional-effect test, then follows a distinct atmospheric/pressure-side branch (wind→Niño, and SOI→Niño as a competing measured driver), and a reverse ocean-memory branch (Niño→WWV). A training-only 12-edge HAC screen was used to control the | inconclusive |
| O2 | 2 | observation | The full four-variable linear change model fit on 1980–2009 scored validation Δ-state R² per variable [0.313, 0.241, -0.113, 0.179] (mean 0.155), comparable to the supplied VAR(1) reference. A diagonal own-lag model scored mean -0.207 and persistence approximately -0.001. Wind target is poorly predi | inconclusive |

Sessions: [s01](20261204-143243-study-climate-structured-0.4-67356-c007-gen1-r0/s01.md) · [s02](20261204-143243-study-climate-structured-0.4-67356-c007-gen1-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 carry-forward notes (ENSO)

## Data ingestion / observation
- `observe.py` is the reproducible data report. It reads NOAA raw files and reports 432 complete aligned months, 1980–2015, ranges, units, lag-1 autocorrelation and lagged cross-correlations.
- Wind is tricky: `wpac850.txt` has ORIGINAL, ANOMALY, and a later repeated table. Use only the ANOMALY table (0-based lines 46:82, corresponding to 1980–2015; this deliberate line slice should be rechecked against headers). WWV uses the third/anomaly column divided by 1e14. Annual files are year plus 12 months. No missing values in chosen interval.
- Training 1980–2009 (360 observations); validation 2010–2015 (72 observations).
- High persistence: lag-1 ACF nino34=.948, wwv=.944, wind850=.701, soi=.681. Raw lagged associations are not direct effects.

## Hypothesis/testing status
- H1 in `lab.jsonl`: test a first-order conditional linear predictive effect of WWV(t) on ΔNiño(t+1), conditioning on all four state variables at t, with validation HAC p<.05 and same direction as train.
- `test_wwv_nino.py` was just written but its first execution FAILED before calculating any statistic due to an off-by-one design matrix: used `rows[:-1]` with an intercept of length n, while target diff has length n-1. No result or verdict exists. Fix design matrix as intercept plus `rows[:-1]`, and target `rows[1:,0]-rows[:-1,0]`; both then length n-1. Rerun standalone and record result if possible. Do not treat failed run as evidence.
- No graph edge decided. Do not claim any causal edge from the raw correlations.

## Episode 2 agenda / coverage ledger
- First complete and record the H1 test or explicitly mark inconclusive. Validation is only 72 monthly points, so HAC inference is weak; model is conditional observational evidence, not intervention proof.
- Then test another driver class/branch before tuning: a pre-registered conditional effect involving wind850 or SOI (consider wind -> nino34 / nino34 -> wind with lags and controls), preferably recording-held-out confirmation. Include own lags and other indices; use error control if screening multiple edges.
- Untested pairs: all 12 directed non-self pairs among nino34, wwv, wind850, soi. Screen only to prioritize, do not infer absences from low score. Untested branches especially wind/SOI roles, WWV/SOI, and reverse directions remain unresolved.
- Build simple, stable one-step dynamical equations from training, then run `check` before submission. Compare persistence and VAR(1), inspect multi-step rollouts and 1/3 SD pushes. Do not convert fitted equation terms into causal graph claims.
```
