# Playbook: climate / ENSO indices

## Data parsing
- `nina34.anom.data`, `soi.data`: year + 12 monthly values. Filter missing codes (-99.99/-999.9).
- `wwv.dat`: use third column (anomaly), scale by `1e14`.
- `wpac850.txt`: explicitly switch to its `ANOMALY` section; do not use `ORIGINAL DATA`.
- Align by calendar month; do not take transitions between recordings or across gaps. 1980–2015 had 432 complete contiguous months in the last run.

## What worked
- Fit changes ΔX from current X rather than next state directly; implement prediction as X+ΔX. A linear VAR(1) gives ~0.16 heldout mean change-R².
- Standardized polynomial features and ridge. Quadratic current-state features, alpha about 100, gave ~0.21 validation R² and submitted model obtained 0.2073. Cubic expansion hurt due small sample/overfit.
- Compare blocked time folds within train (e.g. train through 1999→2000–04 and train through 2004→2005–09), but account for later regime changes.
- Lagged increments were materially predictive in offline blocked evaluation, but only use them if prediction API explicitly gives context; a row-wise state-only model should remain stateless.

## What did not / caution
- Plain OLS is less regularized; nonlinear models need shrinkage. Validation is a separate ENSO climate regime, so fit choices that look best in early folds (including output-specific low alpha) can fail late.
- Treat same-month SOI, Niño, and wind links cautiously: correlated indices/proxies and conditional slopes do not uniquely identify causal direction. Favor stable physical links and avoid overconfident dense graphs.
- A causal graph should be distinguished from fitted predictive terms. Niño/WWV feedback and atmospheric coupling are supported; weak SOI↔wind directions can flip.

## Next ideas
- Evaluate per-output ridge penalties chosen strictly on past blocked folds, but retain strong regularization for variables whose late-regime coefficients are unstable.
- Investigate a physically informed delayed/recharge oscillator model if history is available (WWV leads Niño; atmosphere-ocean feedback), while preventing leakage across recordings.
- Keep changes-based R² and per-variable scores; wind index was the poorest prediction target in the submitted quadratic model.

## Episode 2 follow-up result
- Tested output-wise quadratic penalties chosen from the two pre-2010 blocked folds (approx. α=[10,10,30,1] for [Niño, WWV, wind, SOI]). They scored only 0.182 mean change-R² in 2010–15, below common α=100 at 0.211; regime shifts outweigh these cross-val gains. Do not tune separate output penalties by these older folds.
- The existing `model.py` matches local reproduction (mean 2010–15 change-R² 0.2112, evaluator submission #1 0.2073); retain the stateless quadratic state-only model absent context guaranteed by API.
- If running another episode of this system, focus on physically motivated low-parameter memory only if interface explicitly accepts lagged context. Keep per-output penalty as an overfit caution, not a recommendation.

## Current raw-file episode results / next-run guidance
- Reparsed the supplied original NOAA-format files and obtained exactly 432 complete rows for Jan 1980–Dec 2015. Correct wpac850 parsing is crucial: switch at the `ANOMALY` section; WWV predictor is column 3 / 1e14.
- Fit ΔX over 1980–2009 with standardized polynomial ridge. On the local 2010–15 transitions, linear α=100 gave mean R² 0.2017, quadratic α=100 0.2045, and cubic best only 0.1494. The quadratic's individual scores were [.265, .325, .050, .178] for [Niño, WWV, wind, SOI]. Packaged evaluator gave 0.2056. Improvement over linear is modest; the small benefit and previous runs support common α=100 and degree 2.
- Final model uses all 15 monomials through degree two, trained only on 1980–2009 one-month transitions. `predict` is stateless, returns X+ΔX, and is usable from a single current-state row.
- Conditional ridge direction checks across 1980–94 vs 1995–2009: Niño→WWV and WWV→Niño coefficients keep their signs; Niño→wind is negative both periods. SOI↔wind and Niño→SOI are not stable. Do not read these associations as causal identification: SOI and wind are coupled proxies and same-state observational regressions are strongly confounded.
- A restrained causal story: coupled ocean-atmosphere ENSO feedback, with WWV/wind and Niño linked and Niño associated with atmospheric SOI/wind response. Sparse physical graph is preferable to dense graph derived mechanically from polynomial terms. Don't infer a definitive direction between the atmospheric proxies.
- Next: retain quadratic ridge α=100 baseline; avoid cubic and per-output penalty tuning based on older folds. If adding memory, first confirm interface supports lagged states, otherwise remain state-only. Potentially report wind's poor one-step R² as a limit rather than overfit it.

## Episode 2 follow-up
- Added two chronological training folds to tuning: fit through 1999 / test 2000–04, then fit through 2004 / test 2005–09. They support lower regularization than the old α=100 polynomial model. Diagonal quadratic (linear terms + each variable squared, no cross-products) at α=10 averaged 0.2703 fold ΔR², versus 0.2665 for full quadratic α=10 and 0.2663 for linear α=10. Full cubic was less stable.
- The submitted diagonal-quadratic α=10 state-only model returned **0.2130** evaluator validation R², versus **0.2056** for prior full quadratic α=100. Current model/equations artifacts are generated by `make_candidate.py`.
- Caveat: local `verify_submission.py` reports 0.1812 for the α=10 diagonal model, while the submit tool reported 0.2130; the prior α=100 full quadratic gave local 0.2045 and evaluator 0.2056. Investigate evaluator split/scoring/artifact mismatch early in next run. Prefer returned evaluator scores for submitted candidates, and avoid selecting a model only because local validation says so until this is understood.
- Output-specific shrinkage vector [10,10,30,0.1] improved two-fold CV (0.2813 vs 0.2703) but locally scored only 0.1873 on 2010–15. This is an overfit warning; do not use it absent new evidence. Avoid tuning many output penalties against only two folds.
- Retain no-lag/stateless model due API. In graph, favor modest physical links, not every fitted conditional coefficient; Niño/WWV/wind/SOI are strongly correlated proxies and contemporaneous data do not identify direction.
