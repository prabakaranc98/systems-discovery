# Study: fhn2 · `20261204-151336-study-fhn2-structured-0.4-42359-m001-gen-3-sel-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0246 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1987879, Requested 20547. Please try again in 253ms. Visit

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| agent | no valid submission | – | – |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.312 |
| SINDy (equations, model) | – | 69% / 17% | 0.546 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|

## Discovery trace (lab notebook)

1 observations, 2 hypotheses (1 open, 1 inconclusive), 1 tests, 1 decisions; 98 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | source=data/train.csv; native files: none; cleaning: none (CSV read as recorded); units=dimensionless; dt=0.1 time units; never concatenate recording boundaries
columns= ['recording', 't', 'a1', 'b1', 'a2', 'b2'] rows= 9000 recordings= [0, 1, 2]
recording=0 length=3000 t_range=(0,299.9)
  a1: range= | inconclusive |
| H1 | 1 | hypothesis | Each of the four within-unit pairs has a positive held-out incremental one-step predictive association in the indicated direction, conditional on all four current state variables: a1→b1, b1→a1, a2→b2, b2→a2. This is not an identified causal effect. · predicts: Training recordings 0-1 linear delta mo | inconclusive |
| T1 | 1 | test | tests H1 with `confirm_pairs.py`: a1->b1 improvement_MSE=6.77267358e-07 lower_98.75pct=-1.517022734e-06 coef_full=0.009409529888; b1->a1 improvement_MSE=2.795829993e-05 lower_98.75pct=-3.464841479e-05 coef_full=-0.05196224558; a2->b2 improvement_MSE=4.231229292e-06 lower_98.75pct=8.39590838e-07 coef | inconclusive |
| D1 | 1 | decision | Strategy: prioritize conditional-prediction claims over causal language. The all-four within-pair predictive screen did not clear its pre-registered group criterion; only a2→b2 cleared the conservative per-member lower bound. Current-state OLS and correlations are screens, not causal evidence. Build | inconclusive |
| H2 | 1 | hypothesis | A linear one-step model of the four next-state changes fitted by pooled OLS to recordings 0-1 predicts the unseen recording 2 better than persistence, on average across equally weighted variables. · predicts: The mean target-normalized error reduction relative to predicting zero change will be posit | inconclusive |

Sessions: [s01](20261204-151336-study-fhn2-structured-0.4-42359-m001-gen-3-sel-r1/s01.md)

## The agent's notes at the end

```
# Notes
```
