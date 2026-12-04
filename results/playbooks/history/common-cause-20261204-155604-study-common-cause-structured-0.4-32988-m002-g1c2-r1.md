## Strategy

- Begin with a standalone report script printing per-variable ranges/units/missingness, per-record lengths, autocorrelation and source(t)-target(t+1) correlations. Segment every calculation by recording; never difference across recordings.
- For persistent noisy series, inspect changes as well as levels. Screen conditional drivers with regressions of Δtarget on all current observed variables and recording-specific intercepts; compute a Newey–West HAC covariance with an explicit lag bandwidth (e.g. 20). Report signs/slopes separately by recording to detect pooled/run-level artifacts.
- Register edge hypotheses and thresholds before running tests. For existence claims use error-controlled p-values/CI and specify statistic. Stronger evidence combines HAC serial-correlation control, recording offsets, and coefficient sign consistency across independent runs. State that latent confounding remains possible. A failed significance test does not prove absence.
- Prefer simple linear dynamics when higher-order polynomial terms are unstable in leave-recording-out evaluation. Convert per-step change coefficients to derivatives by dividing by timestep; model one-step states as X + dt*f(X). Fit only constants that have a defensible across-run interpretation.
- Use the truth-free check iteratively: inspect one-/multi-step rollout, push stability, term count and graph coverage. If a consequence fails, make a targeted change and check again. Keep equations.json and model.py exactly synchronized. Rank tested supported edges above untested pairs; omit a pair only after testing its absence.
- Important procedural caution: reserve steps for a final check and submission. Do not make a last-minute model edit after the final check without checking it again; update notes and strategy before the episode closes.

## Findings

- This run concerned three dimensionless observed variables with dt=0.1; the train set has three separate 2500-row recordings and validation two. See notes.md for evidence and numerical results.
- Supported conditional predictive links: u1→u2 (H1/T1, positive; HAC p=4.43e-21) and u2→u3 (H2/T2, positive; HAC p=1.19e-6), both sign-consistent in all three training recordings. All three own-state slopes were negative (H3/T3; maximum HAC p=2.46e-5). These do not exclude latent common causes.
- Current candidate equations are linear in levels, and the last edited candidate removes common constants. It has not been checked or submitted; do not treat the numerical dynamics as validated.

## Episode 2 update

- Screened the remaining four cross-links with run-intercept conditional regressions, HAC lag 20, and four-test threshold .0125. All were non-significant; label as inconclusive rather than absent. For later systems, leave weak evidence in the graph at lower score.
- Leave-one-recording-out testing found no predictive benefit from a shared intercept (ΔR²=-0.0000739); maintain intercept-free linear model unless a stronger grouped CV test suggests otherwise.
- Submitted model reached validation one-step R²=.0123; do not over-interpret tiny gaps from the VAR reference. Maintain equations/model synchronization and all-pairs graph coverage. For future episodes, reserve a second submission only for changes supported by grouped CV or other evidence.
