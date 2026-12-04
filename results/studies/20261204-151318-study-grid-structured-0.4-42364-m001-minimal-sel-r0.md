# Study: grid · `20261204-151318-study-grid-structured-0.4-42364-m001-minimal-sel-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0332 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1991805, Requested 9121. Please try again in 28ms. Visit h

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

1 observations, 3 hypotheses (3 supported), 3 tests, 0 decisions; 125 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 recordings × 4000 samples; validation 2 × 4000; dt 0.05 s, all 9 state columns complete. Frequencies range about -1.5 to 1.45, phase angles about -1.3 to 0.58 rad. Lag-1 autocorrelation high (w≈0.973–0.978, phi≈0.993–0.996). Strong phase-to-phase lagged correlations, notably among phi2,p | inconclusive |
| H1 | 1 | hypothesis | Each relative phase evolves as d(phi_i)/dt = w_i - w1 (i=2..5), with sampled change approximated by dt times the instantaneous frequency difference. · predicts: A regression of one-step phase changes on contemporaneous w_i-w1 across training recordings will have R² > 0.98 and slope near dt. | inconclusive |
| T1 | 1 | test | tests H1 with `phase_test.py`: phase_r2=0.9892300696024464; slope_on_dt_frequency_difference=0.9916435135168605 | supported |
| H2 | 1 | hypothesis | The direct phase-coupling links among buses are 1–2, 1–5, 2–3, 2–4, 3–4, and 4–5; force on each endpoint depends on the signed sine of the phase difference. · predicts: When each candidate edge term is removed from an otherwise saturated acceleration equation (constant, local frequency, and all othe | inconclusive |
| T2 | 1 | test | tests H2 with `topology_test.py`: edge_1_2_reduction 0.053369434718
edge_1_5_reduction 0.053733270227
edge_2_3_reduction 0.059083631151
edge_2_4_reduction 0.047708439899
edge_3_4_reduction 0.052018820702
edge_4_5_reduction 0.056815733454
min_reduction 0.04770843989911541 | supported |
| H3 | 1 | hypothesis | A sparse swing-equation predictor (local frequency damping, constant injection, and only the six screened sine-coupled bus links, plus kinematic phase equations) predicts one-step changes better than a dense linear VAR on recordings not used for fitting. · predicts: Leave-one-recording-out training  | inconclusive |
| T3 | 1 | test | tests H3 with `model_cv.py`: relative_improvement 0.0011210253227180362; physical_r2 0.31664833930189074; var_r2 0.3158814250556363 | supported |

Sessions: [s01](20261204-151318-study-grid-structured-0.4-42364-m001-minimal-sel-r0/s01.md) · [s02](20261204-151318-study-grid-structured-0.4-42364-m001-minimal-sel-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes: power-network system

## What was established
- Data are 3 train recordings and 2 validation recordings, each 4000 samples at 0.05 s; all nine states are complete. State is very autocorrelated (frequency lag-1 about .97, phase .99+).
- H1 supported: phase increments are approximately dt*(w_i-w1); phase regression R²=.98923 and slope=.99164 relative to this prediction.
- H2 supported: leave-one-whole-recording-out screening of each sine-coupled pair, conditional on all other phase-pair sine terms and local w, supports bus pairs 1-2, 1-5, 2-3, 2-4, 3-4, 4-5. Minimum heldout SSE reduction=.04771; the other four candidate pairs had near-zero heldout gain in exploratory screen.
- H3 supported weakly: sparse physical predictor improves pooled LOO SSE over VAR(1) by only .00112 relative. Thus keep modest confidence in the predicted advantage.
- Fitted equations/model are in workspace. The check reported 1-step change R²=.580 mean, 10-step rollout change R²=.859; 1 SD and 3 SD pushes stayed within 0.61 and 0.77 data ranges over 10 steps. It flagged graph coverage as 75/72 ordered pairs, so remove self-loops and ensure a valid unique ranking of all 72 non-self pairs before submitting.
- No submission yet. Two episodes total; episode 1 is ending. Use current coefficients/model as starting point, don't start over. At episode 2, inspect graph coverage, possibly submit after making graph valid, and use validation score only as allowed feedback. Avoid spending another episode on trivial re-fitting. Validation score not yet observed.

## Files
report.py: required data report. phase_test.py, topology_test.py, model_cv.py: tests. make_files.py: generated equations/model/graph. Current graph may need correction due self loops/coverage warning.
```
