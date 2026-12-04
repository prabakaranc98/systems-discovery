# Study: fhn2 · `20261204-151336-study-fhn2-structured-0.4-42360-m001-root-sel-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0196 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1991372, Requested 17724. Please try again in 273ms. Visit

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

1 observations, 2 hypotheses (2 supported), 2 tests, 0 decisions; 97 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | The report script executed successfully and printed the requested data report for training and validation: recording lengths and timestep, variable ranges, missingness, autocorrelations at multiple lags, and lagged correlations. No missing values are present. The trajectories are strongly persistent | inconclusive |
| H1 | 1 | hypothesis | Adding the other oscillator's a variable to the conditional one-step change model improves prediction of both a1 and a2 on a fully held-out recording, with a reduction in MSE of at least 2.5e-5 for each target. · predicts: The minimum (across a1 and a2) leave-one-recording-out MSE reduction from inc | inconclusive |
| T1 | 1 | test | H1's pre-registered minimum held-out MSE reduction is 0.0000512223, above its 0.000025 threshold, so adding each opposite a state consistently improves prediction in leave-one-recording-out tests. | supported |
| H2 | 1 | hypothesis | A restricted cubic two-unit model (a1 and a2 equations use constant, own a, own a cubed, own b, and opposite a; b equations use constant, own a, own b) predicts held-out recording changes better than a full linear VAR model. · predicts: The average per-variable leave-one-recording-out change-MSE of  | inconclusive |
| T2 | 1 | test | The pre-registered held-out MSE gain is 0.0003797763, exceeding 0.0002. The restricted cubic model improves substantially over linear VAR, largely on a1/a2 (their held-out MSEs are about 0.00023 rather than about 0.00099); b equations are similar to the VAR. | supported |

Sessions: [s01](20261204-151336-study-fhn2-structured-0.4-42360-m001-root-sel-r1/s01.md)

## The agent's notes at the end

```
# Notes
```
