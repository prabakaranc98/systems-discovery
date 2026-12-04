## Strategy

- Start with a reproducible data report: per-recording lengths, units, ranges, missingness, and autocorrelation/lag correlation. Never compute differences across recording boundaries.
- For time series with strong persistence, forecast *next-step changes* rather than levels. Hold out entire recordings/drives to prevent leakage; report macro per-variable metrics and per-recording robustness. Raw lagged correlations are only screening signals, not causal evidence.
- Match tests to the submission interface: if `predict(X)` receives only a single state, validate state-only models. Historical-difference features may improve forecasting but cannot be submitted unless reconstructible from the state.
- For candidate edge existence, control for other measured state levels and recent changes, absorb recording-specific baselines where reasonable, and use recording-cluster robust uncertainty. Preregister confidence-bound or p-value criteria. A failed stringent significance cutoff is inconclusive, not proof of no edge. State explicitly that observational results can still reflect time-varying confounding, sensor synchronization, or shared trends.
- Keep scripts deterministic and have `record` result strings exactly reproduce all printed values; the harness rejects mismatches. Run scripts immediately before recording. Use fewer exploratory calls and leave time for `check` (rollouts/stability/coverage) and submission; check the submitted model, not just its one-step fit.
- Rank all source-target pairs in `graph.json`; omit an edge only if its absence was tested. Separate fitted predictive ranking from causal confidence. Ensure model equations and `model.py` implement the same dynamics and include constants.

## Findings

- Episode 1 used clean one-second EV telemetry with 242 training and 81 validation drives; all seven variables had no missing observations. Strong autocorrelation was present in most channels.
- Supported H1 prediction test: using state plus recent first differences achieved 0.15649 macro change R² on 48 held-out drives. This uses history and therefore does not directly match the stateless prediction interface.
- Supported H2: drive-demeaned cluster-robust regression found positive conditional battery-current association with next voltage change (standardized coefficient 0.5533; 99% CI 0.4936–0.6130). It is observational, not intervention evidence.
- H3 current→SOC was inconclusive at 99% CI (estimate 0.0148; interval −0.00352 to 0.03305).
- A state-only evaluation printed held-out mean R² 0.0980, near VAR reference 0.097, but the corresponding notebook test was rejected due harness reproducibility; do not treat it as tested.
- Submitted regularized state-only linear VAR-style changes, all 49 ranked pairs; validation one-step R² 0.0971, matching the reference with no improvement. No training `check` was run before submission due the episode step budget.
