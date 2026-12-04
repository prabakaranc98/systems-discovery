# Study: biology · `20261204-141501-study-biology-structured-0.4-90399-c005-v04-luna-r1`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0536 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.470 | – | -0.028 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.001 | -0.028 | 0.470 | – | The data support only modest predictive structure: fixed ridge state-to-change models beat zero-change prediction on each of the three leave-one-recording-out folds at λ=300 and λ=1000. A more heavily shrunken λ=1000 poo |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (4 supported, 2 refuted), 6 tests, 1 decisions; 155 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 recordings of 21 points each from t=0 to 1000 at 50-unit intervals; validation has one 21-point recording. Ten normalized expression variables, no missing values. Per-recording lag-1 autocorrelation and lagged correlations vary sharply, consistent with differing interventions/trajectorie | inconclusive |
| H1 | 1 | hypothesis | The current expression state contains reproducible information about the next expression change beyond persistence, even when an entire recording is held out. · predicts: A pooled gene-wise linear model of ΔG_j from contemporaneous expression levels will achieve positive aggregate held-out R² on lea | inconclusive |
| T1 | 1 | test | tests H1 with `test1.py`: Held-recording R²: -1.6174, -1.2270, -2.0349; aggregate -1.68345; per-gene [-0.830,-0.061,-0.970,-0.879,-0.730,-6.614,-2.170,-4.209,0.023,-0.074]. | refuted |
| H2 | 1 | hypothesis | A strongly regularized pooled state-to-change linear model predicts held-out recording changes better than persistence. · predicts: With features standardized using training-fold statistics and ridge penalty λ=100 (10 predictors; intercept unpenalized), each leave-one-recording-out fold will have ch | inconclusive |
| T2 | 1 | test | tests H2 with `ridge_test.py`: Fold R² values at λ=100 using fold-local scaling were 0.07194, 0.02908, -0.03436; min=-0.03436. | refuted |
| H3 | 1 | hypothesis | A highly shrunken linear mapping from the current expression state to one-step changes yields a small but consistent recording-held-out gain over persistence. · predicts: At ridge penalty λ=300 with scaling learned inside each training fold, every held-out recording has positive change-R². | inconclusive |
| T3 | 1 | test | tests H3 with `ridge300_test.py`: At λ=300 the three fold R² values were 0.0376, 0.0426, 0.0385; minimum=0.0376. | supported |
| H4 | 2 | hypothesis | With λ fixed at 300, the pooled ridge state-to-change model generalizes better than a training-fold constant-change predictor on each held-out recording. · predicts: The minimum across the three leave-one-recording-out folds of the fractional held-recording SSE reduction versus that fold's training- | inconclusive |
| T4 | 2 | test | tests H4 with `ridge_vs_mean.py`: Per-fold fractional SSE reductions versus training-mean change predictor were 0.039314, 0.044202, and 0.039586; minimum=0.039314. | supported |
| H5 | 2 | hypothesis | The λ=300 ridge model predicts held-out recording changes better than persistence (zero predicted change) under the score's zero-change baseline. · predicts: For each leave-one-recording-out fold, its fractional reduction in SSE relative to zero prediction is positive; in particular the minimum fold | inconclusive |
| T5 | 2 | test | tests H5 with `ridge_vs_zero.py`: Fold fractional SSE reductions versus zero-change prediction were 0.038759, 0.043865, and 0.039454; minimum=0.038759. | supported |
| H6 | 2 | hypothesis | A more strongly regularized pooled ridge model (λ=1000) retains a held-recording gain over zero-change prediction, providing a simpler and potentially more stable alternative to λ=300. · predicts: The minimum of three leave-one-recording-out fractional SSE reductions versus zero-change prediction is | inconclusive |
| T6 | 2 | test | tests H6 with `ridge1000.py`: At λ=1000, fold fractional SSE reductions versus zero change were 0.014423, 0.018963, and 0.022580; minimum=0.014423. | supported |
| D1 | 2 | decision | The ridge models outperform zero-change in all three recording-held-out folds at λ=300 and at λ=1000, but the gains are modest and the λ=300 full-fit training diagnostic has poor centered rollout/one-step behavior. I will switch the final predictor to λ=1000 as the more heavily shrunken candidate, r | inconclusive |

Sessions: [s01](20261204-141501-study-biology-structured-0.4-90399-c005-v04-luna-r1/s01.md) · [s02](20261204-141501-study-biology-structured-0.4-90399-c005-v04-luna-r1/s02.md)

## The agent's notes at the end

```
Episode 1 notes
- Data: 3 training recordings × 21 points, one validation recording × 21; Δ values are noisy and recording trajectories/interventions differ. Do not join recordings when differencing.
- OLS Δ~all contemporaneous genes failed leave-one-recording-out badly (aggregate R² -1.68). Ridge CV: fixed λ=300 with fold-local scaling gave small positive fold scores (0.038–0.043), but λ was selected after sweeping and is likely optimistic.
- The fitted λ=300 model failed training sanity check: 1-step change R² -0.211, 10-step -5.14, pushes unstable. Final episode-1 submission therefore uses persistence; this is conservative, not a causal conclusion.
- No causal edge is established. All pairs were included in graph only to avoid claiming unsupported absences; coefficient ranking is merely exploratory.
- Next: start with persistence baseline; inspect residual scale; use nested/leave-one-recording-out hyperparameter selection and extremely strong shrinkage; compare stability and rollout before validation submission. Avoid interpreting coefficients as causal given three noisy, perturbed series.

Episode 2 wrap-up: Keep the data report O1; do not repeat it. The most robust result is small held-recording predictive gains versus zero change (H5/H6), not causal edge identification. Submitted λ=1000 linear model scored validation R² 0.0009 (submission 1). 90 edge rankings are exploratory, no absent edges tested. Despite positive blocked CV, rollout metrics remain negative; be cautious about mechanistic interpretation.

Next: start from the established observation O1; prioritize simple, shrinkage-heavy models and evaluate with leave-one-recording-out validation against zero-change, with all scaling fitted inside folds. Compare to constant drift too, but treat three-recording CV as weak evidence. Run check() after final model construction; its rollout/push diagnostics can flag trouble even when blocked CV is slightly positive. Avoid causal edge claims from raw correlations or unstable coefficients: seek perturbation-aware conditional tests and independent replication, and keep unknown pairs exploratory. The validation gain here was only 0.0009, so use the remaining submission only if a model has credible evidence of beating persistence; do not spend it on an unvalidated parameter sweep.
```
