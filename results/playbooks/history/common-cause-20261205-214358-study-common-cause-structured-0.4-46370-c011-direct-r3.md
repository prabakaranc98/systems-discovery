## Strategy

- Start with a standalone report script that prints each recording's length, ranges/units, missingness, autocorrelation and lagged correlations, without differencing across recording boundaries.
- Treat high autocorrelation and raw cross-correlations as descriptive only. Inspect first differences/changes, their variability and lagged correlations; use within-recording splits and never concatenate recording boundaries.
- Preregister directional predictive hypotheses separately from direct-edge hypotheses. A conditional association or Granger-style result is predictive; it does not identify a direct edge if an unobserved common cause could explain it.
- For existence claims in serial data, use an error-controlled statistic (p-value or confidence bound), preserve temporal dependence (e.g. moving-block bootstrap), and account for multiple planned tests. Report a null-crossing interval as inconclusive, not as evidence of no effect. Assess block-length sensitivity and replicate across independent recordings/held-out data when feasible.
- Keep model complexity modest. Compare linear change-prediction to richer nonlinear bases on held-out recordings/data, not training fit alone. Convert derivative coefficients consistently using the sampling interval when writing equations; implement `predict(X)` as the next state.
- Before submission, check persistence and simple VAR baselines, validation performance, and use the truth-free rollout/stability check. Include all ordered pairs in `graph.json` unless absence has actually been tested; rank supported predictive-only links below credible direct evidence and leave uncertain pairs low rather than implying certainty.
- Maintain a runnable script for every recorded test, and ensure the notebook's statistic/value match what that script prints. Record strategic changes and the alternatives that remain.

## Findings

This episode's three observed quantities were dimensionless with dt=0.1; train had three recordings of 2500 samples, validation two of 2500, and no missing values. Levels were highly autocorrelated, while one-step changes were noisy. Linear conditional-increment prediction was selected over quadratic/cubic fits: validation R² was 0.0124 (submission feedback 0.0125, same as supplied VAR(1) reference); higher-degree fits performed worse on validation.

A within-recording circular block bootstrap with 100-sample blocks and 3-test family-wise adjustment supported predictive u1→Δu2 and u2→Δu3 associations (H2, H3). H1, u2→Δu1, was inconclusive. These tests do not rule out latent common causes, so the observed evidence does not establish any direct edge. The submitted graph ranked the two predictive associations first but retained all cross-directions at lower scores rather than declaring untested absences. The linear model passed rollout/stability checks; its modest forecast score shows that most one-step changes remain unexplained.
