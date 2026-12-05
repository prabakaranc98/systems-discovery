# Study: common-cause · `20261204-210641-study-common-cause-structured-0.5-15593-c010-v05-r2`

Experiment E014 · harness agent-study 0.5.0 · model `gpt-6-luna` · 2 episodes · $0.0442 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.013 | 0.013 | 0.800 | – | The observed conditional drift is approximately linear. Evidence supports predictive direct-effect candidates u1→u2 and u2→u3 after conditioning on other observed states, though shared unobserved drivers cannot be exclud |
| 2 | 2 | 0.013 | 0.013 | 0.800 | – | The data support positive conditional predictive effects u1→u2 and u2→u3. Conditional tests of u1→u3, u3→u1 and u3→u2 were inconclusive, so those pairs are not asserted absent. Submit the parsimonious pooled linear deriv |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (2 supported, 1 refuted, 4 inconclusive), 7 tests, 2 decisions; 1538 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train and validation have 3 variables in dimensionless units, sampled every 0.1 time units, with no missing values. Train has 3 independent 2500-point recordings; validation has 2. All series are strongly autocorrelated (lag-1 about 0.96–0.997), and cross-variable lagged level correlations are subst | inconclusive |
| H1 | 1 | hypothesis | u1 directly drives u2, with a positive local effect after conditioning on current u2 and u3. · predicts: In a regression of within-recording Δu2/0.1 on u1,u2,u3 and recording intercepts, the partial coefficient of u1 is positive and has HAC-corrected two-sided p < 0.01. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: u1 coefficient=0.181223; HAC SE=0.019234; t=9.4220; two-sided p=5.77867e-21. | supported |
| H2 | 1 | hypothesis | u2 directly drives u1, with a positive local effect after conditioning on current u1 and u3. · predicts: In a regression of within-recording Δu1/0.1 on u1,u2,u3 and recording intercepts, the partial coefficient of u2 is positive and has HAC-corrected two-sided p < 0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: u2 coefficient=0.0330580; HAC SE=0.0196146; t=1.68538; two-sided p=0.0919569. | inconclusive |
| H3 | 1 | hypothesis | u2 directly drives u3, with a positive local effect conditional on u1 and u3. · predicts: The partial u2 coefficient in the within-recording regression of Δu3/0.1 on u1,u2,u3 has two-sided HAC p < 0.01. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: u2 coefficient=0.0966731; HAC SE=0.0199051; t=4.85669; two-sided p=1.21785e-06. | supported |
| D1 | 1 | decision | Use a parsimonious linear continuous-time drift model estimated from pooled training transitions for equations and one-step prediction. Rank u1→u2 and u2→u3 highest because their conditional effects passed HAC existence tests; retain every other directed pair in graph.json with lower screening-based | inconclusive |
| H4 | 2 | hypothesis | u1 directly drives u3 with a nonzero local linear effect after conditioning on current u1, u2, and u3. · predicts: The shared u1 slope in the recording-fixed-effect regression of Δu3/0.1 on current states has HAC two-sided p < 0.01. | inconclusive |
| H5 | 2 | hypothesis | u3 directly drives u1 with a nonzero local linear effect after conditioning on current u1, u2, and u3. · predicts: The shared u3 slope in the recording-fixed-effect regression of Δu1/0.1 on current states has HAC two-sided p < 0.01. | inconclusive |
| T4 | 2 | test | tests H4 with `test_h45.py`: u1->u3 coefficient=-0.00789546, HAC SE=0.0183962, t=-0.429189, two-sided p=0.667797749277. | inconclusive |
| T5 | 2 | test | tests H5 with `test_h45.py`: u3->u1 coefficient=0.00896026, HAC SE=0.0343645, t=0.260742, two-sided p=0.794298997412. | inconclusive |
| H6 | 2 | hypothesis | u3 directly drives u2 with a nonzero local linear effect after conditioning on current u1, u2, and u3. · predicts: The shared u3 slope in the recording-fixed-effect regression of Δu2/0.1 on current states has HAC two-sided p < 0.01. | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: u3->u2 coefficient=-0.0356944, HAC SE=0.0355118, t=-1.00514, two-sided p=0.314860040109. | inconclusive |
| D2 | 2 | decision | Extended the conditional HAC screen to all three previously unaddressed ordered pairs. The three additional tests did not establish direct effects; they remain unresolved rather than being treated as proven absences. Keep the two previously supported links highest-ranked, but avoid adding a complica | inconclusive |
| H7 | 2 | hypothesis | A modest nonlinear (quadratic and cubic state terms) drift model predicts held-out recording changes better than the pooled linear drift model. · predicts: Leave-one-recording-out mean held-out derivative R² improvement from polynomial terms over linear terms exceeds 0.005 across the three targets a | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: Held-out gains (poly minus linear) by fold: -0.00539286, -0.00136476, -0.00325504; mean across folds and targets=-0.00333756. | refuted |

Sessions: [s01](20261204-210641-study-common-cause-structured-0.5-15593-c010-v05-r2/s01.md) · [s02](20261204-210641-study-common-cause-structured-0.5-15593-c010-v05-r2/s02.md)

## The agent's notes at the end

```
g of other slopes gave no strong evidence for u1→u3, u3→u1 or u3→u2, but no rigorous absence tests were run.
- A pooled linear drift model and Euler update achieved validation one-step change R²=0.0125, matching the stated VAR(1) reference. Training check: 1-step R²=0.009; 10-step change R²=0.118; stable under the 1SD and 3SD pushes. No second submission used.

## Next episode
- Start from these tested results, rerun the data report if data differ, and do not treat this as proof of direct causality under latent confounding.
- To improve model: try richer but regularized nonlinear drift and/or lagged/noisy-state handling on training data; compare by held-out recordings or block validation. Be wary that raw increments are very noisy and near-zero one-step score may be irreducible.
- Further graph work: screen all six directed cross-pairs with conditional derivative models and HAC/block-resampling uncertainty. Use preregistered existence tests for edge claims, and equivalence/power analysis before claiming absences. Check whether coefficients and predictions replicate across recordings.
- Preserve the stable linear model as a baseline; run check before submit and use the second submission only if a training-only model comparison justifies it.

# Episode 2 notes

## What changed
- Continued from the prior notebook; the original data report was retained (three train and two validation recordings, each 2500 points; dt=0.1, no missing values, highly persistent variables).
- New conditional derivative/HAC(20) tests (recording intercepts, other current states controlled) did not establish u1→u3 (coefficient -0.00790, p=0.668), u3→u1 (0.00896, p=0.794), or u3→u2 (-0.03569, p=0.315). All three are inconclusive, not proven absences. Do not remove these pairs from the graph.
- Recording-held-out comparison of degree-3 polynomial drift against linear drift showed mean change-R² gain -0.00334; all three folds were worse. This argues against adding these nonlinear features with the available sample.
- Submitted pooled linear derivative model again: validation one-step change R²=0.0125, equal to the VAR(1) reference. Training check: 1-step R²=0.009; 10-step rollout change R²=0.118; push tests stable (largest 10-step move 0.20 and 0.31 data ranges at 1SD/3SD). Equation is parsimonious, but predictive advantage is very small.
- Current graph has all six directed cross-pairs. Rank u1→u2 and u2→u3 highest due to supported conditional existence evidence; other edges remain low-confidence and unresolved. Do not interpret graph as proving absence/presence for nonsignificant edges.

## Final account
Conditional observations support direct predictive effects u1→u2 and u2→u3 in the linear instantaneous conditional model. The other tested cross-pairs were not resolved. Latent drivers, measurement noise, and nonlinear or delayed effects remain possible. The data support only weak one-step prediction; nonlinear polynomial terms tested here hurt held-out-recording performance.
```
