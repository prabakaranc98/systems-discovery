## Strategy

- Begin with a standalone data report: recording lengths, dt, variable ranges/units, missingness, autocorrelation, and lagged correlations. Keep transitions within recordings.
- Pre-register each test and ensure scripts print the exact reported values; the notebook harness checks reproducibility and that the test statistic is printed.
- For highly persistent sampled dynamics, model changes (x[t+1]-x[t]) and evaluate held-out recordings, not random shuffled rows. Use simple linear VAR as baseline. Compare additions using the same folds and metric.
- Joint feature-set improvements are prediction evidence, not proof of any component edge; do not make per-edge graph decisions from a failed/successful joint test. Test candidate edges conditionally and account for effective sample size/autocorrelation.
- Explicit Euler finite differences can be very noisy; failure of a sampled kinematic equation need not mean the continuous law is absent. Try smoothing/aggregating or fitting the discrete transition directly.
- Sine feature expansions can be collinear and add little in limited angular ranges; compare against linear state models using held-out recordings. A failed nonlinear feature screen is not proof of no physical coupling.
- Submit a compact, stable model and use the training-only rollout/stability check before finalizing; keep all fitted constants in model.py.

## Findings

- Data: three 4000-row recordings, nine complete variables sampled at 0.05 s. Frequency lag-1 correlations .975-.976; phase correlations .993-.996 (report.py).
- H1 (refuted): simple explicit-Euler relation Δphi_i=.05(w_i-w1) did not predict increments (minimum R² -.193774), test_kin.py. Interpretation is limited by noisy sampled increments.
- H2 (refuted): pairwise sine phase-difference features did not improve leave-one-recording-out frequency-change R²; mean score changed from .254655 to .253778 (test_models.py). This does not establish absence of nonlinear physical coupling.
- H3 (supported, joint prediction only): adding all phase variables to frequency-only predictors improved held-out frequency-change R² from .010182 to .254655 (test_phaseinfo.py). The test does not resolve individual bus edges.

## Episode 2 addendum
- Replicated aggregate phase predictive value with a contiguous within-recording final-25% holdout: all-state minus frequency-only frequency-change R² was +0.238730 on average, positive in all 3 recordings. This remains predictive evidence; latent load/state confounding means it does not settle individual edges.
- A linear state VAR obtained validation change R² 0.5880, exactly matching the provided VAR(1) reference. Training-only checks found 0.580 one-step change R², reasonable 10-step rollout behavior, and bounded pushes. Prefer this stable model over unsupported extra nonlinear terms.
- Avoid interpreting the coefficient-ranked graph as identified topology. All 72 non-self ordered pairs are retained as ranked candidates because individual non-edges were not adequately tested. Prior sine-feature augmentation did not help.
