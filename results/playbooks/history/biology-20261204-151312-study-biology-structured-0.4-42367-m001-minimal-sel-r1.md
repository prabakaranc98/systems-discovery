## Strategy

- Start with a self-contained data report: recording lengths, units/ranges, missingness, autocorrelation and lagged correlations. Preserve recording boundaries; never difference across recordings.
- With very few short recordings, test whole-recording holdout rather than random row splits; random splits leak highly autocorrelated trajectory information. Pre-register the metric and threshold, and distinguish pooled R² from per-variable average R².
- Treat lagged correlations and regression coefficient magnitudes as screening evidence, not causal proof: shared time trends, perturbations and autocorrelation can create apparent edges. Do not omit graph pairs unless their absence was tested.
- Compare against persistence early. Strong shrinkage may limit overfit, but even a tiny positive pooled CV score can mask very poor per-variable performance. Inspect target-wise scores, rollout and perturbation/push stability before submission. A nonlinear feature expansion with very little data can catastrophically overfit.
- If perturbation timing is known in the data, check changes at onset/removal against other intervals. State-only models cannot access time directly; large external input effects can make a causal state-only fit invalid. Keep uncertainty explicit.
- Use `check` before submitting. It is a warning, not a substitute for validation: prefer a stable baseline when learned dynamics fail rollout or stress tests. Preserve one submission for a robust fallback when possible.

## Findings

- This dataset contains three 21-point training recordings and one 21-point validation recording of ten normalized-expression genes, sampled at 50-unit intervals; there are no missing observations.
- Perturbation-boundary intervals (0→50, 500→550) had mean change norm 0.511 versus 0.255 for other training intervals (ratio 2.005; H2). This supports strong boundary-associated transients, though with only three recordings it does not prove the perturbation is their sole cause.
- A standardized linear ridge state-to-change model (alpha=100) gave pooled leave-one-recording-out change R² 0.0157, barely above persistence (H1). This did not establish any individual edge.
- The fitted ridge model failed the stability/prediction checks (one-step change R² -1.356, ten-step -13.518; stress push up to 3.19 data ranges) and validation score was -2.7175, worse than the stated VAR(1) reference (-1.8144) and persistence (0). Coefficient-based graph rankings are exploratory, not confirmed topology. No reliable causal graph or equations were identified in this episode.
