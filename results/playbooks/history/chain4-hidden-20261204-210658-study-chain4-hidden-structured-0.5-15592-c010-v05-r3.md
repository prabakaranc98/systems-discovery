## Strategy

- Begin with a reproducible report of lengths, units, missingness, ranges, within-recording autocorrelation and cross-lag correlations. Never difference across recording boundaries.
- For time-series edge screening, finite-difference derivatives at midpoint states and conditional regressions are a useful first pass. HAC covariance can partly temper serial dependence; pre-register the HAC lag/statistic. But finite differences amplify measurement noise, a finite HAC lag does not remove longer dependence, and regression association with observed states is not causal proof when hidden common drivers exist.
- Nonsignificance is inconclusive, not evidence of no edge. To refute an edge, design an adequately powered equivalence/bound test. Rank all pairs; distinguish screening from tested absence.
- Compare low-complexity one-step models against persistence and VAR, preferably with validation split by entire recordings. Avoid blindly using full cubic polynomials: they can fit training changes and catastrophically extrapolate. Repeated states in strongly autocorrelated series are not independent.
- Use `check` before submission to catch unstable rollouts and model complexity; reserve enough protocol steps for it. Fit/check equations, graph and predictor as a coherent representation. Use validation feedback to change strategy, not to claim causal correctness.

## Findings

- This episode's three recordings each had 2500 samples (validation two recordings), dt=.1, no missingness, and dimensionless u1/u2/u3. Lag-1 autocorrelations were approximately .993,.993,.983, warning that trend/persistence confounds simple correlations.
- Cubic midpoint derivative regressions with HAC lag 20 gave conditional association evidence for u2→u1 (joint p=.00126), u1→u2 (p=1.58e-11), and u2→u3 (p=1.30e-6). These support candidate direct edges but cannot rule out hidden causes or longer serial dependence.
- Equivalent tests for u1→u3 and u3→u1 were nonsignificant (p=.341 and .517); they remain unresolved, not absent. u3→u2 was not tested.
- A full cubic one-step change model submitted in episode 1 scored validation R²=-2.8545, substantially worse than persistence and the VAR(1) reference (~.020). Its coefficients are not reliable system equations. It was not checked for stability before submission due to the step budget.

## Additional lesson from episode 2
- A full cubic polynomial change model had catastrophic validation R² (-2.8545), while linear VAR-style current-state→change was stable and achieved held-out R² around 0.02. Even significant cubic HAC associations need not justify a large equation model.
- Leave-one-recording-out performance for the linear model was positive on all 3 runs (mean R²=.0168); final validation was .0198. Check multi-step rollout and perturbation stability before submitting.
- Added u3→u2 evidence: same conditional cubic midpoint/HAC screen p=.0002577. Still caveat that hidden drivers can induce conditional associations; non-significant directions remain unresolved, not absent.
