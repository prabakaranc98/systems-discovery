## Strategy

- Start with an executable data report: per-recording lengths, units, ranges, missing values, timestep, and within-recording autocorrelation/cross-lag correlations. Never difference across recording boundaries.
- For time-series systems with strong persistence, avoid random row train/test splits. Compare candidate state-to-change models by leaving out entire recordings; when only a few recordings exist, report the limitation and bootstrap contiguous held-out blocks rather than treating every row as independent.
- For graph screening, compare nested conditional predictors of each target's next-step change: all measured current states versus omission of one putative source. Use whole-run holdout and block-bootstrap a paired loss difference; an existence claim should use an error-controlled criterion. Predictive dependence conditional on observed variables is not proof of direct causality if latent drivers may exist.
- Begin with simple linear dynamics. Explore nonlinear terms only with held-out-recording evaluation; polynomial fits to noisy numerical derivatives can be unstable. Convert derivative equations to one-step predictions using the supplied timestep.
- Rank every source-target pair in the graph. Keep unsupported/unexamined pairs at low confidence rather than omitting them; omit only pairs whose absence was actually tested.
- Reserve steps for model validation: run the workspace `check`, inspect rollout/stability/coverage failures, make a targeted revision, and check again before submitting when the budget permits. Compare validation one-step R² to the provided baseline; an apparently plausible graph is not enough if predictive performance does not improve.
- State alternatives explicitly (serial dependence, shared trends, latent states, overfit, few independent runs). Record scripts that reproduce every test and make sure their printed statistic matches the notebook value.

## Findings

- Variables u1, u2, u3 are dimensionless, positive, sampled every 0.1 time units. Train comprises three runs of 2500 points; validation comprises two runs of 2500; observed data have no missing values. Lag-1 self-correlation is about 0.983–0.993.
- Supported H1 (edge-test script): u2→u1 improves leave-one-recording-out change prediction conditional on other observed states; normalized MSE reduction 0.013891, block-bootstrap 90% interval [0.008457, 0.019405]. This is a direct-edge candidate, not immune to latent confounding.
- Supported H2 (edge-test script): u3→u2 similarly improves conditional prediction; normalized MSE reduction 0.013533, interval [0.009208, 0.017930]. Latent confounding remains an alternative.
- Supported H3 (prediction-test script): pooled leave-one-recording-out linear predictor R²=0.016813 for one-step changes; by variable u1 0.020572, u2 0.019520, u3 0.008678. Skill is modest.
- A pooled linear derivative model was submitted; graph ranks u2→u1 and u3→u2 highest and retains lower-ranked other pairs because their absences were untested. Validation one-step R² was 0.0198, equal to the supplied VAR(1) reference (0.0198); thus it did not demonstrate an advantage over VAR(1). No training-data `check` was run in the first episode.

## Episode 2 update

- When continuing a study, preserve prior tests and target the agenda's unaddressed pairs rather than repeating the report. The same conditional LO-recording block-bootstrap screening can assess several edges, but intervals crossing zero should be labeled inconclusive, not absent.
- In this system, u1→u2 had weak positive predictive support, whereas u1→u3, u2→u3, u3→u1 were unresolved. Quadratic ridge features did not improve recording-held-out prediction. A final graph should rank evidence while retaining untested/inconclusive pairs.
- `check` passed rollout and push stability here, so retaining the linear equations was justified. This model's validation R² tied (did not beat) the linear VAR reference. Always describe that limitation rather than overclaiming mechanism or performance.
