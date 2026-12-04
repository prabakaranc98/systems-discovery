# Study: grid · `20261204-151318-study-grid-structured-0.4-42363-m001-minimal-sel-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0317 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1985678, Requested 25744. Please try again in 343ms. Visit

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| agent | no valid submission | – | – |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|

## Discovery trace (lab notebook)

1 observations, 3 hypotheses (3 supported), 3 tests, 0 decisions; 112 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training data report: 3 recordings × 4000 rows (12,000 total), 9 variables, no missing values. w variables ranges about [-1.51,1.45], phi variables about [-1.21,0.58], units as brief (frequency units unstated, radians); dt 0.05 s. Within-series lag-1 autocorrelation is high (w .975-.976, phi .993-.9 | inconclusive |
| H1 | 1 | hypothesis | The relative phase kinematics are well approximated by phi_i(t+dt)-phi_i(t)=dt*(w_i-w1). · predicts: The exact kinematic increment model achieves a worst-recording R² above 0.95 for phi2..phi5 increments. | inconclusive |
| T1 | 1 | test | tests H1 with `test_kin.py`: min_r2=0.9869598144279007; mean_r2=0.9890790264611229 | supported |
| H2 | 1 | hypothesis | The power network has direct swing-equation coupling on bus-pair lines (1,2), (1,5), (2,3), (2,4), (3,4), (4,5); the other four bus pairs have no direct line coupling. · predicts: A physically constrained shared-susceptance fit to smoothed frequency accelerations will yield positive K near 2 on all  | inconclusive |
| T2 | 1 | test | tests H2 with `test_topology.py`: recording gaps=[1.4136346285919341,1.6050564950688126,1.256599956111488]; worst_gap=1.256599956111488 | supported |
| H3 | 1 | hypothesis | Frequency acceleration follows swing dynamics: a bus-specific constant power term, local linear damping, and equal-and-opposite sinusoidal coupling only along the six identified lines. · predicts: This constrained physical model fitted on two training recordings predicts positive one-step frequency- | inconclusive |
| T3 | 1 | test | tests H3 with `test_swing_cv.py`: held-recording pooled R²=[0.27486151498945166,0.2700391306195312,0.23404698931242185]; worst_r2=0.23404698931242185 | supported |

Sessions: [s01](20261204-151318-study-grid-structured-0.4-42363-m001-minimal-sel-r1/s01.md)

## The agent's notes at the end

```
# Notes
```
