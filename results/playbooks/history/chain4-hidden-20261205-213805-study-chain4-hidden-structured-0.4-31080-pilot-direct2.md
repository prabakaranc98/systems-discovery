## Strategy

- Begin with an executable data report for run lengths, sampling intervals, units, ranges, missingness, within-run autocorrelation and lagged correlations. Reset all temporal features at recording boundaries.
- For strongly autocorrelated data, avoid raw lagged correlations and random row-wise validation. Use contiguous temporal blocks with a short embargo, and use leave-one-recording-out validation when enough independent runs exist. Keep the target as a one-step change when the score concerns changes.
- Pre-register a falsifiable statistic and threshold before running tests. A small blocked-CV ΔR² is predictive evidence only; it is not direct causal evidence. A direct-edge claim must address hidden common causes. If the study is observational and has no valid intervention, instrument, or other identification strategy, explicitly leave directness inconclusive.
- Separate predictive, magnitude, and existence claims. Existence claims require controlled error evidence (p-value, confidence bound, or e-value); do not refute existence because a prediction gain or effect size misses a threshold.
- For conditional prediction screening, compare nested models that control for previous state and relevant current variables. Discuss measurement noise, collinearity, common trends/drivers, fold variation, overfit, and limited independent runs. Replicate important results using a distinct validation design such as holding out entire recordings.
- Compare compact linear current-state change models against richer nonlinear models using identical blocked folds. In this episode quadratic state monomials did not yield a meaningful average predictive gain, despite modest benefit for one target; do not add complexity without cross-validated evidence.
- Fit model.py and equations.json consistently to the same discrete increment convention and variable order. Run the training-only check before submission: inspect multi-step rollout, push stability, number of terms and graph coverage, not just one-step fit. Preserve model behavior at plausible state ranges.
- Rank graph edges by the strength of tests and distinguish those addressing confounding from merely predictive tests. Keep unexcluded/untested pairs at modest scores rather than claiming their absence. Only omit an ordered pair after an adequate absence test.
- Reserve steps for model check, final file review, and submission. Use a submission as a validation score only; it does not validate causal graph correctness.

## Findings

- System observations: train has 3 independent recordings and validation has 2, each 2500 samples at dt=0.1; all three observed variables are positive and dimensionless; no missing values; strong lag-1 autocorrelation. See report.py and lab entry O1.
- Predictive edge u1→u2: H3 supported by blocked-CV incremental ΔR²=0.005294; H8 replicated using leave-one-recording-out ΔR²=0.002133. It is a predictive relation, not identified direct causation; hidden common causes remain possible.
- Conditional predictive additions to Δu1 from u3 and u2 did not reach threshold (H1 -0.000986, H2 0.000506). Conditional current u2→Δu3 and u1→Δu3 likewise failed thresholds (H6 -0.000174, H7 -0.000111). These failures do not rule out direct edges.
- Pooled linear current-state increments were supported as a modest predictor (H4 blocked-CV mean per-variable R²=0.01637). Quadratic enrichment was refuted at the pre-registered mean gain threshold (H5 observed 0.000990 versus >0.003).
- Submitted equations/model are the pooled linear increment fit. Training-only check was stable with 10-step rollout R²=0.128, and submission #2 achieved validation one-step R²=0.0198, matching the VAR(1) reference. This is predictive adequacy, not causal validation.
- Graph file retains all six pairs with u1→u2 ranked highest. No other direct edge is securely identified; direct causal interpretation is unresolved due to observational data and possible unobserved common causes.
