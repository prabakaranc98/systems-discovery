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
