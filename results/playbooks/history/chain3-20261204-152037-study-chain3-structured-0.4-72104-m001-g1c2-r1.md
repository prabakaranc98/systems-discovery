# Playbook: chain3

## Strategy
- Begin with a reproducible script reporting lengths, ranges, units, missingness, within-recording autocorrelation and lagged correlations. Respect recording boundaries.
- Treat lagged correlations and screenings only as candidate ranking. For derivative/state models, condition on the full measured state and distinguish an omnibus “at least one” result from individual edge decisions.
- For existence claims, pre-register a conditional effect, controls, comparison set and multiplicity correction. HAC/Newey-West can address residual autocorrelation; segment recordings instead of joining them. Explicitly retain hidden-driver and small-independent-recording caveats.
- Separate edge existence from predictive R². A weak prediction score does not refute an edge. Prefer recording-held-out confirmation for prediction and unused recordings/independent methods for selection-confirmation.
- Do not interpret polynomial terms or one-step fit as causal edges or correct equations. Run rollout and 1/3 SD push checks before submission; compare simple baselines. If check or validation prediction is poor, do not continue tuning the same predictor before testing another driver class/rival.
- A small-count independent recording set means very high row counts do not equal many independent trajectories; block/HAC inference and broad uncertainty statements are needed. Newey-West significance still does not eliminate hidden confounding.

## Findings
- This system has an observed-state group existence result only: H1/T1 supports at least one nonzero quadratic conditional derivative effect among six cross-variable directions, with all-state adjustment, HAC lag 20 and Bonferroni 6 (minimum p=0 underflow, cutoff .00833). It does not resolve any one edge.
- Individual H1 Wald screens ranked s2->s1, s1->s2, s2->s3, s3->s2 above s3->s1 and s1->s3, but none received individual tests. No directed pair is a verified absence.
- The quadratic one-step model submission scored validation R²=.0495, below the VAR(1) reference .1639. `check` was not run. Rollout, stability, pushed response, and equations remain unverified. Exploratory LO-recording quadratic prediction (.1882) was not registered/tested and must not be cited as a decided result.
