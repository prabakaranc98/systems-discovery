# Playbook: climate / ENSO indices

## Native data handling
- nina34.anom.data and soi.data: parse year plus 12 monthly values; remove sentinel missing values.
- wwv.dat: parse YYYYMM and use third column anomaly divided by 1e14.
- wpac850.txt: explicitly use the table under `ANOMALY`, not `ORIGINAL DATA`.
- Align by calendar month; restrict to complete contiguous 1980 onward. Do not difference across gaps/recordings. This episode had 432 complete months in 1980-2015.

## What worked
- Fit one-step changes ΔX from current X, then implement predict as X+ΔX. Validation evaluates changes.
- A simple held-out conditional ablation is useful for edge evidence: train full/reduced one-step target models on 1980-2009 and compare their SSE on 2010-2015. WWV -> Niño3.4 gave incremental validation R² 0.221 after conditioning on all other current indices. This supports a predictive precursor relationship consistent with ENSO recharge physics, but is not definitive causal identification.
- Standardized quadratic current-state features with ridge alpha 100 outperformed the linear VAR1 on the held-out interval: mean change R² .205 versus .153. Standardize nonconstant polynomial features using training means/SDs only; ridge intercept unpenalized. This is a reasonable state-only model when the API supplies a single current row.
- Feature set: constant, four linear terms, four squares, and six pairwise products. On this episode the target R²s were quadratic [.267, .325, .049, .178] for [nino34, wwv, wind850, soi].

## What did not / cautions
- Raw zero-lag correlations and lag-one correlations are strongly influenced by autocorrelation, common ENSO dynamics, and proxy/index construction. Do not infer direction from them.
- Niño3.4 adding to wind850's OLS prediction hurt validation (incremental R² -0.108); do not assert every intuitive atmospheric link without held-out conditional support. OLS collinearity, short validation, and regime shifts are risks.
- Validation is one climate period and only six years. Nonlinear improvement can be regime-specific; use blocked train folds and preserve regularization.
- A stateless row API does not allow lagged increment predictors. Avoid submitting a model that secretly assumes temporal context.

## Next run
- Test the candidate edges WWV -> Niño and Niño/wind/SOI relations with regularized conditional ablations and preferably blocked folds or a second model. Record hypotheses before running tests and explicitly discuss confounding.
- Compare quadratic alpha values only by pre-registered folds within training; don't use validation repeatedly for tuning. Check graph confidence separately from predictive coefficients.

## Episode 2 update
- Notebooked native-data report and confirmed exact 432-month 1980–2015 complete alignment.
- Recorded H4/T3: WWV adds held-out conditional linear prediction for next ΔNiño3.4 (incremental validation R² 0.2104, 359 train/72 validation transition rows). Treat as predictive precursor evidence, not definitive direct causality.
- Recorded H5/T4: standardized quadratic ridge alpha 100 improved validation mean ΔX R² over OLS VAR1 by 0.0506 (0.2112 vs 0.1606) for this rerun. Submitted fitted polynomial state-only model scored 0.2073 in harness, above VAR1 reference 0.155.
- Current graph conservatively includes only WWV→Niño3.4. Do not read all fitted polynomial cross terms as independently proven causal edges.
- Equation coefficient convention: model predicts X + fitted ΔX. Polynomial features are four linear terms then products i<=j; training-only feature mean/SD standardization, alpha 100, intercept unpenalized. equations.json expands transformed coefficients back into raw terms.
