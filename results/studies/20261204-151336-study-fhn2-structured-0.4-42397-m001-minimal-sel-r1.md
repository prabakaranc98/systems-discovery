# Study: fhn2 · `20261204-151336-study-fhn2-structured-0.4-42397-m001-minimal-sel-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0315 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1996242, Requested 9078. Please try again in 160ms. Visit 

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| agent | no valid submission | – | – |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.312 |
| SINDy (equations, model) | – | 69% / 17% | 0.546 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|

## Discovery trace (lab notebook)

1 observations, 3 hypotheses (2 supported, 1 refuted), 3 tests, 0 decisions; 104 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 separate recordings of 3000 points each; validation has 2 × 3000, uniformly sampled at 0.1 time units. All a1,b1,a2,b2 and t are complete with no missing values; state variables dimensionless. Ranges/train means and lag correlations are in report output. State autocorrelation at lag 1 is | inconclusive |
| H1 | 1 | hypothesis | a1 has a direct predictive effect on the instantaneous change in a2 beyond a2's own state (a2,b2), consistent with a cross-pair edge a1→a2. · predicts: Adding a1 to a held-out-recording model for Δa2/dt, conditional on a2 and b2, reduces prediction MSE by more than 2.5 block-bootstrap standard error | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: delta_mse=0.00018777858427699345; block_se=0.00046107525759845236; t_stat=0.4072623312191015; baseline_mse=0.09720347721925858; full_mse=0.09701569863498158; nblocks=59 | refuted |
| H2 | 1 | hypothesis | The one-step dynamics are substantially nonlinear: a cubic polynomial state model predicts changes better than a linear VAR on an unseen recording. · predicts: A full cubic polynomial regression reduces the average held-out transition squared error versus the linear model by at least 20%. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: linear_sse=22.233045783543623; cubic_sse=8.613578543052988; relative_reduction=0.6125776635863109; linear_r2_changes=-1.0079203405741044; cubic_r2_changes=0.22208681032221034 | supported |
| H3 | 1 | hypothesis | After accounting for the nonlinear self-dynamics of a2, a1 still has a direct predictive effect on Δa2/dt, supporting a1→a2. · predicts: Adding a1 to the conditional cubic local model [1,a2,b2,a2³] significantly lowers held-out MSE by at least 2.5 block-bootstrap standard errors. · refines H1 | inconclusive |
| T3 | 2 | test | tests H3 with `test_h3.py`: delta_mse=0.005988347642037991; block_se=0.0019514833110108468; t_stat=3.0686132995603703; baseline_mse=0.02917013345560388; full_mse=0.02318178581356588; nblocks=59 | supported |

Sessions: [s01](20261204-151336-study-fhn2-structured-0.4-42397-m001-minimal-sel-r1/s01.md) · [s02](20261204-151336-study-fhn2-structured-0.4-42397-m001-minimal-sel-r1/s02.md)

## The agent's notes at the end

```
Episode 1 summary
- Data report: report.py; train 3 recordings × 3000, validation 2 × 3000; dt=.1, no missing values, variables dimensionless. Extremely high lag-1 autocorrelation (~.999), and a1/a2 and b1/b2 are strongly correlated.
- H1 (linear a1→a2 conditional on a2,b2): refuted as a predictive screening effect on held-out recording 2; ΔMSE=0.000188, block-SE=.000461, t=.407. This does not establish absence.
- H2 (cubic polynomial improves held-out transition prediction): supported over 3 recording folds, relative SSE reduction .613 (linear SSE 22.233; cubic 8.614), standardized ridge alpha=1.
- A follow-up H3 tested a local cubic baseline for Δa2, then added a1. Its script produced ΔMSE=.00599, block-SE=.00195, t=3.07 (50-step blocks), suggesting nonlinear conditioning reveals a1 signal missed by H1. H3 could not be recorded before the episode ended; rerun/record it before relying on it.
- build.py fitted 35 polynomial terms (degree ≤3) on train and created model.py, equations.json, graph.json. Check construction/correctness; submit/check had not been run. Model is a global ridge cubic transition model, equations are derivative terms (10× the fitted transition coefficients). Graph scores are rough based on cross-linear coefficients, not adequately tested. Validation has not been used for fitting.
- Next: record/test H3 if possible, investigate nonlinear conditional effects and direct vs synchronization confounding; perform check() for rollout/stability; refine equations and graph ranking; retain recording-level holdout and block uncertainty. Do not treat correlations as causal.
```
