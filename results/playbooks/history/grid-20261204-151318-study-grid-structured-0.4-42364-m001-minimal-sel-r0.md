## Strategy
- Start with an executable data report: lengths by recording, ranges/units, missingness, autocorrelation, lagged cross-correlations. Never difference across recording boundaries.
- For smooth physical systems, derive finite differences within recordings and fit the expected mechanistic basis directly. For phase/power systems try kinematic phase increments and sparse sine-of-phase-difference acceleration terms, plus local damping and intercept.
- Screen structural candidate terms by leave-one-recording-out prediction, fitting all competing pair terms and local state controls simultaneously. Use a pre-registered conjunction statistic over candidate links; report held-out improvement and caveat that few recordings and autocorrelation limit uncertainty.
- Compare nonlinear mechanism against a dense VAR by whole-recording cross-validation before claiming a predictive advantage. A tiny relative SSE improvement is weak evidence, even when direction is positive.
- Build the one-step model directly from fitted derivatives and timestep. Run the truth-free check before submit: examine multi-step rollout and perturbation stability. Keep graph rankings unique and valid: cover every required non-self ordered pair exactly once, rank supported highest, untested middle, tested absences lowest; don't add self-loops unless the format counts them.
- Record the observation before any hypotheses; register thresholds before tests; scripts must be standalone and printed result/value must match exactly. Make time for check and submit within the step budget.

## Findings
- This system is a five-bus power network with high autocorrelation, 3 train recordings and 2 validation recordings, no missing values, and 0.05 s sampling.
- Supported H1: relative phase follows the frequency difference: phase-change regression R²=.98923, slope=.99164 versus dt*(w_i-w1).
- Supported H2: held-out-recording sine-coupling tests support bus connections 1-2, 1-5, 2-3, 2-4, 3-4, 4-5. Minimum among six leave-one-recording-out pair-term improvements was 4.77%; screening of other pairs was near zero.
- Supported H3 only modestly: sparse swing-type model LOO SSE improvement over VAR(1) was .112% relative, so don't overstate predictive superiority.
- Current fitted coefficients are in equations.json/model.py. Check results: mean one-step change R²=.580, 10-step rollout .859, stable under 1/3 SD pushes (largest 0.61/0.77 data ranges). No validation submission/result yet.
