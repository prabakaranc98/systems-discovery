## Strategy
- Start with the required data-report script before recording any hypotheses: per-recording lengths, time step, ranges, missingness, autocorrelation, and lagged state/change correlations. Keep transitions within recordings; never difference across run boundaries.
- For noisy, densely sampled trajectories, fit change rates from within-run finite differences and consider a low-degree polynomial basis. Pool independent training recordings; inspect per-run coefficient stability to flag overfit. A direct fitted one-step map can be implemented as an Euler update, but keep its step size explicit.
- Preregister test criteria. For existence claims with autocorrelated time series, use HAC standard errors (a long lag as a conservative starting point) or block/bootstrap/recording-level methods; report possible differencing noise, collinearity, and shared dynamics as alternatives. A tiny p-value supports existence, not causal isolation or coefficient magnitude.
- A useful prediction model need not be a perfectly identified mechanistic equation. Compare training fits across runs, preserve supported interactions, and avoid treating small nuisance coefficients as established structure.
- Before submission run the training-only `check`: examine 1-step and multi-step rollout scores, push stability, term count, and graph coverage. Include all ordered pairs in the graph unless absence has actually been tested; rank untested pairs below supported ones rather than omitting them.
- Submit runnable `model.py`, `equations.json`, and `graph.json` with time step/constants embedded. Use the validation score only as submission feedback, not for fitting. Leave time to submit.

## Findings
- Data: train has 3 independent runs and validation 2; 2500 samples per run at dt=0.02, dimensionless z1-z3, no missing values. Training ranges are approximately z1 [-18,18], z2 [-24,24], z3 [6,45].
- H1 supported: z2 has a positive association with dz1 conditional on z1 (coefficient 9.911; HAC SE 0.01238, lag 100; p underflowed to 0). Observational and difference-noise caveats remain.
- H2 supported: z1*z3 coefficient in dz2 regression is -0.8794 (HAC SE 0.00846; lag 100; p underflowed to 0), supporting the interaction and edges z1→z2, z3→z2.
- H3 supported: z1*z2 coefficient in dz3 regression is 0.9888 (HAC SE 0.000965; lag 100; p underflowed to 0), supporting edges z1→z3, z2→z3.
- Submitted model is a pooled quadratic fit to finite-difference rates, applied as an Euler step. Training check: change R² 0.995 one-step and 0.997 at 10 steps; largest movement after 10-step 3-SD pushes was 1.44× data range. Validation one-step change R² was 0.9947, versus VAR(1) reference 0.4849.
- Graph lists all six directed pairs. z3→z1 is included only as a low-confidence untested candidate; its presence/absence is unresolved. Polynomial nuisance terms and exact mechanistic coefficients are not established; correlated measurement noise may distort finite-difference OLS estimates.
