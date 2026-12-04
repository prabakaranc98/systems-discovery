## Strategy

- Begin with a standalone data-report script: lengths/recordings, dt, units, missingness, ranges, autocorrelation and cross-lag correlations. Keep recordings separate for all alignment and differencing.
- Record the report before hypotheses. For causal-edge existence claims, pre-register a significance criterion with error control (e.g. a confidence bound or HAC p-value), and decide individual edges only from pair-specific evidence. Use `about` for asserted edges and record a script whose printed statistic matches the test result exactly.
- Highly autocorrelated time series make raw correlations and iid regression standard errors unreliable. Prefer held-out recording/block prediction for model comparisons. HAC/Newey-West covariance within recordings is useful as a sensitivity correction for regression edge tests, but explicitly note remaining long-memory, omitted-variable, synchronization, and observational-causality concerns. Never join recording boundaries.
- Small, scientifically motivated nonlinear basis expansions can substantially improve change prediction over a linear VAR. Use nested tests and held-out recordings to constrain complexity. Separate predictive model improvement from a conclusion about every individual term.
- Put state-to-state dynamics in equations (derivative convention) and have `predict` return next state. Check the numerical time-step conversion carefully. Use `check` before submitting: one-step success does not establish multistep stability. Budget enough steps for writing files, checking, and submission; this episode ran out before `check`.

## Findings

- In this system's data, 3 training and 2 validation recordings each contained 3000 complete samples at dt=0.1, with dimensionless variables. Series were very autocorrelated and the a1/a2 and b1/b2 pairs were highly synchronized.
- H1: held-out recording change R² improved from 0.3573 for linear VAR to 0.7521 with a1^3 and a2^3 features (supported).
- H2 and H3: HAC (lag 20) conditional regressions found positive a1 -> a2 and a2 -> a1 coefficients, respectively (0.2906 and 0.3063; one-sided p printed 0.0 for each; supported). Interpret as conditional predictive dependence, not definitive intervention evidence.
- The submitted model uses coupled FHN-like dynamics: activator cubic self-limitation, local inhibitory recovery, symmetric activator coupling, and slow recovery. Validation one-step R² was 0.5407, above the VAR(1) reference of 0.314. It has not yet passed `check` for stability or rollout.
