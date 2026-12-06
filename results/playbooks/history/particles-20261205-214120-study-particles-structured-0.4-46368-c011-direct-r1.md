## Strategy

- Begin with a standalone data report that prints per-file and per-recording lengths, ranges, missingness, units/assumptions, autocorrelation, and lagged cross-correlations. Never difference across recording boundaries.
- For physical time series, examine finite-difference kinematics and separately fit derivative/acceleration targets against midpoint state. Use interpretable conditional models for causal screening; a predictive VAR is not itself evidence of direct edges.
- Pre-register each test and criterion. For strongly autocorrelated runs, resample contiguous blocks within each recording (rather than individual rows); replicate signs/effects across independent recordings. State explicitly that controlling observed state cannot rule out arbitrary latent common causes.
- For predictive model choice, use leave-one-recording-out validation rather than random transition splits. Compare average per-variable R² of changes, not just state R². A simpler mechanistic model can be inferior for one-step forecasts because of discretization/noise; follow the preregistered result rather than the preferred interpretation.
- Inspect generated graph coverage: every omitted directed pair asserts absence, so omit only pairs with actual absence tests. Rank supported direct claims above predictive-only or screened/unresolved pairs, and keep graph scores distinct from model coefficients.
- Run the truth-free check before submission, including multi-step rollout, perturbation stability, equation term count, and graph coverage. Dense VAR equations may predict well but are not a sparse causal explanation. Reserve enough steps for check and submit.

## Findings

- Data contain 3 training and 2 validation recordings, 4000 samples each, at dt=0.05 s; no missing data. Units for positions were not given, so meters were only assumed in the report.
- H3 supported: all four own velocity-to-position derivative slopes are near 1, with block-bootstrap lower bounds above 0.9989.
- H1 supported: x2 has a positive conditional coefficient on particle 1 acceleration (estimate 0.368; block-bootstrap 95% interval [0.231, 0.520]), replicated with positive sign in all three training recordings.
- H2 supported: five other tested directed nearest-neighbor position-to-acceleration coefficients were positive; minimum block-bootstrap 95% lower bound 0.166. Some per-recording estimates at the right end were noisy. These observational direct-edge interpretations assume the measured state adequately captures relevant causes.
- H4 refuted: a midpoint linear-acceleration predictor did not outperform VAR on leave-one-recording-out prediction; mean R² gain was -0.00680, with VAR better in all three folds.
- Submitted full-train VAR model attained validation one-step change R² 0.5231, equal to the provided VAR(1) reference. Check: 10-step training rollout change R² 0.539; pushes of 1 and 3 SD moved at most 0.47 and 0.69 data ranges. The graph was incomplete (14/56 directed pairs), and omitted pairs should not be treated as confidently absent.
- Do not turn a nonsignificant or failed equivalence-bound test into an absent-edge claim. A failed small-effect bound is inconclusive about whether the effect exists; keep that pair in graph.json at a low but nonzero rank unless absence is directly supported.
- For linear mechanical systems where one-step change prediction is the objective, compare the state-transition VAR against physically structured acceleration models using recording-level folds. If physical prediction loses, retain VAR for prediction while keeping graph/equations causal interpretation separate. The transition fit can still be a dense forecasting model, not a causal graph.
- Graph files should enumerate all ordered pairs when absence has not been tested: explicit low scores encode unresolved pairs without silently claiming their absence.
