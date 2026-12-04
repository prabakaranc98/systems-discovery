## Strategy
- Start with a standalone report that reads all original files and exactly reproduces lengths, ranges, missingness, units, autocorrelation, and lag correlations. Treat pooled lag correlations as screens, not decisions.
- Do not difference across recordings. With few short trajectories, use recording-held-out validation rather than random transition splits; reserve independent recordings for confirmation when available.
- For existence claims, pre-register controls, hypotheses, statistic and threshold before running scripts. Screened edge tests require correction over the full family (e.g. Bonferroni max-|t|); group evidence for at least one effect does not establish each member. A predictive association is not a direct causal effect. Include recording/time/perturbation controls where appropriate, while noting serial dependence and hidden perturbations can invalidate simple iid OLS inference.
- Investigate distinct driver classes/branches (e.g. self versus cross-gene) before tuning prediction models. Maintain explicit statuses for supported, refuted and unresolved pairs; do not call nonsignificance absence.
- For small data, compare persistence and simple self-only mean reversion/ridge against larger VARs with recording-held-out prediction. Shrink/limit terms; fit changes rather than levels when useful. Keep prediction equations distinct from causal graph assertions.
- Before submission run the provided truth-free `check`; inspect rollout, push stability, term count and graph coverage. Ensure model.py imports in sandbox and returns same-shaped next states. Rank all untested pairs provisionally; omit a pair only after testing absence. Submit before episode budget expires.

## Findings
- Episode 1 system findings and evidence are documented in `notes.md`: H1/H2 group conditional-association tests supported with limitations; H3 validation of candidate G1→G5 inconclusive. No individual causal edge/absence is decided. Model not yet checked or submitted.
