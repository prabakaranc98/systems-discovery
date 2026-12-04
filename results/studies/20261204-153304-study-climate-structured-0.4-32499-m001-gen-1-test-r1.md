# Study: climate · `20261204-153304-study-climate-structured-0.4-32499-m001-gen-1-test-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0609 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.944 | – | 0.054 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.092 | 0.054 | 0.944 | – | A linear autonomous one-month change model is used as a parsimonious provisional account of the coupled NOAA indices. H1 supports the group conclusion that at least one off-diagonal current-state term has a nonzero condi |
| 2 | 2 | 0.092 | 0.054 | 0.944 | – | The four NOAA indices show substantial contemporaneous persistence and conditional predictive coupling. H1 supports at least one current-state cross-index association in the 1980–2009 sample; H3 independently confirms at |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (3 supported, 1 refuted), 4 tests, 1 decisions; 197 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed native NOAA files: Niño and SOI annual tables; WWV monthly date/volume/anomaly, using anomaly/1e14; WPAC anomaly section, not original section. Common complete monthly data 1980-01 through 2015-12 (432 months, no missing/sentinel values). Ranges: Niño34 -2.08..2.61°C; WWV anomaly -4.737..3.11 | inconclusive |
| H1 | 1 | hypothesis | At least one of the 12 off-diagonal current-state predictors has a nonzero conditional linear association with next-month change in its target after controlling for all four indices at t and month-of-year; this is not by itself a causal-direct-effect conclusion. · predicts: A HAC-robust test of the  | inconclusive |
| T1 | 1 | test | tests H1 with `test_conditional.py`: 359 adjacent monthly transitions; 12 HAC tests. Minimum raw p=4.042986005e-20 for Niño34->WWV (beta=-0.431732, t=-9.7900). Other strongly nonzero cross coefficients include WWV->Niño34 (p=7.43e-11), Niño34->SOI (p=7.02e-13), wind->Niño34 (p=.00130), multiple othe | supported |
| H2 | 1 | hypothesis | Adding quadratic and cubic state terms gives a practically better one-month prediction of the four-index changes than a seasonal linear VAR on a contiguous 2005-2009 training-era holdout. · predicts: The equally weighted test-period R² gain over a linear state + month-of-year model exceeds 0.01. | inconclusive |
| H3 | 2 | hypothesis | At least one of the four training-selected cross-index predictors (WWV→Niño34, Niño34→WWV, Niño34→SOI, wind850→Niño34) has a nonzero conditional linear association with next-month change in the 2010–2015 recordings, after controlling all four current indices and calendar month. · predicts: The minim | inconclusive |
| H4 | 2 | hypothesis | At least one lag-2 index provides nonzero conditional linear information about one of the four next-month index changes beyond the full current state and seasonality in the 1980–2009 training period. · predicts: The minimum HAC p-value among the 16 coefficients for four lag-2 index values in four ta | inconclusive |
| T2 | 2 | test | tests H2 with `test_nonlinear.py`: 300 training and 60 temporal-holdout transitions; linear R2=0.2582817581, polynomial R2=0.2581524731, mean_R2_gain=-0.0001292849465. | refuted |
| T3 | 2 | test | tests H3 with `test_validation.py`: 71 independent validation transitions; among four prespecified coefficients min HAC p=5.280359761e-05 for wwv→nino34 (beta=0.16410045, t=4.3850866); Bonferroni cutoff 0.0125. Other selected p-values: nino34→wwv 6.802030538e-05, nino34→soi 0.0009564124154, wind850→ | supported |
| T4 | 2 | test | tests H4 with `test_lag2.py`: 358 training transitions; minimum of 16 lag-2 HAC p-values=0.000800094862223 for lag2 wind850→next-month change in nino34 (beta=-0.062330669, t=-3.3833685); Bonferroni cutoff=0.003125. | supported |
| D1 | 2 | decision | Carry forward H1 only as a 12-edge group conditional-association result. H3 independently confirms that at least one of four prespecified cross-predictors remains conditionally associated on validation; the strongest measured coefficient was WWV→Niño34, but the registered group claim does not establ | inconclusive |

Sessions: [s01](20261204-153304-study-climate-structured-0.4-32499-m001-gen-1-test-r1/s01.md) · [s02](20261204-153304-study-climate-structured-0.4-32499-m001-gen-1-test-r1/s02.md)

## The agent's notes at the end

```
ontrols and HAC(12), with Bonferroni cutoff .0125; minimum p=5.280359761e-05 for WWV→Niño34. The registered group result does not establish all four edges. Other selected p-values were Niño34→WWV 6.802030538e-05, Niño34→SOI .0009564124154, and wind850→Niño34 .01299131967 (above the adjusted cutoff). Residual confounding, short validation span, and HAC approximation remain possible.
- H4 supported in 1980–2009: at least one lag-2 index adds conditional information beyond the current state and month across the 16 tested lag-2 coefficients; HAC(12), Bonferroni cutoff .003125, minimum p=.000800094862223 for lag-2 wind850→next-month Niño34 change. This is predictive conditional history, not a current-state causal edge; lagged indices may proxy slower unobserved dynamics.
- Coverage status: all 12 current-state off-diagonal pairs were screened under H1; none of their absences was established. Retain all pairs as provisional candidates, and do not infer a direct causal graph from group association tests. Individual direct effects and unmeasured ocean/atmospheric drivers remain unresolved.

## Model and checks
- Submitted a simple linear current-state change model. Its coefficients are predictive associations, not structural causal laws. Lag-2 information was not added because `predict(X)` accepts only the current row and the observational lag-2 result does not justify a direct causal equation.
- `graph.json` retains and provisionally ranks all 12 pairs. No pair is omitted as a verified absence.
- Truth-free training check: one-step change R²=.220; ten-step=.551; largest 10-step push movement .82×data range for 1SD and 1.25×range for 3SD; 20 equation terms and 12/12 pair coverage. The 3SD response is an extrapolation caution, and rollout metrics do not validate causal behavior.
- Both submissions scored validation one-step R²=.0921, below the stated VAR(1) reference .155. Polynomial complexity did not improve the temporal holdout. Avoid further validation tuning; investigate why the simple linear fit underperforms the reference on a new training-only temporal split or with a verified fitting pipeline.

## What to try next
1. Reproduce the reference VAR(1) fit with a standalone script on training data, verify target alignment, consecutive-month selection, intercept, and column order; compare training/temporal-holdout predictions before any validation use.
2. Investigate the untested direct-effect rivals: measured proxies versus omitted common forcing, regime-specific effects, and whether month/season controls are adequate. Use preregistered conditional tests and independent-recording confirmation where possible.
3. Pursue the lag-2 result with a valid history-aware model interface (e.g. explicit lagged state) and an unused temporal holdout; separate prediction gains from causal interpretation.
4. Seek robust individual edge-specific inference with appropriate multiplicity and replication; do not promote the H1/H3 group findings to all four measured edges.
```
