## Strategy
- Begin with a self-contained data-report script that prints lengths, recording counts, ranges, units, missingness, autocorrelation and lagged correlations. Ensure the exact script output is recorded in the observation.
- Keep each recording separate when differencing, smoothing, computing lags, bootstrapping, or cross-validating. Never treat the end and beginning of recordings as adjacent.
- For continuous sampled dynamics, midpoint-state Δx/dt regressions can screen conditional drift associations. Difference noise can be substantial; use HAC/block methods for serial dependence and be explicit that association is not causality, especially with hidden variables and shared trends.
- Hypotheses need pre-registered, falsifiable statistics and existence tests with error control for graph edges. Test one at a time; use controls or held-out recordings where feasible. Report alternatives even for strong p-values.
- A small p-value in a drift regression does not guarantee useful forecasts. Compare the model to persistence and VAR with separated recordings; validation one-step change R² is the actual objective. Try shrinkage or nonlinear/smoothed models if linear R² is poor.
- Before submit, build `equations.json`, `graph.json`, and sandbox-safe `model.py`, then run `check` for rollout/stability. Rank uncertain pairs below tested supported pairs and do not omit an edge unless its absence was tested.
- What failed here: the pooled linear Euler conditional-drift model, despite some significant coefficients, scored only 0.0006 validation R²; naive degree-2/3 polynomial fits looked noisy and were not validated. Do not copy those choices blindly.

## Findings
- Data are dimensionless u1,u2,u3 sampled every 0.1; training comprises 3×2500 states, validation 2×2500, with no missing values.
- The linear Euler model submitted (equations in workspace) obtained validation one-step change R²=0.0006 versus VAR(1) reference 0.0125.
- Conditional drift association u1→u2 supported by H2: coefficient 0.07423, HAC SE 0.01819, p=4.47e-5 (lag 20); H3 supports u2→u1: coefficient -0.07081, SE 0.01754, p=5.41e-5. These are not definitive causal findings due to possible shared causes/hidden state and only three training recordings.
- H1 did not support u3→u1: coefficient 0.00096, HAC SE 0.03212, p=0.976. Exploratory, unregistered screen suggested u3→u2 (p≈.00139), but that edge needs a formal test. Other u3 drift coefficients were non-significant in the linear screen.

## Episode 2 update
- Reuse inherited report and hypotheses; do not repeat observation. New evidence: linear midpoint drift HAC tests found u3→u2 (coef -0.1093, p=.00139) but showed heterogeneity across only three runs. u1→u3 (p=.322) and u2→u3 (p=.123) did not pass the pre-registered existence threshold; treat these as no evidence for the tested linear effects, not universal proof of absence.
- Crucial forecast correction: fit the actual next-step transition on current states and express the per-step change coefficients as Euler drift. The old derivative/midpoint equation proposal yielded 0.0006 validation R². The pooled train VAR yielded 0.0125 (matching the stated VAR reference), with all three recording-held-out change R² positive (aggregate 0.01195). Always include intercept and all target equations, including self dynamics.
- Run check before submission: this VAR had 10-step rollout change R² 0.118 and moderate perturbation stability (largest move 0.31 of range at 3 SD).
- Do not equate predictive edges and direct causal edges. Conditional drift associations remain vulnerable to latent drivers, shared trends, differencing noise and only three independent runs. Replicate on independent runs/alternative methods before stronger causal claims. Avoid calling nonsignificance an absence except as an explicitly scoped test.
