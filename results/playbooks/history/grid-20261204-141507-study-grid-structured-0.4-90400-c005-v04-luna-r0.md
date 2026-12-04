## Strategy

- Start with a standalone data-report script: per-recording lengths, ranges/units, missingness, lag-1 autocorrelation, and lagged correlations. Keep recordings separate at all differencing and validation boundaries.
- For smooth kinematic variables, fit increments and validate across entire held-out recordings; report coefficients and out-of-recording R². This was effective for angle dynamics.
- For noisy coupled systems, use physically structured regressions (e.g. pairwise sine differences) on increments, pool recordings, and perform leave-one-recording-out checks against a simpler baseline. Holding out complete recordings is stronger than random transitions when time series are autocorrelated.
- Fit/compare a simple self-dynamics baseline and coupled model; report held-out gain. Aggregate predictive success does not establish every candidate edge. Correlated candidate terms and ablation redundancy make edge-level claims fragile; use conditional edge tests or stable coefficient/ablation evidence before assigning high graph confidence.
- Track equation feature sign conventions explicitly (especially pair orientations), and ensure equations.json and model.py are algebraically identical. Run the provided truth-free `check` for rollout/stability/coverage before submission; then submit and use validation only as the final prediction feedback.
- Register thresholds before running tests. For existence claims use controlled p-values/intervals; for predictive claims use held-out performance and discuss confounding, autocorrelation, and model redundancy.

## Findings

- H1 supported (T1): relative phases obey Δphi_i ≈ 0.05(w_i−w1), held-out recording R²=0.9884; all four coefficients close to ±0.05.
- H2 supported (T2) only at aggregate level: a shared pairwise sinusoidal phase-coupling model predicts frequency increments across recordings (mean held-out R²=0.2596 vs 0.0122 for own-frequency-only). This establishes useful phase-mediated prediction but not the individual network topology.
- Individual bus links remain uncertain. Full pairwise candidate coupling terms were used for a predictive fit; shared-term estimates and the exploratory edge-1–4 ablation reveal redundancy. Do not treat every included edge as established.
- A provisional model/graph/equation submission set exists but was not checked/submitted in episode 1. Fix equation sign consistency, run `check`, and complete submission in episode 2.
