# Playbook: climate

## Strategy
- Start by inspecting raw file layouts, missing-value codes, units, and section headings; verify train/validation CSV alignment and variable order rather than assuming the native tables are directly usable.
- For monthly forecasting tasks scored on changes, regress ΔX on current X and make predict(X) return X + ΔXhat. Never difference across separate recordings.
- Establish linear VAR(1) as baseline. Standardize predictors/features and targets; sweep ridge penalties on held-out periods. Compare per-target R² because a good average can hide one weak variable.
- Test polynomial features only under regularization and compare against linear validation; here degree 2/3 was worse and unstable. Forward-chaining folds can inform shrinkage but can disagree with later held-out regimes.
- Before submit, inspect all deliverables. Inherited model files may be stale. Recompute/validate predictions from exactly the coefficients embedded in model.py, confirm model predicts states (not changes), and verify JSON equations match model.py. Do not submit old sine / nonlinear models merely because files exist.
- Keep test scripts in workspace and name the exact script when recording. Record at least one valid tested hypothesis before submit.

## Findings
- For the NOAA ENSO series [nino34, wwv, wind850, soi], a linear ridge drift beat persistence and matched/exceeded the stated linear VAR reference. `identify.py`: degree-1 ridge α=100 mean validation change-R²≈0.202; degree 2 best≈0.208, but nonlinear maps were inconsistent and higher degree degraded badly. (H3)
- Shared linear ridge validation best was around α=50–75, mean R²≈0.20; stronger shrinkage eventually declined. Key learned associations included Nino3.4 restoring on itself, positive WWV contribution to Nino3.4 drift, negative Nino3.4 contribution to WWV drift, and strong negative Nino3.4 association with SOI drift. (H4)
- Separate penalties [10,75,300,30] by target gave validation mean R²≈0.227, scores [0.309,0.317,0.083,0.198], compared with shared α=75 mean≈0.203. Forward-chaining training folds favored less shrinkage for the slower indices, and around α=50 for wind. (H5)
- Submission #1 scored -6.7384 due to accidentally submitting stale files with large sine terms from an earlier attempt; therefore this is not evidence against the linear ridge results. Do not reuse those coefficients. The episode ended before replacement/submission of the tested linear model.
