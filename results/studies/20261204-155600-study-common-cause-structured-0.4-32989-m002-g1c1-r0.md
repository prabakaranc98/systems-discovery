# Study: common-cause · `20261204-155600-study-common-cause-structured-0.4-32989-m002-g1c1-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0447 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.200 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.013 | 0.013 | 0.200 | – | The clearest measured conditional dependencies are bidirectional u1↔u2 and u3→u2. Evidence is based on conditional HAC smoothed-derivative tests; u3→u1 and the two arrows into u3 remain inconclusive, not disproven. Retai |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (3 supported, 4 inconclusive), 7 tests, 1 decisions; 146 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train/validation each have contiguous 2500-row recordings (3/2 independent), no missing values; all units dimensionless, dt=0.1. Train ranges u1 [-2.992,2.498], u2 [-2.500,3.625], u3 [-1.061,1.277]. Per-recording means differ substantially; lag-1 autocorrelations very high (train u1/u2 0.990–0.997,  | inconclusive |
| H1 | 1 | hypothesis | u1 directly drives the rate of change of u2 (conditional on u2, u3 and recording-specific offsets). · predicts: Adding u1-containing linear and quadratic terms to a smoothed-derivative model for du2/dt gives a significant joint improvement after HAC autocorrelation correction. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: HAC Wald=25.5514, df=4, p=3.8967e-05; joint u1-term coefficients [0.09003,-0.01888,-0.01654,0.02035], n=7500. | supported |
| H2 | 1 | hypothesis | u2 directly drives the rate of change of u1, conditional on u1, u3 and recording-specific offsets. · predicts: Adding u2-containing linear and quadratic terms to a smoothed-derivative model for du1/dt is jointly significant after HAC autocorrelation correction. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: HAC Wald=33.4980, df=4, p=9.4445e-07; joint u2-term coefficients [-0.09123,0.00624,-0.13342,0.02863], n=7500. | supported |
| H3 | 1 | hypothesis | u3 directly drives the rate of change of u1 conditional on u1, u2, and recording offsets. · predicts: The terms involving u3 in a degree-2 smoothed derivative regression for du1/dt are jointly nonzero after autocorrelation correction. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: HAC Wald=12.0813, df=4, p=0.0167565; tested coefficients [0.00833,0.04017,-0.13342,-0.04679], n=7500. | inconclusive |
| H4 | 2 | hypothesis | u1 directly drives the rate of change of u3, conditional on u2, u3, and recording-specific intercepts. · predicts: The joint contribution of u1, u1*u2, u1*u3, and u1^2 in a degree-2 smoothed-derivative regression for du3/dt has a Newey-West HAC Wald p-value below 0.01. | inconclusive |
| H5 | 2 | hypothesis | u2 directly drives the rate of change of u3, conditional on u1, u3, and recording-specific intercepts. · predicts: The joint contribution of u2, u2*u1, u2*u3, and u2^2 in a degree-2 smoothed-derivative regression for du3/dt has a Newey-West HAC Wald p-value below 0.01. | inconclusive |
| H6 | 2 | hypothesis | u3 directly drives the rate of change of u2, conditional on u1, u2, and recording-specific intercepts. · predicts: The joint contribution of u3, u3*u1, u3*u2, and u3^2 in a degree-2 smoothed-derivative regression for du2/dt has a Newey-West HAC Wald p-value below 0.01. | inconclusive |
| T4 | 2 | test | tests H4 with `test_remaining.py`: u1->u3: HAC Wald=4.06181, df=4, p=0.397704814987; coefficients [-0.01196, 0.03489, 0.02153, -0.00819], n=7500. | inconclusive |
| T5 | 2 | test | tests H5 with `test_remaining.py`: u2->u3: HAC Wald=7.99082, df=4, p=0.0919150627562; coefficients [0.02116, -0.05870, 0.02153, 0.00006], n=7500. | inconclusive |
| T6 | 2 | test | tests H6 with `test_remaining.py`: u3->u2: HAC Wald=19.4436, df=4, p=0.000642899472555; coefficients [-0.11629, -0.09345, -0.01654, 0.04732], n=7500. | supported |
| H7 | 2 | hypothesis | The u3→u2 association is not merely a Savitzky-Golay smoothing artifact: current u3 also contributes to unsmoothed next-step du2/dt conditional on current u1, u2, and recording intercepts. · predicts: In a raw one-step finite-difference regression with degree-2 state terms, the joint HAC Wald p-valu | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: Raw increments HAC Wald=10.956, df=4, p=0.0270628806417; coefficients [-0.027258, -0.090739, -0.060346, 0.140109], n=7497. | inconclusive |
| D1 | 2 | decision | Extend graph evidence to the remaining ordered pairs using preregistered conditional HAC derivative tests. Results support u3→u2, while u1→u3 and u2→u3 remain inconclusive (not absent); a raw-increment follow-up for u3→u2 was directionally suggestive but did not reach the strict 0.01 criterion. Reta | supported |

Sessions: [s01](20261204-155600-study-common-cause-structured-0.4-32989-m002-g1c1-r0/s01.md) · [s02](20261204-155600-study-common-cause-structured-0.4-32989-m002-g1c1-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

## What was learned about the system
- Three train runs and two validation runs have 2500 contiguous samples each at dt=0.1; no missing data, dimensionless values. Strong persistence and marked between-run mean shifts make raw cross-correlations misleading.
- H1: supported evidence for u1 -> u2. A smoothed-derivative regression controlling u2/u3 quadratics and run intercepts gave HAC lag-50 joint Wald p=3.90e-5.
- H2: supported evidence for u2 -> u1. Same framework gave p=9.44e-7.
- H3: u3 -> u1 was inconclusive (p=0.0168 at preregistered 0.01); do not infer absence.
- No evidence established for other directions. All six pairs were retained in graph.json because absence was not tested.
- Linear VAR fitted to increments only slightly improves validation score (about 0.0125), similar to the provided reference; polynomial fits generalized worse. Simple linear model was submitted. Training check: one-step change R² 0.009, 10-step 0.118, perturbations remained bounded (largest move 0.31 data range for 3-SD pushes).

## Next episode agenda
1. Start from this notebook and explicitly test remaining directions, especially u3 -> u2 and the effects of u1/u2 on u3; use a prespecified error-controlled conditional test and interpret nonsignificance as inconclusive, not absence.
2. Check whether hidden common causes/run-dependent offsets or measurement noise explain the low derivative fit. Consider alternate smoothing windows and held-out-recording tests, but avoid validation-based repeated tuning.
3. Improve equations using sparse/regularized derivative models and compare one-step validation change prediction, while prioritizing stability and the training rollout check.
4. Existing graph lists all ordered pairs; revise confidence only with evidence. Existing simple linear equations and model are in workspace.

## Episode 2 update
- Continued from O1 and H1-H3; did not repeat the data report.
- Conditional smoothed-derivative/HAC tests of the three unexamined arrows: u3→u2 supported (H6, p=0.0006429); u2→u3 inconclusive (H5, p=0.09192); u1→u3 inconclusive (H4, p=0.3977). No nonsignificant result is treated as evidence of absence.
- Independent specification follow-up for u3→u2 using raw one-step increments was suggestive but failed the preregistered 0.01 cutoff (H7, p=0.0271); smoothing sensitivity remains a caveat.
- H1 and H2 remain supported from episode 1; H3 (u3→u1) remains inconclusive. Thus graph preserves all six directed pairs, ranking evidence-based supported edges highest.
- Fitcheck comparison (linear / degree 2 / degree 3 train OLS) gave validation mean change R² 0.01248 / 0.00964 / 0.00467, so retain the sparse linear VAR and matching derivative equations. This modest score underscores that most one-step change is noisy/unexplained.
```
