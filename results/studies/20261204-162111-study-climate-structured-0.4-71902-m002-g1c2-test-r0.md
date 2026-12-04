# Study: climate · `20261204-162111-study-climate-structured-0.4-71902-m002-g1c2-test-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0571 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | – | 0.054 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.092 | 0.054 | 0.944 | – | On monthly NOAA indices, the trained one-step dynamics are represented as a linear VAR(1) for state changes; WWV has a strong conditional association with subsequent Niño 3.4 change, and delayed memory improved offline h |
| 2 (chosen) | 2 | 0.092 | 0.054 | 1.000 | – | A stateless linear one-step change model is used for the available predict(X) interface. The internal chronological split favored multimonth VAR forecasting, but that history is unavailable to a one-state-row API; the fu |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (3 supported, 3 refuted), 6 tests, 1 decisions; 141 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | sources: nino/year-month columns; SOI -99.99 excluded; WWV anomaly /1e14; wind ANOMALY section; monthly alignment
rows 432 from (1980, 1) to (2015, 12) missing aligned 0
nino34_C n= 432 range= (np.float64(-2.08), np.float64(2.61)) mean/sd= (np.float64(0.021), np.float64(0.855)) missing= 0 lag1_ac= 0 | inconclusive |
| H1 | 1 | hypothesis | WWV anomaly has a direct one-month predictive effect on Niño 3.4 change, conditional on the current Niño 3.4, wind850 and SOI values (a lagged directed edge wwv -> nino34). · predicts: In OLS of Δnino34 on all four current-month indices, the WWV coefficient is nonzero under a Newey-West HAC standard | inconclusive |
| T1 | 1 | test | tests H1 with `hac_test.py`: wwv_coef 0.07840218 hac_se 0.0051152 t 15.327282 p 5.025793332e-53 | supported |
| H2 | 1 | hypothesis | A linear VAR using multiple preceding monthly states predicts one-step changes better than VAR(1), because ENSO contains delayed memory beyond the current indices. · predicts: On the contiguous 2005-2009 training holdout, the mean across-variable change-R² of a VAR(3) exceeds VAR(1) by > 0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `lag_test.py`: VAR1 mean held-out change-R2 0.29002833; VAR3 mean 0.36745468; delta_VAR3_minus_VAR1 0.07742635. VAR1 per variable [0.202864,0.3802,0.14124,0.43581], VAR3 [0.274215,0.508526,0.249169,0.437909]. | supported |
| H3 | 1 | hypothesis | A nonlinear quadratic instantaneous state model predicts ENSO monthly changes better than a linear VAR(1), indicating state-dependent feedback beyond a linear response. · predicts: On 2005-2009 holdout, full quadratic polynomial regression (four linear terms, four squares, six pairwise products and  | inconclusive |
| T3 | 2 | test | tests H3 with `h3_test.py`: linear_mean_r2 0.29032663; quadratic_mean_r2 0.24648479; delta_quadratic_minus_linear -0.04384184 | refuted |
| H4 | 2 | hypothesis | A moderately regularized linear current-state model (ridge penalty 0.1 after standardizing predictors; unpenalized intercept) predicts monthly changes better than unregularized OLS on a later chronological training holdout, as coefficient noise harms the OLS state model. · predicts: On the 2005–2009 | inconclusive |
| T4 | 2 | test | tests H4 with `ridge_test.py`: OLS per-variable mean change-R² [0.20214495, 0.37442484, 0.13760983, 0.44712690]; ridge [0.20226023, 0.37458436, 0.13783425, 0.44682551]; gain 0.00004946 | refuted |
| H5 | 2 | hypothesis | The current wind850 index contributes estimation noise to one-step ENSO change forecasts; a linear VAR(1) excluding wind850 predicts better than the full four-variable model on the fixed 2005–2009 holdout. · predicts: On the 2005–2009 holdout, mean per-variable change-R² of the reduced linear model  | inconclusive |
| T5 | 2 | test | tests H5 with `dropwind_test.py`: full per-variable change-R² [0.20214495, 0.37442484, 0.13760983, 0.44712690]; drop-wind [0.16961592, 0.32060885, 0.14803110, 0.44341839]; gain -0.01990807 | refuted |
| H6 | 2 | hypothesis | Current wind850 has a direct conditional one-month predictive effect on Niño 3.4 change, beyond current Niño 3.4, WWV and SOI (wind850 → nino34). · predicts: In OLS of Δnino34 on the four current indices for 1980–2009, the wind850 coefficient has a two-sided Newey–West HAC p-value below 0.01. | inconclusive |
| T6 | 2 | test | tests H6 with `wind_hac.py`: wind_coef -0.05441840; HAC SE 0.00561897; t -9.684760; two-sided p 3.500297883e-22 | supported |
| D1 | 2 | decision | Keep a stateless, linear one-step change model because the prespecified quadratic and ridge candidates did not earn the practical improvement criterion on the internal chronological holdout; VAR(3)'s multi-lag gain cannot be represented by the one-row predict(X) interface. After the training-only ch | inconclusive |

Sessions: [s01](20261204-162111-study-climate-structured-0.4-71902-m002-g1c2-test-r0/s01.md) · [s02](20261204-162111-study-climate-structured-0.4-71902-m002-g1c2-test-r0/s02.md)

## The agent's notes at the end

```
use one recording).

## Tested evidence
- H1 supported: WWV at t predicts Δnino34 conditional on the four current indices; HAC-12 p=5.0258e-53. This is conditional predictive evidence and does not eliminate unmeasured confounding.
- H2 supported: on chronological 2005-2009 holdout, VAR(3) mean change-R² 0.36745 vs VAR(1) 0.29003, gain 0.07743; VAR(4) was slightly stronger. These multi-lag inputs cannot be represented by the submitted stateless `predict(X)` API.
- H3 refuted as preregistered: quadratic-minus-linear mean change-R² on the 2005-2009 holdout = -0.04384 (quadratic 0.24648, linear 0.29033). This doesn't rule out other nonlinear models or nonlinear effects generally.
- H4 refuted at its >0.01 gain criterion: standardized ridge λ=0.1 vs OLS internal holdout gain = +0.0000495, effectively no material difference.
- H5 refuted: dropping wind850 reduced holdout mean R² by 0.01991; no evidence that wind should be excluded for prediction.
- H6 supported: current wind850 coefficient in Δnino34 conditional on nino34, WWV and SOI = -0.054418; HAC SE=0.005619, p=3.50e-22. Again predictive association, not intervention proof.

## Model/checks/submissions
- Submission #1 (previous episode) scored validation one-step change-R² 0.0921. Final #2 used mild standardized ridge (λ=0.1), equivalent to OLS for practical purposes, and scored 0.0925. Both are below the provided linear VAR(1) reference 0.155, suggesting the one-state-row representation or estimation is inadequate for this validation regime; do not claim improvement.
- The submitted model is linear one-step ΔX = intercept + state × coefficients, with `predict(X)=X+ΔX`; equations.json has 20 terms total. Graph lists every ordered pair. WWV→nino34 and wind850→nino34 rank highest based on supported conditional tests; other pairs are candidates, not established causal links.
- Training-only `check` before and after mild shrinkage: rollout change-R² 0.220 at one step, 0.551 at 10 steps; 10-step push moves were 0.82× data range at 1 SD and 1.25× at 3 SD. Mild ridge barely changed these. Graph coverage 12/12; no pair omitted. No demonstrated check failure was fixed; keep this in mind rather than treating the check as validation.

## Next steps if this system is revisited
1. Resolve low validation score through additional in-training rolling-origin evaluation of one-state models, verifying target alignment and the harness's exact metric. A one-row API cannot exploit VAR(3) unless the interface contract allows a history encoding.
2. Try shrinkage/feature transforms only with preregistered, chronological holdouts; full quadratic OLS overfit this internal holdout.
3. Expand causal graph work via conditional, serial-correlation-aware tests of other directed pairs and appropriate multiple-testing control; avoid inferring absence from nonsignificance or coefficient ranking.
4. Do not spend submissions tuning against the final validation score; use it once as evaluation and report the underperformance honestly.
```
