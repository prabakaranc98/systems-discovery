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

## Episode 1 verification and handoff
- Re-ran the fixed strategy rather than relying only on the old report. Deterministic 5-fold recording-held-out CV (never split transitions randomly across a drive) gave per-variable mean R² 0.095260 for linear VAR and 0.129740 for target-specific polynomial ridge, a +0.034480 gain. The fixed target configurations and penalties above reproduced the prior recommendation.
- Re-exported full-train model and equations and verified polynomial equation expansion against `model.py` on validation states: per-output equation RMSE ≤ 4.9e-11. Validation score is exactly ~0.131595 (submission reported 0.1316). This is an effective and validated prediction strategy; equations are large due to raw-coordinate expansion, so do not prune small coefficients casually.
- New conditional current→voltage evidence: for Δvoltage, five-fold group-held-out R² was 0.194616 with all seven current-time state variables and 0.028108 omitting current, increment +0.166509. Keep `current_a -> voltage_v` as the only well-supported edge. Hidden battery state / temperature and observational confounding remain possible; this evidence is strong conditional prediction, not intervention proof.
- What did not work: treating high lag correlations (e.g. voltage/SOC and OAT/heater) as causal edges; they are compatible with persistence and shared drive context. Do not assert current→SOC or speed→current without stronger tests. Auxiliary variables have near-zero held-out predictive R², so avoid overfitting them or claiming mechanistic precision.
- Next run: use this model as a benchmark, fit/evaluate by whole recordings, and only try restrained additive/spline alternatives for speed/current/voltage with held-out drive validation. Test any new graph edge with conditional held-out Δtarget prediction and controls. Keep graph sparse and verify `equations.json` numerically agrees with `model.py` before submission.

## Episode 2 follow-up
- Fresh report confirmed data statistics and no missingness; within-drive transitions only.
- New test: adding the immediately previous within-drive Δ of all seven variables to the fixed polynomial predictors yielded a large recording-held-out mean R² gain (+0.04717; speed +0.07252, current +0.13027, etc.). This is genuine predictive history, but do not use it in the required `predict(X)` submission: the inference API provides each current state row without prior states, so lag features are unavailable there. It may inform future episodes if the interface changes.
- Degree-5 speed polynomial with the same alpha=300 was inferior to degree 4 on group-held-out CV (speed R² .52757 vs .55944; difference −.03187). Avoid this unvalidated complexity increase.
- Retained the previous submission model, its sparse current_a→voltage_v graph, and equations. The check reproduced validation mean R² .13159497 and equations-vs-model RMSE ≤4.9e-11. Second episode submission matched .1316.
