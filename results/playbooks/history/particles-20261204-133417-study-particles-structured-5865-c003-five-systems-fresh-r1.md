## Strategy

- Start with a script-based report of every recording's length, ranges, missingness, ACF, and lagged correlations; never concatenate recordings before forming lags. State units only when established.
- For position/velocity systems, test fixed `dx/dt=v` as a physical baseline on within-recording increments. It is often extremely strong and does not require fitting.
- For force identification, finite-difference velocity to estimate acceleration, but explicitly account for amplified thermal/noise variance. Report the acceleration prediction R2 and do leave-one-recording-out tests rather than random row splits.
- Compare a full cross-state regression against a simpler own-state baseline using a pre-registered *incremental* held-out criterion. A small improvement can be statistically stable yet not useful; do not overstate magnitude.
- Fit candidate structural coefficients separately on pooled train and independent validation recordings. Coefficient sign/recurrence is useful evidence, but conditional estimates can be distorted by correlated positions. Separate predictive evidence from graph evidence.
- Use restrained, physically interpretable equations (kinematics plus local linear forces/damping as a baseline); avoid turning small noisy coefficients into graph edges. Check the actual `predict(X)` implementation and JSON files before submission.
- Score predicted changes per variable, especially velocity changes, as position increments can dominate the average. Compare against persistence and the provided VAR benchmark. A simple model can match a VAR score without resolving detailed causal structure.
- Record alternatives such as autocorrelation, shared trends, collinearity, and thermal noise; use recording-held-out checks to reduce overfit. An outcome just below a threshold refutes that effect-size claim, not necessarily the existence of a weaker causal effect.

## Findings

- Data: 3 training and 2 validation recordings, 4000 observations each, sampled every 0.05 s; columns are x1..x4 then v1..v4; no missing values; units unspecified.
- Supported H1: position increments are well described by `0.05*v`, with held-out increment R2 0.9882.
- H2's claim of a cross-state gain greater than 0.005 in acceleration R2 was refuted at its preregistered criterion: leave-one-recording-out full-vs-own-state gain 0.00368.
- Supported H3: all immediate-neighbor position-to-acceleration coefficients exceeded 0.1 in separate train and validation fits (minimum 0.1755), though their predictive contribution is modest and correlated positions remain a caveat.
- Submitted local linear kinematics/force model scored one-step validation change R2 0.5227; VAR(1) reference was 0.5231. This score supports predictive adequacy, not exact graph recovery.
