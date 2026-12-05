# Study: chain4-hidden · `20261204-210657-study-chain4-hidden-structured-0.5-15596-c010-v05-r2`

Experiment E014 · harness agent-study 0.5.0 · model `gpt-6-luna` · 2 episodes · $0.0148 · stop: api error: APITimeoutError: Request timed out.

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| agent | no valid submission | – | – |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|

## Discovery trace (lab notebook)

1 observations, 1 hypotheses (1 inconclusive), 1 tests, 0 decisions; 1267 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 rows, validation 2 of 2500; dt=0.1, no missing values, all observed quantities positive. u1 range 0.756–2.864, u2 0.001–2.118, u3 0.001–1.027 in train. All have high lag-1 autocorrelation (~0.98–0.99); simple lagged correlations are weak and potentially mis | inconclusive |
| H1 | 1 | hypothesis | u1 directly drives u2 with a nonzero additive linear contribution to the instantaneous change, conditional on u2 and u3. · predicts: A model predicting Δu2 from current u1,u2,u3 will have lower held-out squared error than one using only u2,u3 on recordings held out from fitting. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: blocks=147; mean held-out MSE improvement=0.0003181011; bootstrap 5th percentile lower bound=-0.0000335253; median=0.0003224173 | inconclusive |

Sessions: [s01](20261204-210657-study-chain4-hidden-structured-0.5-15596-c010-v05-r2/s01.md)

## The agent's notes at the end

```
# Notes
```
