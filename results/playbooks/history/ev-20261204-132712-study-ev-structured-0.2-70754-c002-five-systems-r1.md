# Playbook: EV telemetry (one sample/second)

## Data and scoring
- Columns in order: speed_kmh, current_a (negative = battery discharge), voltage_v, soc_pct, oat_c, heater_w, ac_w; dt=1 s.
- Typical episode has 242 train recordings and 81 validation recordings. They are separate drives: make transitions only between adjacent rows within the same recording; never difference across boundaries.
- Score is validation one-step R² of predicted changes, averaged equally across seven variables. Persistence scores zero; linear VAR(1) approximately 0.097. Split validation/tuning by recording, not rows.
- This episode: no missing values, 151,414 training rows; lag-1 autocorrelation is extremely high for most state series. Lagged correlations can reflect persistence/shared drive context, not direct causation.

## Best tested predictive strategy
- Targetwise ridge polynomial regression on the current state, predicting ΔX; `model.py` returns X + predicted delta. Normalize input states, build all monomials through degree, standardize feature columns, and ridge-fit per target. Recommended settings (zero-index variables in parenthesis):
  - speed (all 7): degree 4, alpha 300
  - current (first 6, excluding AC): degree 3, alpha 1
  - voltage (first 6, excluding AC): degree 3, alpha 1
  - SOC (speed/current/SOC/heater/AC): degree 3, alpha 1000
  - OAT (speed/voltage/SOC/heater/AC): degree 3, alpha 1000
  - heater (speed/current/OAT/heater/AC): degree 3, alpha 1000
  - AC (speed/OAT/heater/AC): degree 3, alpha 10000
- Recording-group 5-fold cross-validation gave mean R² 0.12809 vs linear VAR 0.09541 (difference +0.03268). Full-training fitted validation results: [0.53785, 0.08740, 0.27453, 0.00490, 0.00180, 0.01026, 0.00443], mean 0.13159. Most improvement comes from speed and voltage; auxiliary channels have near-zero skill.
- `fit_artifacts.py` exports `model.py` and `equations.json`. Inference is in normalized feature space for numerical stability. Equation expansion has many terms; preserve every nonzero coefficient. Threshold-pruning raw monomial coefficients can cause a large mismatch.

## Causal evidence and caveats
- Sparse tested graph: current_a -> voltage_v (score 0.82). Conditioned whole-recording folds: adding current to a linear Δvoltage model increased R² from 0.02816 to 0.19602; partial slope +0.02524 V/A. This is strong predictive evidence consistent with terminal voltage response, but common battery-management state and autocorrelation mean it is not proof of direct causation.
- current_a -> soc_pct is unresolved, not to be asserted based on this test: incremental held-out ΔSOC R² was just 0.000233 and partial coefficient had the unexpected sign (−5.92e-5 pct/A). SOC updates/estimation and collinearity may dominate.
- speed_kmh -> current_a did not meet the preregistered predictive threshold: increment 0.000627 vs threshold 0.01. A failed predictive test does not imply traction power is physically irrelevant; speed alone may be a poor proxy for acceleration, grade, or driver demand.
- Current/speed coupling, heater/AC/load relationships, and temperature control are not established just by lagged cross-correlations. Distinguish predictive equations from causal graph.

## Recommended next run
1. Reuse the whole-drive folds and polynomial benchmark; explore restrained additive splines or local-linear features only for speed, current, voltage. Keep existing model unless gains are stable on grouped holdout.
2. Avoid overfitting weak auxiliary outputs and causal claims. Seek credible quasi-interventions, condition on measured controls, and test held-out increments with controls before adding graph edges.
3. Before submission verify that `graph.json`, `equations.json`, and `model.py` all exist. The submission tool rejects missing graph files.

## Episode 1 reproduction/addendum
- Re-fitting the recommended target-specific polynomial settings and using within-recording transitions reproduced validation mean R² 0.131595 (target R²: speed .53785, current .08740, voltage .27453, SOC .00490, OAT .00180, heater .01026, AC .00443), above the linear VAR reference .09706.
- Use `create_artifacts.py` to refit, `model.py` for normalized polynomial inference, and `equations.json` for equivalent expanded raw monomials. `verify_artifacts.py` checked the equation expansion against the predictor (max discrepancy ~1.1e-10).
- Current-to-voltage causal evidence was reproduced: conditioning on all other present states, grouped heldout pooled R² for Δvoltage rose .0271 -> .1794 when current was added (+.1523); current slope was positive in all five folds (~.022-.027 V/A). Keep causal graph sparse; do not treat state prediction as causality.
- The CV score averaged per-fold R² is unstable on nearly static outputs (heater had one strongly negative fold); pooled held-out transitions or variablewise validation interpretation is preferable. Preserve the prior recommendations and use validation only for final evaluation.

## Episode 2 addendum (retuning result)
- A five-fold grouped-CV grid over polynomial degree 2–4 and ridge alpha suggested degree/alpha of speed 3/300, current 4/1000, voltage 3/1000 (pooled CV R² .5570/.0910/.2443 vs baseline .5523/.0662/.2402). However, refitting these choices on all training drives produced validation scores .5338/.0821/.2660 for those targets and mean .12904, all lower than the established baseline mean .13159. This is an instructive cross-drive selection failure: retain the original configuration unless another candidate wins on genuinely independent drives, not just the same grid CV.
- Final submission restored the baseline and scored .1316. The sparse current_a -> voltage_v graph and expanded-equation/predictor match remain unchanged. `tune.py` documents the unsuccessful search; `create_artifacts.py` currently contains the validated baseline settings.
