## Strategy
- For short multivariate time series with separate perturbation recordings, report lengths, units, missingness, variable ranges, autocorrelation, and lagged associations before modeling. Keep recording boundaries intact.
- Evaluate prediction by leaving out whole recordings, not random transitions: adjacent samples are autocorrelated and random splitting leaks trajectory-specific information.
- Compare changes against a zero-change/persistence baseline. Standardize input features and strongly shrink multivariate regressions when there are few transitions relative to predictors; weak regularization can catastrophically overfit. Pre-register the regularization strength/criterion rather than selecting and reporting the best CV result as if independent.
- Treat broad lagged correlations as screening statistics only. Common perturbations, shared trends, and autocorrelation can mimic regulation. For causal claims, use conditional tests, robust error control, and preferably intervention/replication evidence; do not omit untested pairs from a graph.
- Translate fitted discrete changes into per-time-unit derivatives consistently with the sample interval. Run the truth-free multi-step rollout and perturbation stability check before submitting; one-step fit alone is insufficient.
- Keep a submission slot if a candidate lacks a meaningful and robust improvement. Clearly distinguish provisional predictive equations from identified biological mechanisms.

## Findings
- Data comprise three training recordings and one validation recording, each 21 samples from t=0 to 1000 at 50-unit intervals, with ten normalized genes and no missing values (report.py). The perturbation is removed at t=500 per the episode brief.
- Lightly penalized state-to-change ridge (alpha=1) failed held-recording prediction: pooled change R²=-1.32797. Strongly penalized standardized ridge (alpha=300) had held-recording pooled change R²=0.04049 (H2 supported as a modest magnitude result; H1 alpha=1 refuted).
- The submitted alpha=300 linear model achieved validation one-step change R²=0.0447, versus persistence 0 and the provided linear VAR reference -1.814. This supports a small predictive gain only, not regulatory causality.
- Lagged associations were broad and compatible with common trajectories/perturbations. No individual regulatory edge or edge absence was established. The submitted graph ranks all ordered distinct pairs using descriptive lagged-change correlations, and its coefficients/equations are provisional.

## Update from DREAM4 short-trajectory episode
- Strongly regularized linear state-to-change ridge (standardized alpha=300) was a robust small predictive gain: LO-recording pooled change R² 0.0405 and validation 0.0447. More shrinkage alpha=1000 was below 0.02 (0.0192); a cubic expansion was severely overfit (-2.52). Do not generalize the alpha-300 result to gene-level causal edges.
- With only 3 short training recordings, polynomial expansions and edge-level inference are particularly underidentified. Keep all untested graph pairs in the graph with low-confidence screen ranks; do not imply omitted means absent. Repeatability of the same validation score is not independent evidence.
