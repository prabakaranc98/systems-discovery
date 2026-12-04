# Study: climate · `20261204-131759-study-climate-structured-41516-c001-five-systems-r0`

Experiment E007 · harness agent-study 0.3 · model `gpt-6-luna` · 2 episodes · $0.0561 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| agent | no valid submission | – | – |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|

## Discovery trace (lab notebook)

2 observations, 6 hypotheses (5 supported, 1 refuted), 6 tests, 1 decisions; 140 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed the NOAA native files into monthly values and aligned their intersection from Jan 1980 through Dec 2015 (432 months). Nino34 and SOI annual files skip -99.99; WWV uses its third-column anomaly divided by 1e14; wind uses the ANOMALY section of wpac850.txt. No missing values remain in the align | inconclusive |
| H1 | 1 | hypothesis | The current wind850 anomaly carries a conditional one-month predictive influence on the subsequent nino34 change, beyond the current nino34, wwv, and soi values (wind850 -> nino34). · predicts: On the fixed 2010-2015 validation interval, a linear one-step model fit on 1980-2009 including all four cu | inconclusive |
| T1 | 1 | test | tests H1 with `test_edge.py`: wind850->nino34 heldout conditional MSE improvement = 0.0968425; full MSE=0.0509916; reduced MSE=0.0573388; target variance=0.0655416 | supported |
| H2 | 1 | hypothesis | Current warm-water-volume anomaly predicts the subsequent nino34 tendency conditional on the other three observed indices (wwv -> nino34). · predicts: Adding wwv to an otherwise identical conditional nino34-change model will improve held-out 2010-2015 MSE by more than 1% of nino34-change variance. | inconclusive |
| T2 | 1 | test | tests H2 with `test_wwv_edge.py`: wwv->nino34 heldout conditional MSE improvement=0.107605; full MSE=0.0509916; reduced MSE=0.0580441; target variance=0.0655416 | supported |
| D1 | 1 | decision | Use a compact contemporaneous linear tendency model as the submitted state-to-next-state approximation. The two tested cross-variable pathways into Niño34 (wind850 and WWV) are retained with relatively high graph confidence. Because individual tests were not run for every other coefficient, keep the | inconclusive |
| O2 | 2 | observation | Parsed the native annual/monthly files: nina34 and soi are year plus 12 monthly values; wwv is YYYYMM with anomaly in field 3 divided by 1e14; wpac850 was parsed only after its ANOMALY heading. The complete intersection is 432 continuous months, Jan 1980-Dec 2015, with no missing values, 360 train a | inconclusive |
| H3 | 2 | hypothesis | The wind850 index has a direct predictive influence on next-month nino34 tendency, beyond nino34, wwv, and soi at month t. · predicts: Adding wind850(t) to an OLS model of Δnino34(t+1) on all other current variables reduces validation squared error by more than 2% of validation Δnino34 variance. | inconclusive |
| T3 | 2 | test | tests H3 with `test_wind.py`: mse_base=0.0487323; mse_with_wind=0.0443877; validation_change_var=0.0655416; normalized_reduction=0.0662875 | supported |
| H4 | 2 | hypothesis | The wwv index has a direct predictive influence on next-month nino34 tendency, beyond nino34, wind850, and soi at month t. · predicts: Adding wwv(t) to an OLS model of Δnino34(t+1) on all other current variables reduces validation squared error by more than 2% of validation Δnino34 variance. | inconclusive |
| T4 | 2 | test | tests H4 with `test_wwv.py`: mse_base=0.0581806; mse_with_wwv=0.0443877; validation_change_var=0.0655416; normalized_reduction=0.210445 | supported |
| H5 | 2 | hypothesis | A linear current-state VAR(1) tendency model generalizes to validation with positive average one-step change R² exceeding 0.05. · predicts: OLS ΔX(t+1) on intercept and X(t), fit on 1980-2009, yields mean per-variable validation change R² above 0.05 for 2010-2015. | inconclusive |
| T5 | 2 | test | tests H5 with `test_var.py`: r2_by_variable=0.32275534,0.26779549,-0.12649924,0.17831885; mean_r2=0.16059261 | supported |
| H6 | 2 | hypothesis | Allowing quadratic current-state terms improves held-out average change R² over a linear VAR(1) by more than 0.01. · predicts: A degree-2 multivariate polynomial tendency model fit on training transitions has mean validation change R² at least 0.01 higher than the linear model. · refines H5 | inconclusive |
| T6 | 2 | test | tests H6 with `test_quad.py`: linear_mean=0.16059261; quadratic_by_variable=0.37529492,0.21499888,-0.16363208,0.12772009; quadratic_mean=0.13859545; improvement=-0.02199715 | refuted |

Sessions: [s01](20261204-131759-study-climate-structured-41516-c001-five-systems-r0/s01.md) · [s02](20261204-131759-study-climate-structured-41516-c001-five-systems-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes — ENSO indices

- Correct parsing/alignment: `nina34.anom.data` and `soi.data` are annual rows with 12 monthly values; `wwv.dat` is YYYYMM and the third field is anomaly / 1e14; parse only the `ANOMALY` section in `wpac850.txt`. This gave a complete 432-month intersection (1980-01 through 2015-12), 360 months in train (1980-2009), 72 in validation (2010-2015). Column order is `[nino34, wwv, wind850, soi]`.
- Strong persistence/collinearity: lag-one autocorrelation was ~.95 for nino34 and wwv, ~.70 for wind850 and soi. Do not infer causal direction from same-month correlations.
- Conditional, frozen-train nested regression on Δnino34, evaluated over 2010-2015, supported wind850 -> nino34 (MSE improvement normalized by held-out change variance .0663) and wwv -> nino34 (.2104). These are predictive conditional edges, not proof against latent confounding.
- A linear VAR(1) fitted to training tendency changes gave mean held-out change R² .1606; by variable: nino34 .323, wwv .268, wind850 -.126, soi .178. It is a useful baseline and simple deployable model, but especially weak for wind850.
- Full quadratic polynomial features hurt mean held-out R² (-.022 relative to linear), consistent with overfit. Do not use a dense quadratic library without regularization, sparse selection, or nested blocked CV.
- Artifacts generated: `report.py`, conditional edge scripts, `test_var.py`, `test_quad.py`, and `build.py`. The submitted baseline should be linear VAR tendency; graph confidence should be strongest on the two conditionally tested nino34 input edges, and conservative elsewhere.
- Next: test plausible sparse nonlinear/SINDy terms and regularized VAR via blocked/rolling-origin evaluation; investigate lags in a proper stateful model (predict interface only sees current month); examine target-specific poor wind850 prediction. Consider seasonality/regime shifts and autocorrelation-aware uncertainty. Avoid calling conditional predictive edges intervention effects.
```
