## Strategy

- Begin with a reproducible report script for ranges, missingness, recording lengths, dt, autocorrelation, and lagged cross-correlations; record its exact path in the observation.
- Separate recordings when constructing differences or rolling windows. Preserve independent run boundaries.
- Strong autocorrelation and raw cross-correlation can be misleading. For candidate observed-state drives, regress future/averaged drift on a conditioned set of current states rather than use pairwise correlations.
- For noisy per-step changes, compare horizons (e.g. h=1, 5, 10, 20) and use midpoint states for coarse interval drift as a screening device. Overlapping windows require dependence-aware uncertainty (grouped Newey–West or block resampling). Register the statistic and cutoff before running the test; use a family-wise screening threshold where testing multiple edges.
- Keep causal language cautious: conditioning on observed variables and HAC errors do not eliminate unobserved common causes. A failed detection criterion is not evidence of absence. Only omit an edge after an explicit absence test; otherwise rank it low or provisional.
- For each hypothesis, create a standalone runnable test script, ensure its printed statistic exactly matches the recorded result/value, then record alternatives and verdict.
- Fit coefficients on training data only. Crucially, for one-step state prediction, test a model that maps the *current start state* to its next change; midpoint states are for coarse drift estimates and may mismatch a one-step predictor. Compare held-out one-step change R² to persistence and VAR. A model can be stable and have good multistep behavior but still lose at one step.
- Before submit, create runnable `model.py`, valid `equations.json`, and rank every ordered pair in `graph.json`; use `check` for one-/multi-step rollout and perturbation stability. Treat validation feedback as prediction feedback, not graph truth.

## Findings

- Clean recordings: 3 training and 2 validation runs, 2500 points each, dt=0.1; no missing values. All three signals are strongly autocorrelated.
- Tested conditional average-drift associations: H1 u2→u1 supported (10-step midpoint drift partial coef -0.07603, grouped HAC SE 0.01714, |t|=4.44); H2 u1→u2 supported (coef 0.08123, SE 0.01638, |t|=4.96). These do not rule out latent common forcing.
- H3 u3→u2 did not meet its registered cutoff: coef -0.11737, SE 0.03395, |t|=3.46 vs threshold 3.5. Do not treat this as established absence.
- Submitted linear h=10 drift approximation scored validation one-step R²=0.0012, below the provided VAR(1) reference 0.0125. Training check: one-step change R²=-0.005, 10-step=0.017; push stability was acceptable. A better one-step fit is a priority next episode.
