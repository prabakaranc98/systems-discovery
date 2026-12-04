# Study: chain3 · `20261204-152744-study-chain3-structured-0.4-5050-m001-g2c2-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0394 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1991767, Requested 17914. Please try again in 291ms. Visit

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 27% | 0.169 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.165 |
| SINDy (equations, model) | – | 100% / 14% | 0.168 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.246 | 0.169 | 1.000 | 100% / 27% | A quadratic polynomial continuous-time rate model captures useful state-dependent behavior. Held-recording prediction supports improvement over baseline (H1) and specifically supports the predictive contribution s2→s1 (H |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (4 supported), 4 tests, 1 decisions; 144 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | report.py output:

data/train.csv rows 7500 recordings 3 units: dimensionless; dt 0.1
lengths {0: 2500, 1: 2500, 2: 2500} missing {'recording': 0, 't': 0, 's1': 0, 's2': 0, 's3': 0}
ranges {'s1': (1.06984, 3.76316), 's2': (0.0762755, 2.40953), 's3': (0.658411, 2.68492)}
lag1 autocorr s1 0.9897
lag1  | inconclusive |
| H1 | 1 | hypothesis | A quadratic state-dependent differential model predicts held-out recording changes better than persistence, with pooled held-recording R² above 0.19. · predicts: Leave-one-recording-out R² for the degree-2 polynomial model will exceed 0.19. | inconclusive |
| T1 | 1 | test | tests H1 with `test_poly.py`: pooled_holdout_R2 0.19663755 | supported |
| H2 | 1 | hypothesis | s2 contributes predictive information to s1 dynamics beyond s1 and other contemporaneous state variables. · predicts: Removing every degree-2 library feature containing s2 will reduce leave-one-recording-out pooled R² for s1 by more than 0.005. · refines H1 | inconclusive |
| T2 | 1 | test | tests H2 with `edge_test.py`: target 1 full_R2 0.2908693928705016; source 2 ablated_R2 0.025895539100787235; gain 0.2649738537697144 | supported |
| H3 | 1 | hypothesis | The remaining screened interactions s1→s2, s3→s2 and s2→s3 each improve held-recording prediction beyond target self-state and other source. · predicts: The minimum of the three per-edge degree-2 ablation gains in leave-one-recording-out R² will exceed 0.005. · refines H1 | inconclusive |
| T3 | 2 | test | The registered three-edge predictive claim passes: all three cross-source ablations reduce held-recording R² by more than 0.005 in the preregistered quadratic model. | supported |
| H4 | 2 | hypothesis | The weak screened cross-edges s1→s3 and s3→s1 provide negligible out-of-recording predictive information beyond the other states in the quadratic model. · predicts: The maximum of the two full-minus-source-ablated leave-one-recording-out R² gains will be less than 0.005. · refines H1 | inconclusive |
| T4 | 2 | test | The maximum held-recording R² gain for the two weak screened directions is below the preregistered cutoff. | supported |
| D1 | 2 | decision | H3 and H4 now provide a recording-held-out screen for all six cross directions. I will treat the four larger gains as predictive edges and the two near-zero gains as unresolved causal absences but omit them in the submitted graph. Next I will inspect robustness/stability and improve the deployable p | inconclusive |

Sessions: [s01](20261204-152744-study-chain3-structured-0.4-5050-m001-g2c2-r0/s01.md) · [s02](20261204-152744-study-chain3-structured-0.4-5050-m001-g2c2-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes — chain3

## Data and methods
- Three training recordings and two validation recordings, each 2500 samples at dt=0.1; dimensionless, positive variables, no missing data. Very high lag-1 autocorrelation makes level correlations misleading.
- `report.py` records ranges/autocorrelation/lagged correlations. Its representative-recording lag correlations are descriptive only; don't treat as causal evidence.
- `test_poly.py`: pool Δs/0.1 response, fit polynomial current-state model, hold out entire recordings. Degree-2 got pooled train leave-one-recording-out R² 0.19663755 vs persistence 0.
- `edge_test.py`: ablate all terms that contain a candidate source, compare pooled held-recording R². Tested s2→s1 gain was 0.26497385. The same script screened the other cross edges, though those results were not entered as a hypothesis test in the notebook.
- Quadratic ridge fitted rate model submitted in `model.py` / `equations.json`. Validation one-step change R² was 0.2458, better than VAR(1) 0.1639.

## Conclusions and caveats
- H1 supported: quadratic model prediction exceeded its preregistered 0.19 whole-recording CV threshold (0.19664).
- H2 supported as a predictive edge: omitting s2 terms greatly reduced held-recording prediction of s1 (gain 0.26497 > 0.005). Observational prediction is not intervention evidence.
- Screening values from `edge_test.py` for (source→target): s1→s2 .12215; s3→s2 .05752; s2→s3 .05880; s3→s1 .00010; s1→s3 .00031. They are screening stats, not established conclusions: formally test them in episode 2, preferably across multiple defensible model libraries / temporal smoothing and with a preregistered criterion.
- Model's validation score was respectable, but no truth-free stability/rollout check was run; run `check` after refreshing files before next submission. Examine rollout and stability; polynomial fits can diverge outside observed ranges.
- On episode 2, use the available budget to formally test H3 (the three screened edges), estimate coefficient stability, refine/sparsify equations, run `check`, and use the second submission only if it can improve validation performance.
```
