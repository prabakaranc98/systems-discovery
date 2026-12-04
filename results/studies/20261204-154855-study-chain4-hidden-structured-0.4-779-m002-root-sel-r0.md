# Study: chain4-hidden · `20261204-154855-study-chain4-hidden-structured-0.4-779-m002-root-sel-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0583 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.625 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.020 | 0.011 | 0.625 | – | The strongest evidence supports a modest, approximately linear state-dependent drift: a linear Euler model generalizes better than persistence in leave-one-recording-out training tests (H3). The fitted drift associates u |
| 2 | 2 | 0.020 | 0.011 | 0.625 | – | A modest state-dependent linear drift captures predictive structure in the observed quantities. Independent-recording cross-validation supports the linear model over persistence, and degree/interval comparisons favor ret |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (1 supported, 2 refuted, 4 inconclusive), 7 tests, 1 decisions; 182 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings × 2500 rows; validation 2 × 2500. All u variables complete, dimensionless, dt=0.1. Train ranges: u1 0.756–2.864, u2 0.001–2.118, u3 0.001–1.027; validation similar. Each series is highly autocorrelated at lag 1 (train 0.980–0.993). Lagged pair correlations are sugg | inconclusive |
| H1 | 1 | hypothesis | u3 has a direct negative linear effect on the instantaneous rate of change of u1, conditional on u1, u2 and their quadratic state terms. · predicts: In a pooled quadratic drift regression using nonoverlapping 1-time-unit changes from each training recording, the coefficient of u3 in du1/dt is negati | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: u3 coefficient = -0.3722; HAC SE = 0.2747; z = -1.3551; one-sided p = 0.08769; n=747 interval observations. | refuted |
| H2 | 1 | hypothesis | u2 directly increases the rate of change of u1, with a positive conditional linear contribution after accounting for u1, u3 and quadratic terms. · predicts: In a pooled quadratic drift regression using nonoverlapping one-time-unit changes from the three training recordings, the coefficient of u2 in  | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: u2 coefficient = 0.07664; HAC SE = 0.14757; z = 0.5193; one-sided p = 0.69823; n=747. | refuted |
| H3 | 1 | hypothesis | A linear, state-dependent drift predicts one-step changes better than persistence across independent training recordings. · predicts: A linear least-squares drift fit trained on two recordings and tested on the held-out recording has a mean across-variable one-step change R² greater than 0.005, aver | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Fold mean change R² = 0.016269; per-variable mean R² [0.020576, 0.019536, 0.008696]. Fold R²: [[0.016555,0.011056,0.008211],[0.019146,0.020348,0.011264],[0.026026,0.027203,0.006613]]. | supported |
| H4 | 1 | hypothesis | u1 has a direct negative linear effect on the rate of change of u2, conditional on u2, u3 and quadratic terms. · predicts: In pooled quadratic drift regression on nonoverlapping one-time-unit changes with recording offsets, the coefficient of u1 in du2/dt is negative with a one-sided HAC p-value bel | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: u1 coefficient in du2/dt = 0.0447666; HAC SE = 0.0668837; z = 0.66932; one-sided p_negative = 0.251645; n=747 interval observations. | inconclusive |
| H5 | 2 | hypothesis | u3 has a direct negative linear contribution to du2/dt after conditioning on u1, u2, all quadratic state terms, and recording offsets. · predicts: Using the same 1-time-unit interval quadratic drift regression as H1/H4, the coefficient of u3 in du2/dt is negative with a one-sided HAC Wald p-value be | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: u3 coefficient in du2/dt = -0.0208749; HAC SE = 0.182447; z = -0.114416; one-sided p_negative = 0.454454; n=747 interval observations. | inconclusive |
| H6 | 2 | hypothesis | u2 has a direct positive linear contribution to du3/dt conditional on u1, u3 and quadratic state terms. · predicts: The coefficient of u2 in the 1-time-unit quadratic drift regression for du3/dt is positive with one-sided HAC p<0.01. | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: u2 coefficient in du3/dt = 0.0382961; HAC SE = 0.0646217; z = 0.592621; one-sided p_positive = 0.276718; n=747 interval observations. | inconclusive |
| H7 | 2 | hypothesis | u1 has a direct positive linear contribution to du3/dt conditional on u2, u3 and quadratic state terms. · predicts: In the pooled 1-time-unit quadratic drift regression, u1's coefficient in du3/dt is positive with one-sided within-recording HAC p<0.01. | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: u1 coefficient in du3/dt = -0.0287197; HAC SE = 0.0403670; z = -0.711465; one-sided p_positive = 0.761602; n=747 interval observations. | inconclusive |
| D1 | 2 | decision | Retain the pooled linear Euler drift model: leave-one-recording-out comparisons across interval lengths and polynomial degrees consistently favor linear drift, while quadratic and cubic expansions generalize worse. Keep all six ordered cross-variable pairs ranked rather than excluding any, since con | inconclusive |

Sessions: [s01](20261204-154855-study-chain4-hidden-structured-0.4-779-m002-root-sel-r0/s01.md) · [s02](20261204-154855-study-chain4-hidden-structured-0.4-779-m002-root-sel-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 findings

- Dataset: 3 independent training recordings and 2 validation recordings, each 2500 rows, dt=0.1, no missing values; lag-1 autocorrelation is very high. `report.py` records ranges and correlation diagnostics.
- Linear model: a state-dependent linear drift fit to adjacent one-step changes, evaluated by leaving out each entire training recording, averaged R²=0.01627 versus persistence 0. The individual variable means were 0.02058, 0.01954, 0.00870 (H3 supported; `test_h3.py`). This supports a modest predictive signal, not causal identification by itself.
- Quadratic-drift HAC checks on nonoverlapping one-time-unit changes with recording offsets: u3's linear coefficient in du1/dt was -0.3722 (SE 0.2747, one-sided p=0.08769; H1 did not meet p<0.01); u2's linear coefficient in du1/dt was +0.07664 (SE 0.14757, one-sided p=0.69823; H2 did not meet p<0.01). These failures do not establish absence, especially for nonlinear effects.
- Submitted pooled linear Euler model, with all six cross-variable pairs ranked rather than omitted. Validation one-step change R²=0.0198, matching the provided VAR(1) reference 0.0198. No second submission was used.
- A candidate negative u1→u2 test script (`test_h4.py`) was run, but due the episode step limit its result was not recorded in the notebook; do not cite it as tested evidence.
```
