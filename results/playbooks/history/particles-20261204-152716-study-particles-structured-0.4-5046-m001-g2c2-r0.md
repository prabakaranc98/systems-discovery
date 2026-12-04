## Strategy

- Start with a reproducible data report: group by recording, verify sampling interval, missingness, lengths, ranges, autocorrelation and lagged correlations. Never difference across recording boundaries.
- For existence claims under strong temporal autocorrelation, pre-register an error-controlled test. Circularly shift a predictor within each recording by offsets larger than short lags to preserve its serial structure while disrupting same-time alignment. For multi-edge claims, adjust for multiplicity. Treat raw pooled correlations as descriptive, not causal.
- For coefficient uncertainty in time series, resample aligned predictor/response blocks within independent recordings rather than individual rows; use simultaneous lower bounds when testing multiple positive effects. Inspect coefficient stability by recording as a separate diagnostic. Carefully check whether the requested confidence bound is the lower (small) quantile, not the upper quantile.
- Separate model screening from claims of absence. Rank tested-supported links highest, untested links as uncertain, and omit only pairs whose absence was genuinely tested.
- Fit sparse, physically motivated models and compare held-out recordings, not randomly shuffled rows. For state changes, model Δx and Δv; avoid differencing at run boundaries. Consider exact discrete transition fitting when the observation interval is not tiny.
- Always run `check` before submission: inspect rollout/stability and term count, even when one-step fit is good. Reserve sufficient episode steps for check and submit. Compare final validation score with baselines, but do not infer graph correctness from one-step score alone.

## Findings

- Data are `x1..x4,v1..v4`, three 4000-row training recordings and two 4000-row validation recordings, dt=0.05 s, no missing values. Position ACF at lag one is about 0.998; velocity ACF about 0.97.
- H1/T1: supported own-particle kinematic links v_i -> x_i. Each position-increment regression on own velocity had R² 0.9876–0.9890; a circular-shift test gave p=0.002 with 499 shifts.
- H2/T2: supported positive adjacent-position links into accelerations for the chain. Conditional linear coefficients for x1->v2, x2->v1, x2->v3, x3->v2, x3->v4, x4->v3 were 0.306–0.368; minimum Bonferroni block-bootstrap lower bound was 0.1266 (block length 200).
- Other graph links and exact functional form remain unestablished. A linear derivative model with all position and velocity inputs plus intercepts, Euler-integrated at 0.05 s, scored validation one-step R² 0.5228, essentially the provided VAR(1) reference 0.5231. Stability check was not run.
