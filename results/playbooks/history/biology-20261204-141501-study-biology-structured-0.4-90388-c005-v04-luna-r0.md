## Strategy

- First produce a reproducible data-report script with per-recording lengths, ranges, missingness, units, autocorrelation, and lagged correlations. Do not difference across recording boundaries.
- With very few short time series, use whole-recording held-out evaluation, not random transition splits. Compare changes against persistence (zero increment); use pooled SSE but inspect fold-specific outcomes too. An in-sample score is not enough.
- Regularize strongly and keep feature libraries small. A state-to-increment linear ridge can fail across conditions; quadratic expansions can severely overfit when there are fewer trajectories than features. Smooth kernel ridge can be a candidate, but a barely positive grouped-CV gain is fragile and does not establish validation performance.
- Treat perturbation schedules, serial autocorrelation, and common trajectories as confounders of raw cross-lag correlations. For existence claims, register an error-controlled test; distinguish prediction from causal inference. Rank graph candidates from screening statistics, but do not call coefficients proof of edges.
- Use check() before submitting: high training one-step fit may deteriorate over multi-step rollouts. Test pushed states for stability, and review whether equations, graph and predict implementation are coherent. A black-box predictor and a separate equation approximation should be described honestly.
- If perturbations are switched on/off at a known time but the prediction API has no time/intervention input, note that limitation: the transition law may be non-autonomous in the recorded setting, and state-only forecasting can fail for unseen perturbations.

## Findings

- System is DREAM4 gene-expression data with ten variables, 50-unit sampling, 21 samples per recording, three training recordings and one validation recording. Values are complete and normalized expression; differences must remain within recordings.
- Training whole-recording CV: standardized linear ridge on levels to predict increments (alpha 10) scored -0.609 against persistence. Pairwise quadratic ridge (alpha 10) scored -12.78. Gaussian RBF kernel ridge (lengthscale 1, alpha .1) scored +0.00649, a tiny advantage with one of three folds worse than persistence.
- The first RBF submission achieved validation one-step R² -0.0433 (persistence is 0; stated VAR reference -1.8144). Truth-free training check: one-step change R² .988, 10-step .556, and push tests bounded. The grouped-CV result was not enough to predict the new perturbation.
- Recorded trajectories change direction following removal of perturbations at t=500. The supplied predict(X) interface omits time and intervention identity. No causal edges were validated; the submitted full graph is a provisional ranking from linear coefficients, and equations are weak approximations, not identified biology.

## Episode 2 update
- For this DREAM4 setup, a broad RBF kernel (standardized state, lengthscale 2, alpha .5) was more robust than own-gene mean reversion and modestly beat persistence in all three leave-one-recording-out folds. It gave a small positive validation change R² (+.0227). Keep this as a baseline candidate, not a strong claim; use held-out recordings and disclose tiny sample size.
- Restrict graph output to the 90 non-self ordered pairs. Include all pairs if absence was not tested; scores based on ridge coefficients are only screening ranks, not edge evidence. Do not let excellent in-sample/rollout fit stand in for causal validation.
