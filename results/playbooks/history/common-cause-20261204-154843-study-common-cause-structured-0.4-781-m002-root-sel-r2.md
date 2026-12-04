## Strategy
- Start with a standalone data-report script that prints run lengths, variable ranges/units, missingness, within-run autocorrelation, and lagged cross-correlations. Never difference across recording boundaries.
- For slow, highly autocorrelated series, do not infer edges from raw correlations. Model within-run one-step changes (or derivative with known dt) and assess added-source predictive value conditional on the target's own state and other observed states.
- Register the test and threshold before running it. For prediction evidence, use contiguous blocked folds within each recording or whole-recording holdouts; adjacent random train/test splits leak temporal information. Interpret predictive gains as support for a useful edge candidate, not definitive causality: hidden common causes and measurement error remain.
- For existence claims, use an error-controlled test; for predictive screens, state the held-out metric and threshold in advance. A failed prediction criterion does not prove an edge absent. Record alternatives and limitations explicitly.
- Start with a simple linear derivative/VAR model. Add polynomial, interaction, or trigonometric terms only if blocked validation improves; high-order bases can overfit or extrapolate badly. Compare several block splits when possible.
- Finite differencing amplifies observation noise. If derivative fits have low R², investigate smoothing/state-space or errors-in-variables approaches, but validate without crossing run boundaries and avoid smoothing across held-out boundaries.
- Convert fitted derivatives to one-step states consistently (`X + dt * drift`); ensure variable column order matches the dataset. Rank all tested pairs in graph.json and omit an edge only when its absence was actually tested.
- Inspect graph/equations/model formats, run the truth-free `check` (rollout and stability), then submit. Reserve steps for both check and submit; a strong one-step score can still have unstable rollouts.

## Findings
- This section is specific to the recorded system; see `notes.md` for episode evidence and next steps.
