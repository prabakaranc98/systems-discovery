## Strategy

- Begin with a standalone data-report script: per-recording lengths, ranges/units, missingness, autocorrelation and lagged cross-correlations. Keep runs separate; never compute differences across recording boundaries.
- With noisy/highly autocorrelated time series, inspect finite-difference noise and compare adjacent-step versus nonoverlapping longer-interval drift estimates. Use multiple interval lengths, but remember longer intervals yield fewer effectively independent samples and may alter the drift being estimated.
- For existence claims, preregister a directional p-value/CI criterion, fit conditional drift models rather than relying on raw lagged correlations, and account for within-run dependence (e.g. HAC) and recording offsets. Mention residual risks such as latent drivers, nonlinear effects, and limited numbers of independent runs. A nonsignificant coefficient is not evidence of absence.
- Prefer whole-recording holdout for prediction checks to avoid adjacent-time leakage. A leave-one-recording-out linear-drift baseline was useful; quadratic/cubic models generalized worse in this small-run setting. Compare against persistence, and use a held-out validation score only through the submission mechanism.
- Fit and submit an explicit Euler update consistent with equations.json; fit rates as change/dt. Rank all ordered cross-variable pairs by a transparent screening score unless absence was directly tested. Do not overstate ranked associations as established causal edges.
- Run the truth-free check tool before submission when budget allows; it can reveal rollout instability and excessive terms. Save budget for creating files, recording test results, and submitting; an unrecorded exploratory test cannot support a submission claim.

## Findings

- Three training recordings and two validation recordings, each 2500 samples at dt=0.1; variables are complete. Lag-1 autocorrelation is high (train approximately 0.980–0.993), so ordinary correlations and naive standard errors are unsafe.
- H3 supported: a pooled linear drift model predicts held-out-recording one-step changes modestly better than persistence; mean LOO R²=0.01627, with per-variable mean R² [0.02058, 0.01954, 0.00870].
- H1 did not meet its preregistered criterion: conditional quadratic model u3 coefficient in du1/dt = -0.3722, HAC SE=0.2747, one-sided p=0.08769 (required p<0.01). H2 likewise did not meet its criterion: u2 coefficient in du1/dt = +0.07664, SE=0.14757, one-sided p=0.69823. Neither result tests all nonlinear versions of those edges or establishes an absence.
- Submission #1 used pooled linear Euler dynamics and retained/ranked all six cross-variable pairs. Validation one-step R²=0.0198, matching the supplied linear VAR(1) reference. This is a predictive baseline, not a validated causal graph or complete equation discovery.
