## Strategy
- Start with a self-contained data report: per-recording lengths, units/ranges, missing values, autocorrelation, and multiple lagged correlations. Never difference across recording boundaries.
- For slow, autocorrelated series, distinguish predictive evidence from direct-cause evidence. Raw cross-correlations are vulnerable to persistence and common forcing.
- When comparing state-based one-step equations, use changes as outcomes and leave whole recordings out. Compare a restricted model to an expanded one on held-out SSE; do not use row-random splits in time series.
- Pre-register an explicit test statistic, direction, threshold and test type. A predictive improvement does not establish a direct edge when latent confounding remains plausible. Use existence tests with error control when claiming nonzero effects; don't mistake a practical-prediction cutoff for a test of existence.
- Try simple linear models before high-degree polynomials. Compare degrees on whole-recording holdouts; more flexible polynomials can overfit. Keep model.py's transition map aligned with equations.json's derivative (account for dt).
- After fitting, run the sandbox check for rollout stability, push stability, term count and graph coverage before submission. Note: episode ended before this check could be run.
- Keep the report/test scripts self-contained and print the preregistered statistic used in the lab record.

## Findings
- This system was observed as three positive, dimensionless variables at dt=0.1. Train contains 3 independent 2500-sample recordings; validation contains 2. Strong lag-1 autocorrelation (.983-.993) means observational lag correlations alone are weak causal evidence.
- H1: adding u1 to predict Δu2 failed the registered 1% whole-recording CV SSE-improvement criterion (relative change -0.00101); recorded as refuted for that prediction criterion.
- H2: u3 improved prediction of Δu2 by 1.353% under quadratic, leave-one-recording-out comparison; supported as predictive, not direct.
- H3: u2 improved prediction of Δu1 by 0.921% under quadratic, leave-one-recording-out comparison; supported as predictive, not direct.
- A simple linear model for one-step changes generalized slightly better across training recordings than degree-2 or higher polynomial models. Dynamics are weakly predictable by observed current state.
- Direct graph edges remain unresolved: no test ruled out unobserved common causes. The candidate graph's predictive edges should be treated as low-confidence, not causal findings.

## Episode 2 update
- Reused O1 and prior hypotheses rather than repeating the report. Predictive replication with a linear-state specification confirmed positive recording-held-out improvements: u3→Δu2 1.4337% (H10), u2→Δu1 1.3551% (H11). This reduces concern that earlier findings were specific to quadratic predictors, but still does not address latent common causes.
- Tested the remaining directions at the registered >1% quadratic-CV improvement criterion: u1→Δu3 0.0873%, u2→Δu3 0.0918%, u3→Δu1 0.0511%; all failed that practical prediction threshold. This is not evidence of no effect/direct edge.
- A linear OLS transition fit is the parsimonious choice: training LORecording CV mean change R² was ~0.0163 (per outcome .0206, .0195, .0087); quadratic mean ~.0154; degree ≥3 worsens. Truth-free check found mean 1-step change R² .027, 10-step rollout .128, and modest push movements. Validation submission scored 0.0198, matching the stated VAR(1) reference.
- Key lesson: retain the distinction between forecasting and causal identification. None of the available passive tests rules out a hidden common cause, so do not label the two replicated predictive links as established direct edges. Keep every ordered pair represented unless an actual absence test justifies omission.
