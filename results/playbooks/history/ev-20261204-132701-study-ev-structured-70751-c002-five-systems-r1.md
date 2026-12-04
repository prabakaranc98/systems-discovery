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
