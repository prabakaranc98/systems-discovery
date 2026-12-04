# Study: biology · `20261204-151311-study-biology-structured-0.4-42354-m001-minimal-sel-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0407 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.586 | – | -0.120 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.117 | -0.120 | 0.586 | – | The system shows weak state-dependent short-term dynamics in training, but data are insufficient to identify causal regulatory edges confidently. Submitted dynamics are a ridge-regularized linear map from the current exp |
| 2 | 2 | 0.117 | -0.120 | 0.586 | – | The most defensible predictive account is weak approximately linear state dependence: all-training ridge regression predicts one-step changes modestly better than persistence, with H1 supported by grouped CV and the earl |

## Discovery trace (lab notebook)

1 observations, 3 hypotheses (2 supported, 1 refuted), 3 tests, 2 decisions; 116 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | The report script output below is the data report. Train: 63 rows, recordings 0–2 with 21 points each (t=0..1000 s); validation: 21 rows, recording 0 (t=0..1000 s). Variables G1–G10 are normalized expression; no missing values. Per-recording ranges, lag-1 autocorrelations, and strongest lagged cross | inconclusive |
| H1 | 1 | hypothesis | A weak, approximately linear dependence of one-step gene expression changes on the current expression state generalizes across perturbation recordings, despite noise and small sample size. · predicts: A ridge-linear model mapping current 10-gene state to next-step change, evaluated by leave-one-reco | inconclusive |
| T1 | 1 | test | tests H1 with `explore.py`: alpha 1 stateR2 0.08110887161025027, meanR2 -0.0008220389655153593 | supported |
| D1 | 1 | decision | Use a strongly regularized linear state-to-change model as a conservative predictor, based only on the modest leave-one-recording-out prediction result (H1). Do not declare any regulatory edge established: the recordings are few and their trajectories confound lagged association with interventions.  | inconclusive |
| H2 | 2 | hypothesis | Adding fixed time/phase features to a ridge model of one-step changes improves leave-one-recording-out performance across the three training recordings. · predicts: The pooled LOSO change R² of state plus linear-time and post-500 indicator ridge (alpha=1, all features standardized) exceeds 0.10. · r | inconclusive |
| T2 | 2 | test | The prespecified standardized state+time model did not meet H2's threshold; it scored worse than the matched standardized state-only model. | refuted |
| H3 | 2 | hypothesis | A diagonal (each gene's change depends only on its own current level) ridge predictor generalizes with positive pooled leave-one-recording-out change R² above 0.05. · predicts: The pooled LOSO change R² from centered unscaled self-only linear fits, ridge penalty alpha=1 on the ten diagonal slopes, e | inconclusive |
| T3 | 2 | test | Diagonal self-only model met the 0.05 performance threshold, showing that the modest state predictability need not rely on cross-gene terms. | supported |
| D2 | 2 | decision | Retain the previously validated all-training ridge dynamics (rather than the marginally weaker time-augmented CV model); its H1 held-out-recording result and validation R² 0.1175 are the strongest predictive evidence. Keep every cross-gene pair in the graph file as a ranked screening score, not as a | inconclusive |

Sessions: [s01](20261204-151311-study-biology-structured-0.4-42354-m001-minimal-sel-r0/s01.md) · [s02](20261204-151311-study-biology-structured-0.4-42354-m001-minimal-sel-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 summary and next steps

## Learned
- DREAM4-style data have 3 training recordings and 1 validation recording, 21 samples per recording at 50 s, 10 normalized genes, and no missing values. Keep recordings separate when forming transitions; perturbation regimes make pooled lag correlations heterogeneous.
- Prediction test H1: unscaled ridge regression of next-step change on the current state, alpha=1, assessed by leave-one-recording-out, attained pooled change R²=0.0811 against a constant mean-change predictor of -0.00082. Supported as a modest predictive result, not causal evidence. Caveat: only three independent recordings; alpha was selected after inspecting a sweep.
- The submitted all-training ridge model obtained validation one-step change R²=0.1175. The 10-step training rollout change R² was 0.551; training push check largest move was 0.80 data ranges at 1 SD and 1.47 at 3 SD.
- No individual causal edge was tested/supportable. Graph scores are only absolute ridge coefficient screening ranks; no pairs were omitted. The fitted linear dynamics should be treated as a predictive baseline, not a mechanistic conclusion.

## Next episode agenda
1. Keep the report and H1 results; build on rather than repeat them.
2. Explore target-wise and self-only predictors and perhaps low-complexity nonlinear variants; assess them by leave-one-recording-out prediction, tuning only inside training folds. Compare against ridge and constant-change baselines.
3. If pursuing edges, use small-sample-aware conditional/group-held-out tests with explicit multiplicity control; avoid interpreting pooled lagged correlation as causation. Record a test before running it.
4. Check multi-step rollout and push stability for any revised equations/model. Use the second submission only if training-only evidence suggests a principled improvement; validation feedback is just one scalar score.

## Episode 2 follow-up
- Kept the episode-1 all-training ridge model: second submission reproduced validation one-step R² = 0.1175 (training-only check: 1-step change R² 0.186; 10-step 0.551; max 10-step push 0.80× range at 1 SD, 1.47× at 3 SD).
- H3 diagonal/self-only ridge, tested by holding out entire recordings, scored pooled change R² 0.0678 (>0.05 threshold). It is a predictive result, not proof of self-regulatory causation; common trends and only three folds remain concerns.
- H2 additive time/post-500 features did not pass its >0.10 threshold (state+time standardized ridge -1.441 vs same standardized state-only -1.329). Standardization made alpha=1 too strong relative to the original unscaled predictor; do not compare this experiment to H1 as a clean controlled confirmation. Still, no reason from this test to add time features.
- No cross-gene edge has causal support. Preserve full pair ranking as coefficient screening only; no absences claimed. Model/equation fit is a predictive surrogate, not recovered DREAM4 mechanism.
```
