# Study: chain3 · `20261204-151344-study-chain3-structured-0.4-42350-m001-root-sel-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0444 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1986511, Requested 14687. Please try again in 36ms. Visit 

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| agent | no valid submission | – | – |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.165 |
| SINDy (equations, model) | – | 100% / 14% | 0.168 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (6 supported), 6 tests, 0 decisions; 130 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train and validation each have independent recordings, dt=0.1, no missing values; variables dimensionless. Train 3x2500 rows, ranges s1 [1.070,3.763], s2 [0.076,2.410], s3 [0.658,2.685]. Validation 2x2500, ranges s1 [0.079,5.033], s2 [0.001,3.861], s3 [0.001,2.690]. Within-run state lag-one autocorr | inconclusive |
| H1 | 1 | hypothesis | A pooled linear instantaneous-state model for the one-step changes predicts unseen recordings better than persistence, consistent with substantial state-dependent dynamics. · predicts: Leave-one-recording-out average R² of Δs targets will exceed 0.03. | inconclusive |
| T1 | 1 | test | tests H1 with `test1.py`: mean_r2=0.17990022575598297; per_target=[0.2827268359010945,0.18029380762015668,0.07668003374669774] | supported |
| H2 | 1 | hypothesis | Including s2 in the instantaneous-state feature set materially improves out-of-recording prediction of s1 changes, consistent with a direct s2→s1 influence. · predicts: Removing all degree-1/2 polynomial terms involving s2 increases total leave-one-recording-out squared error for Δs1 by more than 1. | inconclusive |
| T2 | 1 | test | tests H2 with `ablate.py`: s2→s1 SSE reduction=6.085880253510123 | supported |
| H3 | 1 | hypothesis | Including s1 materially improves out-of-recording prediction of s2 changes, consistent with s1→s2. · predicts: Removing all degree-1/2 terms involving s1 increases leave-one-recording-out SSE for Δs2 by more than 1.0. · refines H1 | inconclusive |
| T3 | 1 | test | tests H3 with `ablate.py`: s1→s2 SSE reduction=2.561498710743887 | supported |
| H4 | 2 | hypothesis | Including s3 terms materially improves leave-one-recording-out prediction of s2 changes, consistent with s3→s2. · predicts: Removing degree-1/2 terms containing s3 increases held-out SSE for Δs2 by more than 1.0. · refines H1 | inconclusive |
| T4 | 2 | test | tests H4 with `ablate.py`: s3→s2 SSE reduction=1.2061158591956342 | supported |
| H5 | 2 | hypothesis | Including s2 terms materially improves leave-one-recording-out prediction of s3 changes, consistent with s2→s3. · predicts: Removing degree-1/2 terms containing s2 increases held-out SSE for Δs3 by more than 1.0. · refines H1 | inconclusive |
| T5 | 2 | test | tests H5 with `ablate.py`: s2→s3 SSE reduction=1.0811677398596977 | supported |
| H6 | 2 | hypothesis | A degree-2 polynomial change model generalizes better across training recordings than a linear state model. · predicts: The leave-one-recording-out mean change R² gain from quadratic features over linear is greater than 0.005. · refines H1 | inconclusive |
| T6 | 2 | test | tests H6 with `cv_gain.py`: degree1 mean R²=0.179900225756; degree2 mean R²=0.188764836655; gain=0.008864610899 | supported |

Sessions: [s01](20261204-151344-study-chain3-structured-0.4-42350-m001-root-sel-r0/s01.md) · [s02](20261204-151344-study-chain3-structured-0.4-42350-m001-root-sel-r0/s02.md)

## The agent's notes at the end

```
Episode 1 notes
- Data are 3 long independent recordings for training, 2 for validation; timestep 0.1, no missing data. State persistence is high and per-step changes are noisy.
- Pooled linear change regression generalizes across training recordings (leave-one-recording-out mean R² 0.180); degree-2 polynomial only slightly improves this (0.189), while degree 3/4 did not improve meaningfully. Main useful evidence is grouped held-out recordings, not random row splits.
- Degree-2 terms yield modest one-step train check skill (mean change R² 0.200), and 10-step rollout check R² 0.633; small/large pushes remained bounded over 10 steps. No validation score was obtained because no submission was made.
- Incremental polynomial screening showed largest held-out contribution from s2 for s1 changes (SSE reduction 6.086), and s1 for s2 changes (2.561); these are predictive evidence only, not interventions.
- Next episode: use Strategy section of playbook; consider refining equations/model and validation performance before building on graph interpretation. Keep all pairs unless absence is actually tested.
```
