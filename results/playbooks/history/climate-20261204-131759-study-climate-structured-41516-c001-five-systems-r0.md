# Playbook: ENSO climate indices

## Parsing and alignment (tested)
- `nina34.anom.data`, `soi.data`: annual rows, year then 12 monthly values. Discard missing sentinels such as -99.99, not legitimate negative observations.
- `wwv.dat`: monthly YYYYMM, third field is anomaly; divide by 1e14. Do not use total volume.
- `wpac850.txt`: locate and parse its `ANOMALY` section only (not ORIGINAL DATA); annual rows with 12 monthly values.
- Join by YYYYMM. This episode yielded Jan 1980-Dec 2015, 432 complete months, no missing data; train 1980-2009 and validate 2010-2015. Keep row order `[nino34, wwv, wind850, soi]`; don't difference across gaps/recording boundaries.

## What worked
- Begin with a data report: native parsing, ranges/units, missingness, lag autocorrelations and lagged cross-correlations. ENSO is highly persistent (nino34/wwv lag-1 ~.95; wind850/soi ~.70), so raw level correlations are not directional evidence.
- Fit nested conditional one-step tendency models on early years and freeze them for a later holdout. Conditional additions for `wind850 -> nino34` and `wwv -> nino34` both improved validation nino34 tendency loss, normalized reductions .066 and .210, respectively. Treat as predictive evidence only, since hidden coupled states can confound.
- A simple OLS VAR(1) on current state to next-month changes is a dependable, stateless baseline. This split's validation mean change R² was .161 (per outcome: nino34 .323, wwv .268, wind850 -.126, soi .178). Implement as `X + tendency(X)`.

## What did not work / caveats
- Dense multivariate quadratic OLS reduced validation mean change R² by .022 versus linear. The training sample is too small to support a full unregularized polynomial library; don't assume extra nonlinear terms help.
- Wind850 is poorly forecast by current-state VAR(1); one-step prediction fit does not itself establish graph causality. Contemporaneous associations and the coefficients of a single VAR are not causal proof.
- Temporal holdout limits coefficient overfit but does not rule out hidden confounding, serial residual dependence, climate regime shifts, or nonstationarity. Scores across four targets obscure variable-specific failure.

## Next strategy
- Use rolling-origin or blocked temporal CV and compare plain VAR, ridge/shrinkage, sparse polynomial/SINDy terms, and seasonal/regime-aware alternatives. Tune all complexity only on train-side folds.
- For graph evidence, compare nested conditional tendency forecasts target by target, conditioned on all other measured state variables; pre-register a heldout loss-improvement threshold. Include negative controls or robustness checks where possible. Label results predictive, not interventional.
- Investigate whether lags beyond one month improve forecasts, but note a stateless `predict(X)` cannot use history unless the state is augmented; any such finding must not be silently deployed in the current interface.
