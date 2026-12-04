# Study: climate · `20261204-131759-study-climate-structured-0.2-41513-c001-five-systems-r0`

Experiment E007 · harness agent-study 0.2 · model `gpt-6-luna` · 2 episodes · $0.0579 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.861 | – | 0.205 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.207 | 0.205 | 0.861 | – | The observed monthly ENSO indices are a coupled, nonlinear but largely mean-reverting four-variable system. NOAA files were aligned over complete 1980–2015 months. A stateless quadratic ridge regression of current state  |
| 2 | 2 | 0.207 | 0.205 | 0.861 | – | The four ENSO indices are dynamically coupled, with current-state nonlinearities adding predictive information beyond a linear VAR. A stateless quadratic ridge drift model, trained on changes with common regularization,  |

## Discovery trace (lab notebook)

2 observations, 6 hypotheses (1 open, 4 supported, 1 refuted), 5 tests, 2 decisions; 139 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Raw files contain monthly data with differing layouts: Niño3.4 year rows × 12 months; SOI year rows × 12; WWV date plus volume and anomaly (use anomaly/1e14); WPAC850 has sections including ANOMALY. Need align months from 1980 onward where all four are present, train 1980–2009 and validate 2010–2015 | inconclusive |
| H1 | 1 | hypothesis | One-month ENSO changes are forecastable from the current four indices with a low-dimensional linear coupled VAR(1); the strongest coupling is between WWV, Niño3.4, and atmospheric wind/SOI. · predicts: A VAR(1) trained on 1980–2009 will outperform persistence on 2010–2015; estimated derivative coeff | inconclusive |
| T1 | 1 | test | tests H1 with `analyze.py`: Native data parsed into 432 complete consecutive monthly rows (1980–2015). OLS VAR(1) validation component R² for changes [Niño, WWV, wind, SOI] = [0.323, 0.268, -0.126, 0.178], mean 0.161. Ridge alpha=10 gave [0.318, 0.293, -0.089, 0.192], mean 0.178. Quadratic ridge alp | supported |
| H2 | 1 | hypothesis | A first-order state regression is incomplete: month-to-month changes retain short-memory information, and modest regularized nonlinear or lagged features may improve forecasts across a later period. · predicts: Adding previous monthly increments and/or quadratic terms to current-state predictors sho | inconclusive |
| T2 | 1 | test | tests H2 with `test_lags.py`: Blocked folds (train through 1999→2000–04; through 2004→2005–09; then 2010–15) all improved with one/two prior monthly increments, e.g. current linear state plus 2 lagged increments ridge α=30 fold mean R² [0.325, 0.379, 0.309], average 0.331 versus current-state ridge  | supported |
| H3 | 1 | hypothesis | The ocean-atmosphere ENSO indices form a mutually coupled system, with especially strong restoring dynamics in each index and physically meaningful cross-effects; conditional linear drift coefficients can guide a sparse graph. · predicts: Most major cross-coefficients will retain signs in independen | inconclusive |
| T3 | 1 | test | tests H3 with `inspect_coeff.py`: Conditional linear Δ regressions in 1980–94 vs 1995–2009 agreed on signs: Niño3.4→WWV negative (-0.444,-0.414); Niño3.4→SOI negative (-0.793,-0.999); WWV→Niño3.4 positive (+0.061,+0.101); WWV→wind negative (-0.124,-0.125); Niño→wind negative (-0.320,-0.395); wind→Ni | supported |
| D1 | 1 | decision | Use stateless current-state dynamics for submission: although lagged monthly increments materially improve validation forecasts, predict(X) does not promise history, so avoid dependence on batch row order. Use the regularized quadratic VAR drift (validated 0.211 mean R²) for equations/model. Keep ca | inconclusive |
| H4 | 1 | hypothesis | A single ridge penalty is unnecessarily restrictive because Niño, ocean heat content, wind, and SOI have different noise/curvature. Output-wise shrinkage can improve mean change prediction without adding history dependence. · predicts: Selecting separate ridge strengths per output using blocked trai | inconclusive |
| O2 | 2 | observation | The workspace contains the original four monthly NOAA series and prior-run parsing/model scripts. The established parsing aligns 432 contiguous monthly rows for 1980–2015 in order [nino34, wwv anomaly/1e14, wind850 ANOMALY, soi]. Prior submission #1 scored validation change-R² 0.2073 using a statele | inconclusive |
| H5 | 2 | hypothesis | The prior quadratic state-only ridge model is close to a good stateless predictor, but modest output-specific regularization can raise held-out performance if selected only on pre-2010 blocked folds; stronger shrinkage likely helps noisy wind output while weaker shrinkage could help persistent ocean | inconclusive |
| T4 | 2 | test | tests H5 with `componentwise.py`: On the 2000–04 and 2005–09 folds, per-output best-looking penalties were approximately α=10 (Niño3.4; fold mean R² .178), α=10 (WWV; .369), α=30 (wind; .185), and α=1 (SOI; .392). These selections do not transfer to the 2010–15 validation: component R² at those pena | refuted |
| D2 | 2 | decision | Reject output-wise ridge penalties despite better historical-fold scores: their 2010–15 mean fell to 0.182 versus 0.211 for common α=100, showing substantial regime dependence and overfit. Keep the already submitted stateless quadratic ridge dynamics for the second submission rather than selecting o | inconclusive |
| H6 | 2 | hypothesis | The existing submission artifacts faithfully implement the common-penalty quadratic drift model and yield a reproducible validation gain over persistence. · predicts: Running model.py on one-step current states aligned from the 1980–2015 NOAA series should return the same row shape and mean 2010–15  | inconclusive |
| T5 | 2 | test | tests H6 with `verify_artifacts.py`: predict returned (431,4), matching the current-state rows. On target-year 2010–2015, component change-R² was [0.2664, 0.3484, 0.0491, 0.1810], mean 0.2112, matching the locally recorded common α=100 quadratic model and consistent with submission #1's evaluator sc | supported |

Sessions: [s01](20261204-131759-study-climate-structured-0.2-41513-c001-five-systems-r0/s01.md) · [s02](20261204-131759-study-climate-structured-0.2-41513-c001-five-systems-r0/s02.md)

## The agent's notes at the end

```
# ENSO episode notes

## Data handling
- Raw inputs are in `data/raw/`. Niño3.4 and SOI use year rows followed by 12 monthly values; missing markers include -99.99. WWV `wwv.dat` is date (YYYYMM), volume, anomaly; use anomaly divided by `1e14`. WPAC850 has multiple sections; use the `ANOMALY` section, not ORIGINAL, and parse yearly 12-month rows.
- The parsing script `analyze.py` yielded 432 complete consecutive monthly rows 1980–2015. Variables [nino34, wwv, wind850, soi].

## Modeling lessons
- A current-state VAR(1) fit to 1980–2009 changes scores around 0.16 on 2010–2015 (consistent with stated 0.155 reference). Ridge helps slightly.
- A quadratic ridge drift model (current state only, alpha=100 after feature standardization) locally scored mean validation change-R² 0.211; submission #1 scored 0.2073. Per-variable local scores [0.266, 0.348, 0.049, 0.181]. Cubics were worse/unstable.
- Adding one or more prior-month increments improved blocked pseudo-holdouts markedly (mean ~0.33 versus ~0.24 in the folds). But a stateless `predict(X)` interface does not guarantee prior-state context, so do not depend on row order unless the next run confirms the evaluator semantics.
- Separate output regularization looked attractive from historical CV but did not generalize uniformly to 2010–15: Niño and WWV preferred weaker penalties, while wind preferred stronger; regime shifts matter. A common alpha 100 was safer overall in the submitted run.

## Causal interpretation (cautious)
Conditional Δ-regressions split at 1995 were sign-consistent for Niño→WWV (negative), WWV→Niño (positive), Niño→SOI (negative), Niño→wind (negative), and wind→WWV (negative). Own drift effects were generally restoring. Some SOI/wind links are unstable or proxy-confounded. Use these as plausible dynamic dependencies, not proof of instantaneous causal direction.

## Follow-up
- If another submission is available, compare a stateless model with per-output regularization (tuned only on past blocked folds), and check the validation regime robustness. Do not rely on the batch sequence for lag features without confirming it is allowed.
- Consider physically informed lagged dynamics if the model interface can carry state/history. ENSO recharge oscillator memory is important.

Episode 2 conclusion: tested output-specific ridge penalties selected on older folds; despite substantial historical scores, mean 2010–15 validation was 0.182 vs 0.211 common α=100, so reject. Artifact model reproduces mean validation change-R² 0.2112 locally; retain original second-order state-only drift under stateless API. New test H6 supports faithful artifact implementation. Per-output coefficients/penalties are regime-sensitive.
```
