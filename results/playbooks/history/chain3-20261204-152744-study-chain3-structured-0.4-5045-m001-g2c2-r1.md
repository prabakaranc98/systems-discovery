## Strategy

- Start with a runnable data-report script: report recording lengths, dt, units, missing values, per-variable ranges, autocorrelation and lagged relationships. Group by recording; never difference across boundaries.
- With separate runs, use leave-one-recording-out evaluation as a practical defense against memorizing a trajectory. Compare simple drift models on held-out whole runs, and report per-target scores as well as aggregate scores. Use changes as the prediction target when the requested score is on predicted changes.
- Pre-register a useful effect-size threshold for model comparisons; existence claims require error control (e.g. p-value or confidence bound), while grouped predictive comparisons can have practical improvement thresholds. Make test scripts print exact statistics and ensure `record` values match their output exactly.
- Screen directed predictors by full-model ablation and grouped held-out improvement, not only contemporaneous correlation. Keep predictive evidence distinct from proof of direct causation; indirect effects, shared causes, autocorrelation and few independent recordings remain concerns. Near-zero gains are not strong evidence of absence unless the absence test is adequately powered.
- Try low-complexity model families first. Polynomial expansions can increase CV scores yet fail a preregistered practical gain; avoid assuming complexity is beneficial. Inspect extrapolation and positivity/boundary behavior.
- Before hand-in, create runnable `model.py`, `equations.json`, and `graph.json`; use `check()` on the files before submission when the step budget permits. Preserve time for submission; validation feedback is only one-step R² and does not validate the graph. Rank graph edges, omit pairs only when absence has been screened, and keep uncertain conclusions provisional.

## Findings

- System has three positive dimensionless quantities sampled every 0.1 units. Train/validation each contain 2500 points per independent recording and no missing values; validation excursions extend beyond the training range. Training lag-one autocorrelations are high (~0.98–0.99).
- A linear drift was submitted with edges s2→s1, s1→s2, s2→s3, and s3→s2. Grouped held-out edge ablations supported these as predictive links (minimum gain 0.0537 in change R²; gains 0.2767, 0.1183, 0.0587, 0.0537 respectively). This is predictive evidence, not definitive direct causal identification.
- The screened links s3→s1 and s1→s3 had near-zero gains (0.000879 and -0.000146), so were omitted provisionally; absence is not firmly established.
- Cubic polynomial features improved grouped change R² over linear by only 0.006974 (means 0.186883 vs 0.179909), below the preregistered 0.01 threshold. Broad claim of practical cubic benefit was refuted.
- Submitted model validation one-step R² was 0.1639, matching the stated linear VAR(1) reference to displayed precision. No score improvement was achieved.
