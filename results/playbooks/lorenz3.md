## Strategy

- Start with a scripted report split by recording: sample counts, time range and step, ranges, units, missingness, lag-1 autocorrelation and lagged cross-correlations. Never difference across run boundaries.
- For smooth sampled systems, use smoothed/central derivatives and sparse low-degree polynomial candidate terms. Compare simple linear and nonlinear candidates by holding out whole independent recordings; evaluate predictions against raw one-step changes, not just the smoothed derivative targets. This guards against trajectory autocorrelation and smoothing-induced optimism.
- Keep the basis parsimonious and use interpretable terms. Use multiple smoothing windows as a sensitivity check: broad windows can bias derivative magnitudes and coefficients; very short windows are more sensitive to noise. For a known candidate ODE form, fit the sampled transition directly with a numerical integrator (e.g., RK4) to account for finite dt.
- For existence claims with repeated trajectories, make independent recordings the replicate unit rather than time samples. Pre-register an error-controlled statistic; adjust for testing multiple edges. Report that few recordings still limit uncertainty and test alternatives.
- Distinguish predictive evidence from causal edge evidence. A held-out model gain supports the dynamics as a predictor but does not by itself prove each term. Do not omit graph pairs unless an absence test was run; include untested pairs at intermediate/low ranking rather than claiming absence.
- Always use the training-only `check` before submission to inspect multi-step stability, pushes, term count, and graph coverage. Prefer a well-conditioned integrator and sparse equations; one-step performance alone does not ensure stable rollouts.
- Failed/cautionary approach: interpreting lagged level correlations as causal edges is unreliable when all state variables are strongly autocorrelated. Also, derivative regression over all serial samples can yield misleadingly tiny standard errors; use independent-run estimates and held-out runs instead.

## Findings

- The recorded three-variable system is well described by a Lorenz-type continuous-time flow:
  - dz1/dt = 9.97798*(z2-z1)
  - dz2/dt = 28.03739*z1 - z2 - z1*z3
  - dz3/dt = z1*z2 - 2.65736*z3
- Evidence: H1 quadratic-vs-linear held-out change-R² gain was 0.49698 averaged over three recording folds; H2 run-level nonlinear coefficients were consistent in sign and magnitude (oriented means 0.8833 and 0.9544); H3 core linear/self effects passed Bonferroni-adjusted across-run tests (maximum one-sided p=.000242). Fitted RK4 parameters yielded validation R²=.9963; VAR(1) reference .4849. Training checks gave one-step/10-step rollout change R²=.996/.999.
- Graph includes all nine ordered pairs. The tested Lorenz terms are high-confidence. z3->z1 is low-ranked but retained because its absence was not explicitly tested.
