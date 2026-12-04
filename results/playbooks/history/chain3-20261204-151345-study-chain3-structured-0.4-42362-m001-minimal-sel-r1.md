# Playbook: chain3

## Strategy
- Start with a self-contained data report: per-recording lengths, time step, ranges, missingness, autocorrelation and lagged cross-correlations. Never difference across recording boundaries.
- High persistence makes raw lagged correlations poor causal evidence. Use nested, conditional transition models and hold out whole recordings to avoid within-trajectory leakage. Interpret predictive edge screens cautiously: shared drivers and nonlinear misspecification remain alternatives.
- Polynomial transition regression of Δx from current x is a useful practical baseline. Fit on training only, compare model complexity on held-out recordings, and do not assume that a flexible polynomial generalizes: degrees 3–4 performed worse than degree 2 here. Embed a one-step map in model.py, and ensure equations.json represents its corresponding derivative (Δ coefficients / dt).
- Preregister threshold and statistic before testing. For practical absence screening, state the model class and threshold and frame the result as negligible incremental prediction, not absolute causal absence.
- Use `check` before submit: one-step accuracy does not reveal unstable multistep rollouts or bad push stability. This episode ran out of protocol steps before check, so that remains an important uncompleted check.

## Findings
- System observations: 3 independent training runs and 2 validation runs, 2500 points each, dt=0.1, no missing data; validation has a broader state range than training.
- H1/T1 supports predictive s1→s2 and s2→s1: conditional degree-2 LO-recording-out relative SSE gains 0.1321 and 0.2720.
- H2/T2 supports s2→s3: gain 0.05994. H4/T4 supports s3→s2: gain 0.06688.
- H3/T3 found s1→s3 and s3→s1 each negligible in the specified degree-2 LO-recording-out screen (maximum gain 0.000334 < 0.01). This does not rule out effects outside the observed domain or effects missed by the polynomial screen.
- Submitted quadratic one-step transition model reached validation one-step R² 0.2457 (VAR(1) reference 0.1639). It was not checked for multistep stability during this episode.
