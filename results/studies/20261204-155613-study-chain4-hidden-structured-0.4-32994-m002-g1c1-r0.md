# Study: chain4-hidden · `20261204-155613-study-chain4-hidden-structured-0.4-32994-m002-g1c1-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0482 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.500 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.020 | 0.011 | 0.500 | – | The measured system is adequately predicted, at one step, by a parsimonious linear vector field; conditional linear effects support u2→u1, u3→u2, u2→u3 and u1→u2. Tests on the remaining directions did not establish the p |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (4 supported, 2 refuted), 6 tests, 4 decisions; 188 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 3 independent recordings of 2500 samples each (dt=0.1), validation 2×2500; no missing values. Positive variables ranges train u1 0.756–2.864, u2 0.001–2.118, u3 0.001–1.027. Strong lag-1 autocorrelation (~.983–.993); cross-level lag correlations substantial, while pooled contemporaneous | inconclusive |
| H1 | 1 | hypothesis | u2 directly drives u1 positively in the observed dynamics, conditional on contemporaneous u1 and u3. · predicts: In a centered finite-difference model of du1/dt on the three current state variables, the coefficient of standardized u2 is positive; its 95% block-bootstrap lower confidence bound exceed | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Standardized u2 coefficient 0.04255; per-recording coefficients 0.03094, 0.04190, 0.05943; 95% block-bootstrap CI [0.02715, 0.05647]. | supported |
| H2 | 1 | hypothesis | u3 directly drives u2 negatively, conditional on u1 and u2. · predicts: The coefficient of standardized u3 in linear du2/dt regression has a 95% block-bootstrap upper confidence bound below zero. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Standardized u3 coefficient -0.04377; per-recording coefficients -0.03456, -0.04756, -0.05154; 95% block-bootstrap CI [-0.05126, -0.03468]. Criterion statistic = 0.03468. | supported |
| H3 | 1 | hypothesis | u2 directly drives u3 positively, conditional on u1 and u3. · predicts: The coefficient of standardized u2 in linear du3/dt regression has a positive 95% block-bootstrap lower confidence bound. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Standardized u2 coefficient 0.02595; per-recording coefficients 0.01522, 0.03050, 0.03590; 95% block-bootstrap CI [0.01784, 0.03450]. | supported |
| H4 | 1 | hypothesis | u1 directly drives u2 negatively, conditional on u2 and u3. · predicts: The coefficient of standardized u1 in linear du2/dt regression has a negative 95% block-bootstrap upper confidence bound. | inconclusive |
| T4 | 1 | test | tests H4 with `test_h4.py`: Standardized u1 coefficient -0.04184; per-recording -0.03420, -0.03197, -0.05791; block-bootstrap 95% CI [-0.05273, -0.03238]; criterion statistic 0.03238. | supported |
| D1 | 1 | decision | Adopt the lowest-complexity linear vector field: degree-1 models generalized better across held-out training recordings than degree 2–4 polynomial expansions. Build a one-step model as x + 0.1 f(x), retaining weak untested terms because absence was not established and because they can aid prediction | inconclusive |
| D2 | 2 | decision | Continue with the two unexamined ordered pairs, u1→u3 and u3→u1, rather than replicating already-supported edges. Use the same conditional centered-derivative setup and recording-stratified block bootstrap so the tests address the remaining direct-edge claims; then fit/validate a compact dynamical m | inconclusive |
| H5 | 2 | hypothesis | u1 directly drives u3 positively, conditional on contemporaneous u2 and u3. · predicts: The standardized u1 coefficient in a centered finite-difference model of du3/dt has a positive recording-stratified block-bootstrap lower bound. | inconclusive |
| H6 | 2 | hypothesis | u3 directly drives u1 negatively, conditional on contemporaneous u1 and u2. · predicts: The standardized u3 coefficient in a centered finite-difference model of du1/dt has a negative recording-stratified block-bootstrap upper bound. | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: Pooled standardized coefficient 0.0017417115; per-recording 0.0089085062, -0.0012159594, -0.0006246417; block-bootstrap 98.75% one-sided lower bound -0.0099759555 (quantiles [-0.0099759555, 0.0013132050, 0.0124545191]); criterion statistic -0.0099759555. | refuted |
| T6 | 2 | test | tests H6 with `test_h6.py`: Pooled standardized coefficient -0.0155699832; per-recording -0.0253308248, -0.0170602020, -0.0044172875; block-bootstrap 98.75% one-sided upper bound 0.0029346273 (quantiles [-0.0326123598, -0.0152608733, 0.0029346273]); criterion statistic -0.0029346273. | refuted |
| D3 | 2 | decision | The remaining conditional linear edge tests did not establish positive u1→u3 or negative u3→u1 coefficients; their intervals and per-record signs are uncertain, so I will not treat those as confirmed causal edges or claim their absence. For prediction, retain a compact linear state model: training-r | inconclusive |
| D4 | 2 | decision | Keep the full pooled degree-1 one-step regression already submitted rather than prune the two weak cross-terms: leave-one-recording-out mean change R² was 0.01627 for the full model versus 0.01607 when omitting u3→u1 and u1→u3. This small difference is not evidence for those edges, but does not supp | inconclusive |

Sessions: [s01](20261204-155613-study-chain4-hidden-structured-0.4-32994-m002-g1c1-r0/s01.md) · [s02](20261204-155613-study-chain4-hidden-structured-0.4-32994-m002-g1c1-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

## What we learned about this system
- Conditional, centered finite-difference linear regressions with recording-stratified 100-sample block bootstrap supported u2→u1 positively, u3→u2 negatively, u2→u3 positively, and u1→u2 negatively (H1–H4). They were consistent enough across the three training recordings to meet the one-sided confidence-bound criteria.
- The remaining signed linear claims were not established: u1→u3 positive had bootstrap 1.25th percentile -0.00998; u3→u1 negative had upper 98.75th percentile 0.00293. These tests do not establish absence or rule out nonlinear effects.
- A full pooled linear one-step model generalized marginally better in leave-one-recording-out comparison (mean change R² 0.01627) than removing the two unconfirmed cross-terms (0.01607). Polynomial degrees 2–4 generalized worse than degree 1.
- Submitted full linear model scored validation one-step change R² 0.0198, equal to the supplied VAR(1) reference. The training check found acceptable rollout/stability.

## What to try next
- If another opportunity to study this system appears, replicate the four supported edge tests on independent recordings or with a distinct method; test nonlinear conditional effects for the two unresolved pairs before making any absence claim.
- Improve prediction only with training-recording holdout tests that preserve recording boundaries. The marginal advantage of the full linear model over pruning was tiny, so don't interpret it as causal support.
- Preserve the written equations/model and use them as a baseline; validation feedback was limited to a single aggregate score.
```
