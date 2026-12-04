## Strategy
- Begin with a standalone report script that reads separate recordings safely and reports sample counts, ranges/units, missingness, within-record autocorrelation, and lagged correlations. Record and rerun it before hypotheses.
- Treat lagged correlations and screening as candidate ranking only, never edge decisions. For existence claims, pre-register conditional effects, controls, hypotheses, and error-controlled criteria; use held-out recordings for confirmation and adjust for all screened candidates. Clearly state whether group claims mean at least one or all effects.
- For serial time series, avoid iid standard errors. Use HAC/block-aware inference segmented by recording; state bandwidth and residual autocorrelation limitations. Independent recording confirmation is especially useful after screening.
- Prefer direct conditional tests over prediction gains when deciding graph edges. Predictive score improvements establish predictive association, not direct causation; nonsignificance does not establish absence. Use equivalence bounds for meaningful absence claims.
- When physical structure suggests a nonlinear law, test its fixed prediction on an unused recording. A compact structural equation can extrapolate well, but do not treat its terms as causal without conditional tests. Fit constants using training data only and test rollout/stability with `check` before submission.
- Preserve untested branches and rival explanations across episodes. Investigate a distinct driver class or unresolved branch before spending more effort tuning one predictor. Compare with simple baselines and distinguish training checks from validation outcomes.

## Findings
- No system-specific findings in this strategy file. See notes.md for the current episode's evidence and unresolved questions.
