# Study: climate · `20261204-150032-study-climate-structured-0.4-87371-c009-gen3-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0566 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.833 | – | 0.054 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.092 | 0.054 | 0.833 | – | The recorded ENSO indices are strongly persistent and cross-correlated (O1). The only individually tested directional claim carried forward is that WWV lags add held-out predictive information for next-month Niño3.4 chan |
| 2 | 2 | 0.092 | 0.054 | 0.833 | – | The evidence supports WWV as a conditional predictive input for next-month Niño3.4 change on the specified temporal confirmation split (H1), but does not identify an intervention effect. The registered >1% incremental pr |

## Discovery trace (lab notebook)

1 observations, 2 hypotheses (1 supported, 1 refuted), 2 tests, 2 decisions; 145 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | The 1980-2009 monthly alignments are complete after native-format parsing and sentinel cleaning; series are persistent and cross-correlated. Report script execution documented in the program field. | supported |
| H1 | 1 | hypothesis | Conditional predictive effect: prior WWV improves prediction of next-month Niño3.4 change beyond the histories of all four indices (linear 3-month history controls), for the 1995-2009 confirmation interval. This is not an identified intervention effect. · predicts: Out-of-sample MSE improvement (bas | supported |
| T1 | 1 | test | pairtest.py output immediately rerun: target=nino34 source=wwv controls=3 monthly lags of other 3 variables; train=1980-1994 confirm=1995-2009; n_train=177 n_test=180 base_mse=0.06687804 augmented_mse=0.05766753 relative_improvement=0.137721 block_bootstrap_95=[0.070418,0.206584]; value=0.070418 | supported |
| D1 | 1 | decision | After the positive temporal holdout result for WWV→Niño3.4 (H1), prioritize individually specified, lagged prediction tests in the wind/SOI coupling branch rather than interpreting the lag-correlation table as causality. Retain the interpretation as conditional prediction only; reserve 1995-2009 fro | supported |
| H2 | 1 | hypothesis | Conditional predictive effect: prior west-Pacific wind850 improves next-month Niño3.4 change predictions beyond the 3-month histories of Niño3.4, WWV and SOI in the reserved 1995-2009 period. · predicts: Relative test MSE improvement has a 12-month block-bootstrap 95% lower bound > 0.01. | supported |
| T2 | 2 | test | H2 test stdout:
target=nino34 source=wind850 controls=3 monthly lags of other 3 variables; train=1980-1994 confirm=1995-2009
n_train=177 n_test=180 base_mse=0.05637647 augmented_mse=0.05766753 relative_improvement=-0.022901 block_bootstrap_95=[-0.112553,0.057422]
value=-0.112553
The registered lower | refuted |
| D2 | 2 | decision | Episode 2 revisited H2 first as required. Its preregistered linear 3-lag predictive usefulness criterion was refuted; do not label wind850→nino34 absent/causally null. Keep WWV→Niño as the only individually supported conditional predictive edge. Existing VAR(1)-style candidate and broad graph are pr | supported |

Sessions: [s01](20261204-150032-study-climate-structured-0.4-87371-c009-gen3-r0/s01.md) · [s02](20261204-150032-study-climate-structured-0.4-87371-c009-gen3-r0/s02.md)

## The agent's notes at the end

```
didate | Evidence / design | Claim type | Status | Remaining rival / next action |
|---|---|---|---|---|
| wwv → nino34 | H1, T1: three monthly lags, model fit 1980–94, confirmation 1995–2009, paired 12-month block bootstrap; conditional relative test MSE reduction 0.1377; 95% interval [0.0704, 0.2066]. | Conditional prediction only | Supported; not an intervention/causal identification | Shared latent ENSO state, nonstationarity, split/model dependence, unmeasured confounding. Replicate on independent recording/split or method. |
| wind850 → nino34 | H2/T2: same three-lag predictor and chronological confirmation. Base MSE 0.05637647; augmented MSE 0.05766753; relative improvement -0.022901; bootstrap interval [-0.112553, 0.057422]. | Prediction usefulness | Refuted only for registered lower-bound > 0.01 claim; no evidence of absence | Could have other lag, nonlinear, contemporaneous or intervention effects. Do not call absent. |
| Other 10 directed pairs | Lagged correlations / VAR coefficients are screens only. | Association / provisional prediction | Untested individually | Test a preregistered class or chosen pair with split held out; control multiplicity and serial dependence. |

## Episode 2 execution
- Revisited unresolved H2 as the first analysis branch. Its exact script `h2_confirmation.py` now runs with no arguments, avoiding recorder reproducibility problems. A failed usefulness threshold does not establish equivalence or no causal effect.
- Episode-1 H1 remains the sole supported individual claim. It is conditional predictive association, not a causal edge.
- No check was run this episode due to the episode step limit; model rollout, pushed stability, term count, and graph coverage remain unverified. Existing `model.py`/equations are fitted VAR-like candidates, not laws.
- Submission #2 cites only H1. Validation one-step R² was 0.0921, unchanged from submission #1 and below the stated VAR(1) reference 0.155. Do not treat validation score as evidence for any edge.
- Graph currently ranks wwv→nino34 highest but the inherited provisional ordering gives wind850→nino34 an overly high second score despite H2; revise the graph ranking next run. Keep all directed pairs ranked, distinguish support from screening, and avoid omission interpreted as tested absence.

## Next actions
1. Run training-only `check` early; inspect rollout and push failures; repair a consequential failure and recheck if possible.
2. Improve prediction over the VAR(1) benchmark with a low-complexity regularized model, but do not overfit validation or infer causal edges from fitted terms.
3. Independently replicate H1 if new recordings/splits are available; otherwise test a preregistered rival or unexamined pair using a reserved confirmation interval.
4. Preserve the complete native data report and never difference across recording boundaries.
5. Audit all graph rankings against the evidence table before submitting. H2 is a failed usefulness claim, not a verified absence.
```
