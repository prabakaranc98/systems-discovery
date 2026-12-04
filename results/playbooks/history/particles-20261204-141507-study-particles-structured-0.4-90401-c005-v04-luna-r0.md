## Strategy

- Start from the existing observation report if one already exists; otherwise produce a script reporting lengths, units, ranges, missingness, autocorrelation and lagged correlations. Keep independent recording boundaries intact.
- For strongly autocorrelated series, avoid random row splits. Prefer leave-one-recording-out evaluation and compute pooled errors on held-out recordings. Report the exact target, baseline and metric.
- Separate predictable kinematics from noisy force laws. For physical position/velocity data, fit increments and test position-increment relations separately from acceleration dynamics.
- Preregister the statistic and criterion before running a test. A predictive or magnitude miss is not evidence of absence. Existence claims need error-controlled inference (for example p-values, confidence bounds or e-values).
- For autocorrelated coefficient inference, use an explicit HAC or block-based method, keeping lags within each recording and preserving run boundaries. Explain the chosen lag, number of independent runs, and remaining shared-trend/unmeasured-confounder caveats. An omnibus test supports a family effect, not every member edge individually; adjust for multiplicity for edge-specific claims.
- Compare compact structured models with a full model under identical grouped folds. Tiny held-out gains should not justify elaborate equations, but failure of a prediction threshold does not refute a small real effect.
- Keep model equations and model.py synchronized; verify units (derivative vs per-step coefficient), feature order, coefficient orientation, and one-step return shape. Use the truth-free check for rollout stability and equation term count before submission when the step budget permits.
- Graphs should rank every non-self ordered pair; omit none unless its absence has actually been tested. Distinguish supported edges, screened/uncertain pairs, and refuted pairs. Do not interpret low prediction gain as evidence of no causal edge.
- Reserve enough episode budget for file edits, the final check, and submit. A validation score alone cannot verify the graph or equations; report that limitation.

## Findings

- Data report O1: three independent training recordings, 4000 samples each at 0.05 s, no missing entries; four positions and four velocities. Strong lag autocorrelation makes recording-level holdout essential.
- H2: position increments are strongly predicted from current velocities (pooled Δx R²=0.9883); self velocity coefficients were close to the 0.05 s sample interval and cross terms negligible. Supported.
- H5 replicated the kinematic prediction by holding out complete recordings: pooled Δx R²=0.988289. Supported.
- H7 compared estimated own-velocity slopes to fixed 0.05: CV R² gain=0.0000970, below the preregistered 0.0001 threshold. Retained the simple fixed-step relation; this narrow prediction miss is not evidence against kinematics.
- H1 and H3 from the prior episode missed their prespecified prediction gains. H4 in this episode similarly found banded-vs-full acceleration model gain 0.000869 < 0.001. These are prediction/magnitude failures, not proof that position forces are absent.
- H6 HAC family-level test of six neighboring position coefficients in full-state acceleration regression: Wald chi-square=68.0871, 6 df, p=1.008e-12; all point estimates were positive. This supports existence of an adjacent-position effect family, but individual edges and causal interpretation remain less certain due to only three recordings, HAC's finite-lag approximation, and possible unmeasured shared forcing.
- Final model uses xdot≈v and pooled full linear acceleration terms. Submission #2 validation one-step change R²=0.5228, equal to submission #1 and close to the supplied VAR(1) reference (0.523); no validation improvement was shown.
