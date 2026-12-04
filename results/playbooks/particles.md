## Strategy

- Start with a runnable data report: recording boundaries, dt, missingness, units/ranges, autocorrelation and lagged correlations. Never difference across recordings.
- For physical state series, inspect change targets separately from levels. Fit conditional dynamics to Δx and Δv; high level autocorrelation can make ordinary correlations misleading.
- Use whole-recording holdout when several independent runs exist. It reduces leakage from adjacent, autocorrelated samples. With only a few runs, interpret estimates cautiously and report fold variability.
- Preregister a statistic and threshold before each test. A large stringent magnitude threshold can be informative but a miss does not prove no effect. Existence tests need error control; distinguish reliable nonzero effects from practically large predictive gains.
- Linear regression of Δv/Δt can be very noisy when thermal forces are present. Compare changes directly; consider block-bootstrap, constrained mechanics-inspired regressions, and regularization. Do not equate small predictive improvement with absent causal coupling.
- Treat coefficient sign stability as suggestive rather than intervention-level causality: correlated state variables and hidden common forcing can yield partial-regression signs. Rank every graph pair; omit only pairs whose absence was actually tested.
- Include runnable `model.py`, `equations.json`, and `graph.json`; coefficients must match the model implementation. Use the training-only `check` for rollout/stability before submitting. Validation gives only aggregate score, so make each submission a deliberate model change.

## Findings

- The recorded system consists of four particle positions and velocities at 0.05 s intervals, with three independent training recordings and no missing data in the report. Position series are highly autocorrelated; adjacent positions show stronger cross-correlation than distant positions.
- Supported provisional structure: in leave-one-recording-out OLS, all own-position coefficients on acceleration were negative and all immediate-neighbor position coefficients positive (30/30 expected signs; H4). This supports a local spring-like mean-force pattern, but not definitive causal identification.
- The kinematic increment model Δx = 0.05v attained minimum per-particle R² 0.98745, below preregistered >0.99 (H1 refuted at that threshold). It remains a plausible approximate update.
- Adding adjacent positions to own-state acceleration models reduced held-out MSE by 0.485% on average; adding own velocity to all-position models reduced it by 1.402%. Both failed preregistered 2% prediction thresholds (H2/H3). Those results do not rule out weak forces or damping under thermal noise.
- Submitted a provisional linear OLS model; validation one-step R² 0.5228 versus VAR(1) reference 0.5231, so it did not improve materially.
