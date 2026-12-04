## Strategy
- Start by writing and running a standalone report script for each split: lengths by recording, time step, variable ranges and units, missingness, within-run autocorrelation, and lagged correlations. Never difference across independent recordings.
- Make hypotheses before tests. For causal screening with autocorrelated time series, use conditional predictive comparisons and contiguous folds; preserve source autocorrelation in null surrogates (e.g., within-recording circular shifts), and control familywise error across tested directed pairs. State the error-control threshold in advance. Do not interpret marginal p-values as established edges.
- Be cautious with high-degree polynomial models: they have many terms and can generalize badly, as shown by large negative blocked-CV gains. Compare low-complexity linear/ridge and low-degree models; report held-out gain and null calibration. Shared latent drivers and slow trends can still confound observational edge tests.
- Separate predictive evidence from causal-graph evidence. A small positive blocked-CV change R² can justify a practical predictor, not a causal arrow. Rank all ordered pairs in graph.json and leave out only pairs whose absence was actually tested.
- Fit transitions directly for the submitted one-step predictor. If equations.json gives continuous-time derivatives, scale transition increments consistently with dt in model.py. Keep runnable imports/functions and matching variable order.
- Run the truth-free check before submitting: inspect one- and multi-step rollout, push stability, term count, and graph coverage. Do not exhaust the episode step budget without submitting; validation reports prediction only, not graph correctness.

## Findings
- This episode's data had 3 train and 2 validation recordings, 2500 observations each, dt=0.1, and no missing values; change noise was substantial.
- The cubic causal screen was inconclusive: u1→u2 was suggestive but did not pass the preregistered familywise threshold. No graph conclusion was established.
- A pooled linear VAR improved blocked-CV prediction of changes over persistence, but only modestly (R²≈0.012); predictive evidence does not identify direct causation.
- The linear candidate was stable in training pushes and had check rollout change R² .009 at one step and .118 at 10 steps. This is not validation performance.
