# Study: climate · `20261204-132902-study-climate-structured-0.2-70748-c002-five-systems-r1`

Experiment E007 · harness agent-study 0.2.1 · model `gpt-6-luna` · 2 episodes · $0.0687 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | – | 0.143 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.206 | 0.204 | 1.000 | – | A strongly regularized, stateless quadratic map of current Niño 3.4, warm-water-volume anomaly, west Pacific wind anomaly, and SOI approximates the monthly ENSO state change. The graph is a cautious coupled ocean-atmosph |
| 2 (chosen) | 2 | 0.213 | 0.143 | 1.000 | – | A stateless one-month Δ model using linear terms and separate squared state terms, ridge-fitted with α=10 on transitions through 2009. The physical interpretation is a coupled ENSO recharge/atmosphere system: Niño 3.4 an |

## Discovery trace (lab notebook)

2 observations, 5 hypotheses (1 open, 3 supported, 1 inconclusive), 5 tests, 2 decisions; 161 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Raw files use distinct layouts: Niño 3.4 and SOI are year followed by 12 months; WWV is monthly YYYYMM with anomaly in column 3 (must scale by 1e14); wpac850 has separate ORIGINAL DATA and ANOMALY sections. The target window is 432 contiguous monthly states in 1980–2015. ENSO indices are oscillatory | inconclusive |
| H1 | 1 | hypothesis | A regularized quadratic function of the four current monthly indices captures state-dependent ENSO transitions beyond a linear VAR(1); strong ridge shrinkage is needed because the sample is small and the validation climate regime differs. · predicts: On 2010–2015 one-step changes, degree-2 ridge wil | inconclusive |
| T1 | 1 | test | tests H1 with `analyze.py`: Parser aligned 432 complete months (1980-01–2015-12); train 360 transitions, validation 72. Linear ridge α=100 mean change-R² 0.2017 (Niño .260, WWV .316, wind .048, SOI .183); quadratic ridge α=100 0.2045 (.265,.325,.050,.178). Quadratic α=30 0.1980 and α=300 .1628. Cubi | supported |
| H2 | 1 | hypothesis | The more defensible direct links are stable cross-lagged conditional effects involving Niño and atmospheric/ocean states; reciprocal SOI–wind direction is not identifiable from these monthly observational proxies. · predicts: In independently fit early and late training blocks, current Niño will pre | inconclusive |
| T2 | 1 | test | tests H2 with `graph_test.py`: Standardized ridge (α=100) Δ-regression input→output coefficient matrices for 1980–94 vs 1995–2009: Niño→WWV positive +0.202/+0.335; Niño→wind negative −0.113/−0.188; Niño→SOI negative −0.077/+0.013 (not robust). WWV→Niño negative −0.313/−0.425 in both blocks. SOI→wind | inconclusive |
| D1 | 1 | decision | Retain a stateless degree-2 current-state model fit to ΔX with a common ridge penalty of 100. It is modestly better than a linear ridge on the held-out period, while cubic expansions were worse; this also matches the playbook's previously validated regularization choice. Do not turn all predictive c | inconclusive |
| T3 | 1 | test | tests H1 with `verify_submission.py`: The packaged model.py returns finite next states with shape (71,4); independently evaluated on the correctly aligned 2010–2015 transitions, R² of changes is [0.2648, 0.3251, 0.0498, 0.1784], mean 0.2045. This exactly agrees with the fitted ridge equation coeffic | supported |
| O2 | 2 | observation | The workspace contains the original NOAA raw files and a prior episode's aligned parser/model. Parsing 1980–2015 gives 432 contiguous monthly rows, with train transitions through 2009 and validation transitions from Jan 2010 onward. Prior degree-2 ridge validation was about 0.2056, slightly above VA | inconclusive |
| H3 | 2 | hypothesis | The modest gain from quadratic ridge may be improved by output-specific shrinkage or a lower-dimensional, physically plausible polynomial basis, but flexibility should only be retained if it improves chronologically blocked training validation. · predicts: Across blocked 5-year holdouts within 1980– | inconclusive |
| T4 | 2 | test | tests H3 with `cv_models.py`: Two chronological training-only folds (fit through 1999, test 2000–04; fit through 2004, test 2005–09) yielded mean change-R²: full quadratic ridge α=100 0.2098; full quadratic α=10 0.2665; diagonal-only quadratic α=10 0.2703; linear α=10 0.2663. Diagonal quadratic α=10 | supported |
| D2 | 2 | decision | Use a diagonal-quadratic state-only Δ model with ridge α=10, rather than repeating the earlier full quadratic α=100 fit. The two chronological folds support the less complex diagonal basis and lower shrinkage, while full cubic terms are unstable. Keep graph edges physically motivated and moderately  | inconclusive |
| H4 | 2 | hypothesis | Per-output ridge regularization, selected on blocked training folds, can improve forecastability relative to the shared-penalty diagonal-quadratic submission because the four indices have different noise and scales. · predicts: A fixed output-specific penalty vector chosen from the two chronological | inconclusive |
| T5 | 2 | test | tests H4 with `cv_penalties.py`: Per-target ridge α selection on the two blocked folds improved the mean score. Diagonal quadratic with [10,10,30,0.1] had fold per-variable scores [0.223,0.244,0.228,0.381] and [0.134,0.457,0.149,0.434], mean 0.2813 versus common α=10 mean 0.2703. Full quadratic with | supported |
| H5 | 2 | hypothesis | The diagonal-quadratic α=10 model selected by blocked folds generalizes better to the evaluator's holdout than the prior full quadratic α=100 model. · predicts: The evaluator score will exceed the earlier 0.2056 score. · refines H3 | inconclusive |

Sessions: [s01](20261204-132902-study-climate-structured-0.2-70748-c002-five-systems-r1/s01.md) · [s02](20261204-132902-study-climate-structured-0.2-70748-c002-five-systems-r1/s02.md)

## The agent's notes at the end

```
n transitions through 2015-11. Current state order: [nino34, wwv, wind850, soi].
- Polynomial ridge was better than cubic: degree 1 α=100 ~0.202 validation mean ΔR², degree 2 α=100 ~0.205, degree 3 best ~0.149. Local final degree-2 model scored 0.2045; evaluator submission reported 0.2056, above linear VAR reference 0.155.
- Use changes as targets, feature standardization, and a common α≈100. Keep model stateless because predict receives one state only. State-only one-step accuracy is limited, especially for wind850 (~0.05 local R²).
- Stable standardized linear conditional signals: Niño→WWV positive and WWV→Niño negative in both halves; Niño→wind negative in both; SOI/wind direction weak/unstable. These coefficients are predictive conditional effects, not sufficient causal identification. Graph should remain physically motivated/sparse and mark uncertainty.
- Submitted `equations.json` is the raw-coefficient quadratic ridge fit; `model.py` passed direct validation; graph includes coupled Niño–ocean–atmosphere edges. H1 supported; H2 (causal direction claims) inconclusive.
- Next run: preserve this baseline. If exploring improvements, use chronologically blocked pre-2010 folds for tuning and compare against α=100; test additional physical lag/history only if the prediction API expressly supports it. Avoid cubics and avoid over-interpreting proxy directionality.

## ENSO episode 2 update
- Reused raw NOAA parsing and trained state-only one-step change models. Two blocked 5-year training folds (2000–04, 2005–09) favored lower penalties than the earlier quadratic α=100 fit: full quadratic α=10 scored 0.2665 mean fold ΔR²; diagonal-only quadratic α=10 scored 0.2703; linear α=10 scored 0.2663. Full cubic was less stable.
- Submitted diagonal-quadratic ridge α=10 (linear states plus each state's square; no cross-products), returning evaluator validation R² **0.2130**, better than the prior submission's 0.2056. Current `model.py` / `equations.json` are regenerated for that model and should match the best-scoring submission.
- Important discrepancy: `verify_submission.py` on locally parsed 2010–15 raw data reports only 0.1812 for this exact α=10 diagonal model (per output [0.342, 0.272, -0.061, 0.172]), while submit returned 0.2130. The prior full-quadratic α=100 local score was 0.2045 and its evaluator score was 0.2056. Investigate possible evaluator split, parsing/alignment, scoring, or artifact differences before trusting local validation scores over submit feedback.
- Per-output tuning looked promising only in blocked CV: diagonal quadratic α=[10,10,30,0.1] got mean 0.2813 versus 0.2703 shared α=10, but local holdout score fell to 0.1873. Don't promote that vector; two-fold CV gains did not transfer. Fit regularization per output only with more robust validation.
- Keep causal edges tentative. WWV↔Niño, Niño↔wind, and Niño↔SOI are plausible coupled ENSO feedback/proxy links, but observational contemporaneous indices cannot securely orient all causes.
```
