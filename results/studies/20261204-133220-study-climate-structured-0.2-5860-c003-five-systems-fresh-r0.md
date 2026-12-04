# Study: climate · `20261204-133220-study-climate-structured-0.2-5860-c003-five-systems-fresh-r0`

Experiment E007 · harness agent-study 0.2.2 · model `gpt-6-luna` · 2 episodes · $0.0599 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | – | 0.214 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.278 | 0.214 | 1.000 | – | For monthly state rows [nino34, wwv, wind850, soi], the selected one-step predictor estimates Δstate from current state with target-specific polynomial complexity: quadratic terms for nino34 and wwv, linear terms for win |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (3 supported, 1 inconclusive), 5 tests, 2 decisions; 166 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | The raw sources have different formats: Niño3.4 and SOI are year rows with 12 monthly values; wwv.dat is YYYYMM with volume and anomaly (divide anomaly by 1e14); wpac850 has ORIGINAL and ANOMALY sections, so use its ANOMALY block rather than ORIGINAL. Each spans the requested interval with monthly d | inconclusive |
| H1 | 1 | hypothesis | Monthly changes are approximately an autonomous first-order coupled system: current four-index state contains most predictive information, and smooth linear/nonlinear state terms improve on persistence. Niño3.4 and SOI should be tightly coupled, with warm-water volume and west-Pacific wind also info | inconclusive |
| T1 | 1 | test | tests H1 with `test_models.py`: Parsing matched all 432 monthly samples, 360 training transitions and 71 validation transitions. Linear VAR change R² by [nino34,wwv,wind850,soi] = [0.311,0.245,-0.115,0.178], mean 0.155 (matches stated reference). Polynomial degree 2 ridge: best tested α=100, scores  | supported |
| H2 | 1 | hypothesis | A small set of nonlinear state interactions is predictive, but high-order polynomial fits are poorly identified; ridge-shrunk quadratic terms give a better bias–variance tradeoff. Cross-variable edges can be inferred from repeatable standardized linear sensitivities in the four change equations. · p | inconclusive |
| T2 | 1 | test | tests H2 with `target_tune.py`: Quadratic ridge's validation optimum is highly target-specific. Validation R² with degree2 α=[0,100,300,30] for [nino,wwv,wind,SOI] is [0.374,0.329,0.082,0.190], mean 0.244. Degree1 performs better for wind (α=300: 0.082) and SOI (α=30: 0.199) than their best degree2  | supported |
| T3 | 1 | test | tests H2 with `cv_selected.py`: Forward 5-year train-only CV with the target-specific mixed-complexity configuration scored [−0.021,0.147,0.092,0.207], [0.310,0.386,0.114,0.232], [0.203,0.199,0.138,0.305], [0.133,0.361,0.146,0.371] over four successive blocks. Its mean 0.214 was below uniform linear | inconclusive |
| O2 | 2 | observation | Existing build artifacts report a better held-out change prediction than the reference linear VAR, while the observational time series are monthly and continuous. | inconclusive |
| H3 | 2 | hypothesis | A parsimonious state-only model with target-specific regularization is a useful description of one-month changes: quadratic dependence may help Niño 3.4 and WWV, while linear shrinkage is safer for wind850 and SOI; learned predictive links should be interpreted cautiously as coupled-system associati | inconclusive |
| T4 | 2 | test | tests H3 with `episode2_test.py`: Calendar-safe split: 360 train, 71 validation transitions. Saved model change R² = [0.37413, 0.32871, 0.08230, 0.19893], mean 0.24602. Uniform linear ridge alpha=30 gives [0.29826, 0.29830, -0.02985, 0.19893], mean 0.19141. Four forward blocks (fit through prior yea | supported |
| H4 | 2 | hypothesis | The most defensible directed predictive links are a coupled ocean-atmosphere feedback: WWV increases Niño 3.4 tendency, Niño 3.4 decreases WWV and SOI tendencies, and wind850 contributes to Niño 3.4 and WWV tendencies. Self-restoring tendencies are also present. A direct SOI-to-Niño effect and sever | inconclusive |
| T5 | 2 | test | tests H4 with `verify_eq.py`: Standardized linear Δstate slopes (targets by sources [nino34,wwv,wind850,soi]) had signs stable across 1980s/1990s/2000s for WWV→Niño (+0.108,+0.128,+0.118), Niño→WWV (-0.388,-0.427,-0.307), wind850→WWV (-0.196,-0.179,-0.184), Niño→SOI (-0.686,-0.643,-0.913), and self- | supported |
| D1 | 2 | decision | Keep the validated target-specific model because it improves held-out change R² substantially, but document that blocked forward tests do not establish that its nonlinear gains are robust. Use equations.json as an exact raw-variable expansion of model.py. Make the graph deliberately conservative: re | inconclusive |
| D2 | 2 | decision | Accepted first submission at validation one-step R² 0.2782, substantially above the supplied VAR(1) reference 0.155. Do not spend the second submission on a speculative alternative: internal checks already show target-specific quadratic fits are validation-sensitive and weaker than uniform ridge in  | inconclusive |

Sessions: [s01](20261204-133220-study-climate-structured-0.2-5860-c003-five-systems-fresh-r0/s01.md) · [s02](20261204-133220-study-climate-structured-0.2-5860-c003-five-systems-fresh-r0/s02.md)

## The agent's notes at the end

```
Episode 1 (ENSO): carefully parse NOAA native formats; `wpac850.txt` has ORIGINAL followed by ANOMALY (use latter), `wwv.dat` anomaly column is divided by 1e14, and the year-row tables for Niño3.4/SOI need missing-code filtering. Build matched monthly dates first; 432 records 1980-01 through 2015-12, with 360 train transitions and 71 validation transitions. Avoid crossing recording/date gaps.

One-step changes: linear VAR(1) reproduces reference validation mean R² ~0.155. Ridge polynomial models vary strongly by response. A target-specific degree2/degree1 model scored ~0.246 on validation (nino34 quadratic α=0, wwv quadratic α=100, wind850 linear α=300, SOI linear α=30), but temporal forward 5-year CV showed that mixed model weaker than linear α=30 (means ~0.214 vs ~0.244), so validation gain may be fragile. Quadratic predictions may help Nino and WWV; cubic is unstable. Cross-variable standardized linear effects repeated across decades include wwv→nino positive, wind850→nino negative, wwv→wind850 negative, and nino→soi negative; do not equate regression sensitivities with definitive causal edges.

Next: inspect final submitted equations (raw polynomial conversion), graph cautiously, and compare one-step feedback. For future identification, check that equation terms reconstruct model.py and evaluate blocked temporal CV alongside held-out validation.

Episode 2 final: Repeated ENSO exploration. Official first submission achieved validation R² 0.2782 vs 0.155 VAR(1); local saved-model calculation gave mean 0.246, so scorer/data transition conventions may differ slightly. Raw-term equations were validated against model.py numerically (<7e-16 discrepancy). Use target-specific degree-2 fits for nino34/wwv and degree-1 shrinkage for wind850/SOI. However forward-block means favored uniform ridge α=30 in 3/4 blocks, so don't overclaim robust nonlinear structure. Robust training-decade slopes: WWV→nino (+), nino→WWV (-), wind→WWV (-), wind→nino (-), nino→SOI (-), plus self dependence; avoid SOI→nino (sign not stable). Graph is predictive feedback, not causal intervention proof. Second submission not used.
```
