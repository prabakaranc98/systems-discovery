## Strategy

- Start with a reproducible report of ranges, missingness, per-recording lengths, and within-recording autocorrelation / lagged correlations. Never calculate transitions across recording boundaries.
- For highly persistent telemetry, predict one-step changes rather than levels. Evaluate entire held-out recordings, not random adjacent rows, to avoid leakage. A degree-2 polynomial basis plus ridge can provide an efficient nonlinear baseline using only NumPy/SciPy; standardize inputs/features and regularize.
- For an edge candidate, compare nested full/reduced predictors on the same held-out recordings, removing all terms involving the proposed source. Use a paired bootstrap over recordings and pre-register the threshold. A predictive improvement is still not proof of causality; latent operating regimes, policy and omitted variables remain alternatives.
- Record the exact statistic in a final explicit script print line; a successful run is not enough if the harness cannot match the recorded number. Be careful about feature-index mappings and Python variable names in generated model code.
- Run check() before submit: syntax/runtime, rollout and stability checks can catch issues not revealed by one-step fit. Leave budget for check and submission. Verify generated model constants and names by importing/running predict locally.
- Rank all ordered pairs in graph.json if unsupported pairs have not been tested for absence; omit only pairs with an actual absence test. Label model-based scores provisional rather than causal. Keep equations.json consistent with the submitted model and the allowed term grammar.

## Findings

- Training data: 151,414 rows, 242 separate drives, seven variables, no missing values. Lag-1 autocorrelations are exceptionally high, particularly SOC, OAT and accessory loads; raw lagged correlations are confounded by slow trends.
- Supported H2: a degree-2 ridge model from current state to one-second changes generalizes across a held-out 20% of drives. Mean across-variable change R² was 0.12395 and grouped-record bootstrap q05 was 0.11743 (criterion >0.01). Per-variable R²: speed .533, current .070, voltage .245, SOC .010, OAT approximately zero, heater .002, AC .007.
- H3: the candidate speed_kmh → current_a nested predictor gain was .00183, but paired-drive bootstrap q05 .000323 did not exceed the pre-registered .001 threshold. It is not supported.
- The first model submission failed at runtime because `PAIRS` was named `_PAIRS`; model.py was patched afterward. The generated quadratic equations and graph importance ranking remain a predictive approximation, not identified causal mechanics; they still need runtime checking and a successful hand-in.

## Episode 2 lessons
- A second random grouped-drive split is a useful sensitivity replication, but do not call it independent external validation if it draws from the same training corpus.
- Nested feature-family drop tests can show directional predictive asymmetry on heldout drives; they do not establish causal direction where electrical variables are jointly determined or latent regimes persist. Record both directions when comparing a pair.
- Before graph submission, confirm every ordered pair (including self-pairs if desired) is present and score all entries; leaving a pair out explicitly asserts absence. Keep an explanatory separation between ranking scores and tested causal edges.
- Existing standardized quadratic ridge model passed rollout checks and beat the provided VAR validation reference, so avoid speculative model replacement after one successful submission.
