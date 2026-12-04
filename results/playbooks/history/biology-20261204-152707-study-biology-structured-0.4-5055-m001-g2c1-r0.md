## Strategy

- First create and run a reproducible data-report script. Report recording-wise lengths/time, units, missingness, ranges, autocorrelation and lagged correlations. Include within-recording computations; never make a transition across recording boundaries. Ensure the observation record reproduces the script output exactly.
- With few short recordings, evaluate models by holding out whole recordings rather than random rows. Compare increments against persistence and a simple mean-reverting baseline. Pre-register the score and threshold before running a test; a joint predictive result does not establish individual edges.
- Start with a strongly regularized low-dimensional model. In this episode, multi-output ridge on one-step increments with an intercept was more defensible than unregularized dense regression. Polynomial feature expansions were unstable and generalized poorly in exploratory leave-one-recording-out tests. Tune shrinkage only on training folds, not validation.
- Perturbations and shared temporal trends can create large lagged correlations. Do not interpret those as direct causal edges without conditional, intervention, or replicated evidence. If graph edges are untested, rank pairs with a clearly labeled screening statistic and avoid claiming untested absences.
- Run the provided truth-free check before submission: review one- and multi-step rollout performance, push stability, equation term count, and graph coverage. A good one-step fit can still diverge. Keep equation units consistent with the sampling interval and make `model.py` implement the same one-step map.
- Treat validation as a final prediction estimate only; it does not reveal whether the graph or equations are correct. Preserve a submission opportunity when possible.

## Findings

- This DREAM4 dataset contains 10 normalized expression variables, 3 training recordings and 1 validation recording, with 21 time points per recording at 50-unit intervals and no missing values.
- H1, a pre-registered ridge increment-prediction test (alpha=1), was supported: leave-one-recording-out mean per-gene change R² = 0.0763 compared with persistence. There were only three held-out folds, so this is modest and uncertain evidence of predictive information, not causal identification.
- The submitted regularized linear increment model obtained validation one-step change R² = 0.1175, against a supplied linear VAR(1) reference of -1.8144. Training check: one-step change R²=0.186 and 10-step rollout change R²=0.551; the largest 10-step displacement after 1-SD pushes was 0.80 data ranges and after 3-SD pushes was 1.47 ranges.
- The causal graph is unresolved. Lagged associations and ridge coefficient rankings are only screening evidence in these few perturbation trajectories; all 90 ordered pairs were listed, with no pair's absence tested.

## Episode 2 addendum

- A standardized-predictor ridge with alpha=1 was not interchangeable with the original unscaled ridge: its whole-recording LOO mean per-gene change R² was -1.323. With only 40 training transitions in each fold, predictor standardization made this fixed penalty too permissive for low-variance genes; do not assume standardization helps without held-out-recording evaluation.
- A diagonal (own-gene-only) ridge alpha=1 predictor also generalized modestly (LOO mean per-gene change R²=0.0694), corroborating that own-state and shared temporal/perturbation patterns can explain much of the positive signal. This does not identify regulatory edges.
- Retained the unscaled all-gene ridge model: its LOO mean change R² was 0.0763, its validation R² was 0.1175, and its 10-step training rollout check remained bounded (R²=0.551; push moves 0.80 and 1.47 data ranges at 1 and 3 SD). Coefficients are graph screening ranks only; with three perturbation recordings, do not turn ranking into edge assertions or non-edge exclusions.
