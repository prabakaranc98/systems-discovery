# Study: climate · `20261204-133609-study-climate-structured-0.2-5857-c003-five-systems-fresh-r1`

Experiment E007 · harness agent-study 0.2.2 · model `gpt-6-luna` · 2 episodes · $0.0622 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.944 | – | -5.579 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | -6.738 | -5.579 | 0.944 | – | Monthly changes are largely a regularized linear drift in the current ENSO state. The tested ridge baseline supports direct cross-couplings; polynomial additions did not improve validation performance. Causal graph edges |

## Discovery trace (lab notebook)

2 observations, 5 hypotheses (1 open, 4 supported), 4 tests, 1 decisions; 155 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Raw monthly NOAA files are present. Niño3.4 and SOI use year rows with 12 monthly entries; WWV is dated YYYYMM with anomaly in column 3 (divide by 1e14); west-Pacific wind has separate ORIGINAL and ANOMALY tables, so the latter must be parsed. The common usable period begins 1980 and ends 2015 in WW | inconclusive |
| H1 | 1 | hypothesis | Monthly changes are mostly a smooth function of the current four-index state (a first-order Markov approximation); a linear or mildly nonlinear state-to-increment model will beat persistence on 2010–2015. · predicts: On temporally adjacent 1980–2009 transitions fitted on state levels, the correspond | inconclusive |
| T1 | 1 | test | tests H1 with `analyze.py`: 432 aligned monthly observations (1980-01 to 2015-12), 360 train transitions and 71 validation transitions. Linear ridge with λ=10 standardized features achieves mean change-R² 0.172 (per variable [0.308, 0.269, -0.080, 0.190]); quadratic λ=10 yields 0.181 ([0.342, 0.272, | supported |
| H2 | 1 | hypothesis | The coupled ocean-atmosphere indices contain distinct one-step predictive information, but conditional observational effects are proxies rather than definitive causal interventions. Niño3.4 and SOI should have broad predictive effects; WWV should contribute to ocean-state tendency, and wind850 shoul | inconclusive |
| T2 | 1 | test | tests H2 with `ablate.py`: At sine basis λ=30, full model mean validation change-R²=0.232 ([0.417, 0.329, -0.052, 0.235]). Omitting Niño3.4 lowered mean to 0.158; omitting SOI to 0.147; omitting wind850 to 0.200. Omitting WWV gave 0.214 (but improved its own target R² slightly), so the weakest separ | supported |
| D1 | 1 | decision | Use the parsed 1980–2009 transitions to fit a moderately regularized, all-state model for monthly changes, retaining linear and sin(state) terms. The sine basis generalized better than linear/quadratic models on the later holdout; λ=30 is a conservative compromise because it is near the best range a | inconclusive |
| O2 | 2 | observation | The supplied training CSV has 360 contiguous monthly rows (1980–2009) with columns [nino34, wwv, wind850, soi]; validation has 72 monthly rows (2010–2015). Raw files confirm Niño 3.4 and SOI are year-by-month tables, WWV is date/volume/anomaly with anomaly conversion to 1e14, and wpac850 has separat | inconclusive |
| H3 | 2 | hypothesis | One-step monthly changes are substantially predictable from the current four-index state, with a compact regularized linear VAR-like drift providing the most robust baseline; modest nonlinear terms may improve out-of-period forecast. · predicts: A train-fitted ridge regression of Δstate on current s | inconclusive |
| T3 | 2 | test | tests H3 with `identify.py`: Validation average Δ-state R²: linear ridge alpha 1 = 0.155; alpha 10 = 0.171; alpha 100 = 0.202. At alpha 100 per-variable [nino34,wwv,wind850,soi] scores [0.260,0.316,0.047,0.183]. Polynomial degree 2/3 did not improve (best 0.208 only degree-2 alpha 100, but degree-2  | supported |
| H4 | 2 | hypothesis | The optimum predictive drift is heavily shrunk toward persistence, likely because observations are noisy and wind changes are weakly predictable; a ridge coefficient penalty substantially stronger than ordinary least squares is appropriate. · predicts: Linear ridge with penalties above 100 will have | inconclusive |
| T4 | 2 | test | tests H4 with `sweep.py`: Linear ridge validation scores peak around alpha 50–75 (mean R² 0.200–0.203); at alpha 75 variable scores [0.274, 0.317, 0.029, 0.191]. Penalties 10 and 100 have means 0.171 and 0.202; stronger penalties ≥300 decline. Leading standardized-to-physical coefficients include ni | supported |
| H5 | 2 | hypothesis | Predictability differs by target: fast wind fluctuations likely require much stronger shrinkage than slower ocean/pressure indices, so target-specific ridge penalties can improve forecast skill without adding fragile nonlinear terms. · predicts: Blocked within-training validation will favor a larger | inconclusive |

Sessions: [s01](20261204-133609-study-climate-structured-0.2-5857-c003-five-systems-fresh-r1/s01.md) · [s02](20261204-133609-study-climate-structured-0.2-5857-c003-five-systems-fresh-r1/s02.md)

## The agent's notes at the end

```
Episode 2 notes (ENSO four-index data): supplied train/validation CSV are already aligned monthly 1980–2009 / 2010–2015. One-step score is on changes, so fit ΔX = X[t+1]-X[t], and model.py should return X+predicted_delta. `identify.py` found polynomial maps harmful/unstable. Standardized-feature linear ridge reached validation mean R²≈0.203 at α≈75; `sweep.py` showed α=50–75 best shared penalty. `cv.py` forward-chaining splits selected weaker penalties for nino34/wwv/soi and ~50 for wind. `target_eval.py` target-specific α=[10,75,300,30] scored ≈0.227 on validation. Validation performance result from the only submission was -6.7384, because stale episode-1 model.py/equations.json were not overwritten before submit; it used large sine terms and is catastrophically poor. Critical procedural check: inspect/replace inherited graph.json, equations.json, model.py immediately before submitting and run model evaluation on validation using precisely model.py's embedded coefficients.
```
