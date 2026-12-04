# Study: climate · `20261204-134843-study-climate-structured-77855-trace-demo`

Experiment E007 · harness agent-study 0.3.2 · model `gpt-6-luna` · 2 episodes · $0.0621 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.750 | – | 0.190 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.200 | 0.190 | 0.750 | – | At monthly resolution, WWV contributes a recharge/discharge signal to Niño3.4 tendency; SST and wind indices have additional conditional predictive links to WWV, and west-Pacific wind has a weaker conditional link to SOI |
| 2 | 2 | 0.200 | 0.190 | 0.750 | – | The four indices are coupled, persistent ENSO indicators. My operational graph contains only conditional predictive links supported by held-out nested tests: WWV anomaly→Niño3.4, west-Pacific wind anomaly→WWV, Niño3.4→WW |

## Discovery trace (lab notebook)

2 observations, 5 hypotheses (5 supported), 5 tests, 3 decisions; 125 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed four NOAA native-format monthly sources, using the wpac850 ANOMALY section and wwv anomaly/1e14, removing missing sentinels. 432 complete aligned months from Jan 1980–Dec 2015. Units and ranges: Niño3.4 °C [-2.08,2.61]; WWV anomaly in 1e14 m³ [-4.737,3.117]; west-Pacific wind anomaly m/s [-3. | inconclusive |
| H1 | 1 | hypothesis | WWV anomaly at month t has a direct predictive influence on Niño3.4 change over t→t+1 beyond the other three contemporaneous state variables (an operational graph edge wwv→nino34). · predicts: Omitting WWV from a train-fitted VAR(1) derivative model for Niño3.4 will increase its validation SSE by mo | inconclusive |
| T1 | 1 | test | tests H1 with `edge_test.py`: full-vs-no-WWV heldout Niño SSE fractional gain 0.243409; coefficient 0.078158; all-variable derivative R2 0.1283095 | supported |
| H2 | 1 | hypothesis | West-Pacific wind anomaly contributes to next-month WWV anomaly beyond the current Niño3.4, WWV, and SOI state; this is the operational edge wind850→wwv. · predicts: Adding wind850 to the full train-fitted lag-1 WWV-change regression will reduce 2010–2015 held-out SSE by more than 2%. | inconclusive |
| T2 | 1 | test | tests H2 with `edge_test.py`: conditional wind850→WWV validation SSE gain 0.059525; coefficient -0.160993 | supported |
| H3 | 1 | hypothesis | Niño3.4 contributes predictive information to next-month WWV change beyond the other measured current states; the proposed edge is nino34→wwv. · predicts: Retaining Niño3.4 in a train-fitted conditional lag-1 model will improve held-out WWV-change SSE by over 2%. | inconclusive |
| T3 | 1 | test | tests H3 with `edge_test.py`: conditional nino34→WWV heldout SSE gain 0.075998; coefficient -0.430173 | supported |
| H4 | 1 | hypothesis | West-Pacific wind anomaly adds one-month predictive information for SOI changes after conditioning on the three other measured indices; propose wind850→soi. · predicts: Retaining wind850 yields at least 2% lower held-out SOI-change SSE than its nested model without wind850. | inconclusive |
| T4 | 1 | test | tests H4 with `edge_test.py`: conditional wind850→SOI validation SSE gain 0.045400; coefficient +0.098874 | supported |
| D1 | 1 | decision | Use a regularized linear one-step derivative model rather than polynomial dynamics. A quadratic/cubic feature model worsened held-out R², consistent with overfitting only 360 training transitions. Ridge shrinkage materially improves validation score; linear ridge at penalty 75 reaches 0.16998 compar | inconclusive |
| O2 | 2 | observation | Native files parsed and aligned as four complete monthly series from Jan 1980 through Dec 2015. The time series are highly autocorrelated; lagged correlations alone cannot distinguish causal effects from persistence or common ENSO dynamics. | inconclusive |
| H5 | 2 | hypothesis | A moderately ridge-regularized linear tendency model using the four current indices has one-step predictive skill in a chronological training-to-holdout check, rather than being solely a validation-set artifact. · predicts: Training transitions from 1980–2004, standardized linear ridge (intercept pl | inconclusive |
| T5 | 2 | test | tests H5 with `test_ridge_inner.py`: lambda 0 mean_change_R2 0.2986473909194789 per_target [0.21706093844793362, 0.3987579668886425, 0.13091681990443294, 0.4478538384369065]; lambda 75 mean_change_R2 0.27026427804013453 per_target [0.21332088120647286, 0.38345724629211153, 0.18615342314495098, 0.298 | supported |
| D2 | 2 | decision | Retain a low-dimensional linear one-step tendency model with ridge regularization as the submit candidate. It is directly compatible with the stateless predict(X) interface and H5 confirms chronological out-of-sample skill; inner holdout did not justify extra complexity (unregularized slightly bette | inconclusive |
| D3 | 2 | decision | The ridge linear submission scored validation one-step change R² 0.1995, above the stated VAR(1) reference 0.155. This matches the prior successful score and supports retaining the parsimonious model rather than spending the final submission on unvalidated complexity. | inconclusive |

Sessions: [s01](20261204-134843-study-climate-structured-77855-trace-demo/s01.md) · [s02](20261204-134843-study-climate-structured-77855-trace-demo/s02.md)

## The agent's notes at the end

```
# Episode 1 notes — ENSO indices

- Correctly read NOAA native files: monthly year rows for Niño3.4 and SOI (header lines first); `wpac850.txt` has both ORIGINAL and ANOMALY sections, and use only ANOMALY; `wwv.dat` is YYYYMM with volume and anomaly, divide anomaly by 1e14. Aligned 432 complete months, 1980-01 to 2015-12, no missing values.
- Validation targets are 2010-2015. Current-state OLS/VAR(1) scored locally 0.128 change-R² on transition rows; ordinary quadratic/cubic derivative fits did worse (overfit). Linear ridge regularization substantially helped. Submitted stateless ridge-linear model obtained harness validation R² 0.1995, above the 0.155 VAR(1) reference.
- A few conditional one-step edges were tested via train-only fits (1980-2009) and chronologically held-out validation (2010-2015): WWV→Niño3.4, wind850→WWV, Niño3.4→WWV and wind850→SOI all passed pre-registered thresholds (heldout fractional SSE gains 0.243, 0.060, 0.076, 0.045 respectively). Treat these as predictive evidence, not proof of intervention-level causality; shared ENSO phase, omitted lags, persistence, and feedback remain concerns.
- Lags 2-6 improved local held-out scores beyond state-only models, but the required `predict(X)` API supplies only current states, preventing such features. Consider whether permissible model code can use state-only representations that proxy history; do not assume it can.
- Next episode: use remaining submission opportunity to try a better shrinkage/nonlinear or otherwise admissible state-only model; compare on validation before spending the submission. Improve edge tests with block/bootstrap or alternative lag specifications, and avoid promoting edges solely from marginal correlations.
```
