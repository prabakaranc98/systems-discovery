## Strategy

- Start with a reproducible data report: lengths by recording, ranges/units, missingness, autocorrelations and lagged cross-correlations. Never difference across independent recording boundaries.
- For derivative tests, construct the full difference explicitly, e.g. `(a[1:, target] - a[:-1, target]) / dt`. Avoid textual/sed substitutions: they can change only one half of a difference and silently test an unrelated mixed-time quantity. Inspect generated scripts and sanity-check coefficient scale before trusting any result.
- Pre-register a specific conditional test and compute it with a script that prints the exact statistic later recorded. HAC/Newey–West covariance within each recording is useful for serially correlated residuals, but does not resolve latent common causes or establish intervention-level causality. Existence tests need error control; failure to reject a linear term does not rule out nonlinear or delayed effects.
- Treat highly correlated state variables cautiously; raw lagged correlations are screening information, not causal proof. Prefer held-out recording tests, controls, and comparisons of nested models.
- Compare candidate dynamics using leave-one-recording-out performance on training runs. In this episode a cubic polynomial delta model generalized worse than linear; adding terms can overfit. Use `check` for stability and rollout before submission, and do not skip it if time allows.
- Validate each candidate script by direct inspection and a small hand-check of indices. Only cite notebook hypotheses actually marked supported, and make sure their tests correctly implement the pre-registered estimand. Keep time for model files, check, and submit; this episode exhausted its budget without a submission.

## Findings

- Data: 3 training and 2 validation recordings, 2500 points each, dimensionless u1/u2/u3, dt=0.1; no missing values. Lag-1 training correlations are strongly persistent and cross-correlated (u1→u2 .816, u2→u1 .811, u1→u3 .407, u2→u3 .481; source-at-t rows and target-at-t+1 columns). These correlations do not establish causal edges.
- Valid test H1: linear instantaneous u3 contribution to d(u1)/dt conditional on u1,u2 had HAC p=.7765, not significant at .01. H3: linear u2 contribution to d(u1)/dt had HAC p=.05679, also not significant at .01. Neither result excludes nonlinear/delayed effects.
- Correctly formed H6 calculation: linear u3 contribution to d(u2)/dt had coefficient -0.03514, HAC SE .03523, p=.31858; no evidence at .01.
- H2/H4/H5 results were recorded supported, but subsequent script inspection found their derivative construction was wrong: only the next-time term's variable index was substituted, leaving the prior-time term at u1. Disregard these edge claims and rerun correctly in episode 2.
- Training leave-one-recording-out change-prediction means were approximately .01195 for a linear polynomial, .01031 for degree 2, and .00864 for degree 3; there is weak generalizable predictive signal and complexity did not help in this comparison. No final model was submitted.
