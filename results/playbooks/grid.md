# Playbook: grid

## Strategy
- Begin with a data report: sample counts per recording, variable ranges/units, missingness, autocorrelation, lagged correlations. Keep recordings segmented; never difference across boundaries.
- Use prior notebook/report work rather than restarting. Check which hypotheses are already supported and choose a falsifiable replication, extension, or alternative-method test.
- Treat high autocorrelation as a warning against naive row-wise significance. Prefer recording-level holdout or blocked validation. With few recordings, label the limits and avoid presenting fold averages as strong precision estimates.
- For power-grid-like data, test relative-angle kinematics first: finite-difference each phase within recording and compare to the corresponding frequency difference. Replicate per recording as a stronger check.
- For frequency acceleration, screen local intercepts/damping and sine of pairwise phase differences on a sparse candidate topology. Evaluate edge removal/addition by recording-held-out prediction. Predictive gains are evidence of utility, not intervention-level causal identification.
- Fit derivative equations from adjacent states divided by dt, or fit increments directly with appropriate scaling. Include the known time step in Euler predictions. Check angle sign conventions, especially the reference bus whose phase is zero.
- Do not impose shared/reciprocal endpoint coefficients just because they are physically attractive. Test endpoint estimates and blocked predictive performance; a tiny CV gain may not warrant a strong structural claim. Keep constrained and unconstrained variants available when possible.
- Pre-register the statistic and threshold before running each test. Report alternatives (shared forcing, autocorrelation, regression collinearity, small number of folds) and what the design does or does not rule out.
- Keep graph ranking complete: score supported candidate links high, tested absences low, untested pairs low/intermediate; omit only pairs whose absence was explicitly tested. Distinguish frequency-frequency kinematic relations from phase-to-frequency coupling edges.
- Run the truth-free check before submission: one- and multi-step rollout, stability under 1/3 SD pushes, term count, graph coverage. Check consistency among `graph.json`, `equations.json`, and runnable `model.py`.
- Use validation submissions sparingly. A tiny held-out gain may be noise; prioritize recording-held-out training comparisons and submit a stable simple model. Cite supported hypotheses only for the claims they warrant; label untested structure provisional.

## Findings
- Episode 1 data report (O1): three 4,000-sample train recordings, two 4,000-sample validation recordings, dt=0.05 s, no missing values; frequency units unspecified and phase angles radians.
- Relative-angle kinematics are strongly supported: pooled R²=0.9893 in H1; replicated across individual training recordings in H6 with minimum R²=0.98696.
- Six sinusoidal coupling pairs have predictive support: (1,2),(1,5),(2,3),(2,4),(3,4),(4,5). Removing each increased held-out SSE by 1.74%-2.49% SST (H2/H4). Four other screened physical pairs (1,3),(1,4),(2,5),(3,5) had maximum held-out gain 0.0076% SST (H3). These are predictive, observational findings.
- Frequency acceleration equations use bus-local intercept and damping plus supported sine phase-difference terms. Pooled independent endpoint estimates are generally around 1.8-2.1 for coupling coefficients and damping around -0.5; endpoint coefficients differ by at most 0.4105 (H7 refuted the preregistered <0.30 criterion). A common-per-edge variant had a small LOSO predictive gain of 0.000142 fraction SST (H8).
- Episode 2 shared-coefficient model validation one-step change R²=0.5874 (independent fit=0.5873); VAR(1) reference=0.588. Truth-free checks: 10-step change R²=0.859 and stable 1/3 SD pushes.
