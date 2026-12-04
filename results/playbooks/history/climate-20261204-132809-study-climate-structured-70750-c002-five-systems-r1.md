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

## Episode 1 follow-up (2026 run)
- Re-parsed all source formats as prescribed: NOAA year/month files, WWV anomaly column divided by 1e14, and WPAC850 ANOMALY section. Alignment produced 432 complete contiguous months for 1980–2015.
- The submitted standardized quadratic ridge model (α=100, predicting changes) received validation one-step R² 0.2073, consistent with earlier quadratic submissions and above the given VAR benchmark. However, a matched held-out comparison found only +0.0027 average change-R² over linear ridge, below a preregistered +0.02 meaningful-gain criterion. Quadratic is a safe known baseline, but do not claim its advantage is decisive; consider linear if simplicity is paramount.
- Heldout conditional ablations (train through 2009, validate 2010–15) found WWV valuable for Niño3.4 changes (full minus no-WWV target R² +0.151) and Niño3.4 valuable for SOI changes (+0.0465). Removing Niño3.4 slightly improved wind850 prediction (−0.0078 relative gain). Treat the first two as candidate predictive edges; these ablations cannot rule out shared latent ENSO state, correlated index construction, or proxy confounding, and establish neither intervention causation nor universal stability.
- The graph submitted was sparse: WWV→Niño3.4 and Niño3.4→SOI. This was deliberately more cautious than the plausible full physical ENSO teleconnection network. Do not treat a failed conditional ablation for a linear one-step model as proof that a physical delayed/nonlinear relationship is absent.
- Next strategy: retain source parsing/report step; test edge stability with blocked folds and a second predictor specification, pre-registering the edge criterion before each run. Use the fixed validation period for final evaluation, not tuning. Preserve state-only models because `predict(X)` gives no historical context; only try lag/context models if the interface changes. Keep α=100 quadratic as strong benchmark, but evaluate a small set of penalties only through past blocked folds and report both average/per-variable change-R².

## Episode 2 caution/update
- A fresh report again confirmed 432 complete aligned 1980–2015 rows, prescribed units and no missing cells.
- Two forward historical folds strongly preferred weaker ridge shrinkage in the quadratic state model (α=10 mean change-R² 0.2649 vs α=100 0.2068; preregistered improvement threshold passed). However, the α=10 submission yielded only 0.0619 validation one-step R² in 2010–2015, versus the prior α=100 submission's 0.2073. This is concrete evidence of ENSO regime sensitivity and warns that tuning on 2000–2009 folds can reverse on the held-out era. Preserve the α=100 model as the safer validated fallback unless there is a reason to spend another submission on a pre-specified alternative; do not trust historical CV ranking.
- Blocked ablations at α=10 again found conditional predictive contribution from WWV for Niño3.4 change (R² loss 0.0278) and Niño3.4 for SOI change (loss 0.0181), complementing the earlier validation losses (0.1514 and 0.0465 at α=100). These support cautious sparse predictive edges WWV→Niño3.4 and Niño3.4→SOI. They do not prove intervention causality: proxies, common ENSO state, autocorrelation, and changes in nonlinear feature sets can explain ablation results. Do not add edges solely because a full polynomial equation contains a term.
- Next run: use the previous α=100 quadratic model as default; if a second submission is available, compare only a conservative nearby penalty (perhaps α=30 or output-wise shrinkage) selected without access to final validation. Use blocked folds to screen, but assume era shift may dominate. Keep the sparse edge story and clearly distinguish predictive dependence from causal mechanism.
