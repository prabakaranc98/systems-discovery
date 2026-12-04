## Strategy

- Begin with a reproducible report covering per-recording lengths, ranges/units, missingness, within-recording lag-1 autocorrelation and source-to-next-target correlations. Do not difference across recording boundaries.
- For sampled physical systems, register physical kinematic identities before fitting; test them with fixed coefficients on held-out recordings rather than refitting to validation.
- For dynamics, fit differential/increment models using transitions wholly within recordings. Compare physical nonlinear models with simpler baselines on held-out recordings, pre-register a metric and threshold, and report per-target as well as pooled performance.
- Separate predictive value from causal identification. High autocorrelation and coherent shared trajectories can create spurious cross-variable effects; demand consistency across recordings or an independent test before asserting graph edges.
- Use a second parametrization (e.g. symmetric versus unrestricted coupling) as a falsification check. Penalize extra degrees of freedom through held-out performance; an apparent fit gain in train alone is not evidence.
- With noisy finite-difference derivatives, compare one-step changes directly and be cautious about inferred coefficients. Consider smoothing or integrated/discrete-time fits, bootstrapping by recording, sparse model selection, and explicitly testing edge-removal alternatives.
- Before submission, execute model.py-compatible prediction checks, confirm column order and output shape, and verify equations.json matches model.py. If validation shows a hybrid model adds essentially nothing, prefer the simpler predictor.

## Findings

- This episode's data report found three train recordings of 4,000 points each at 0.05 s, no missing values, high lag-1 autocorrelation, and four phase variables in radians; frequency units are undocumented.
- Tested evidence: relative phase kinematics `dphi_i/dt = w_i-w1` supported on validation (increment R² 0.9891).
- Tested evidence: symmetric damping plus sinusoidal phase interaction improved validation frequency-increment SSE by ~20.8% over damping-only (ratio 0.7916), but residual prediction was modest and this does not identify specific edges.
- Tested evidence: unrestricted directed sine coupling failed to beat symmetric coupling (SSE ratio 0.99976); linear VAR-style state regression beat the symmetric swing model by ~0.0566 mean frequency R². Interpret the latter as predictive, not causal.
- Exploratory combined linear+sine model produced only ~0.000024 mean frequency R² improvement over linear. Specific network topology remains uncertain; signed symmetric fitted interactions were stable across recordings but include two negative couplings, so further topology tests are warranted.
