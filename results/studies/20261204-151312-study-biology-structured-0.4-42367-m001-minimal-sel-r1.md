# Study: biology · `20261204-151312-study-biology-structured-0.4-42367-m001-minimal-sel-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0414 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1987156, Requested 13618. Please try again in 24ms. Visit 

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.546 | – | -3.860 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | -2.717 | -3.860 | 0.546 | – | The observed system has strong intervention-related transients, while state-only ridge dynamics provide only a tiny pooled leave-one-recording-out gain and are unstable in rollout checks. The submitted equations are a he |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (4 supported), 4 tests, 1 decisions; 127 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 separate recordings, each 21 samples from t=0 to 1000 at 50-unit intervals; validation has 1 recording with same design. Ten normalized-expression variables, complete/no missing values. Within-series lag-1 correlations vary substantially by variable and recording; screening correlations  | inconclusive |
| H1 | 1 | hypothesis | A strongly shrunken linear state-to-change model captures a small amount of dynamics that generalizes across these recordings better than persistence. · predicts: Leave-one-recording-out pooled change R² for ridge regression of next-step changes on current genes (alpha=100 after feature standardizat | inconclusive |
| T1 | 1 | test | tests H1 with `test_loso.py`: pooled_change_R2=0.01574819786284265; SSE=5.290032020811224; SST=5.37467344161799 | supported |
| H2 | 1 | hypothesis | The perturbation onset and removal intervals have substantially larger changes than ordinary within-phase intervals in training, consistent with unobserved intervention inputs being a major source of observed dynamics. · predicts: Mean Euclidean norm of changes at t=0 and t=500 divided by mean norm  | inconclusive |
| T2 | 1 | test | tests H2 with `test_events.py`: event_mean_norm=0.510551381321359; other_mean_norm=0.25466334686942865; ratio=2.0048090453438108 | supported |
| H3 | 2 | hypothesis | A self-state-only linear change model is more transferable across the three recordings than the full 10-gene state model, because the short trajectories and recording-specific perturbations make cross-gene coefficients overfit. · predicts: In leave-one-recording-out evaluation, the best self-only ri | inconclusive |
| T3 | 2 | test | tests H3 with `test_self.py`: full_macro=0.014125040289998414; self_macro=0.07471583955897776; difference=0.060590799268979346 | supported |
| H4 | 2 | hypothesis | The self-only shrinkage model has a repeatable positive cross-recording predictive gain over persistence, not just a pooled artifact. · predicts: At alpha=100, its leave-one-recording-out macro change R² exceeds 0.05 and every fold has positive macro change R². · refines H3 | inconclusive |
| T4 | 2 | test | tests H4 with `test_self_folds.py`: fold_scores=[0.09546140608129629, 0.08334284811746573, 0.05856812076663372]; mean_macro=0.07912412498846524; minimum_fold=0.05856812076663372 | supported |
| D1 | 2 | decision | The earlier full-state ridge submission was badly worse than persistence. Whole-recording holdouts now favor a diagonal self-state ridge and it scores positively in every fold, so I will replace the cross-gene model with the simpler diagonal model. The evidence is predictive only; retain every graph | inconclusive |

Sessions: [s01](20261204-151312-study-biology-structured-0.4-42367-m001-minimal-sel-r1/s01.md) · [s02](20261204-151312-study-biology-structured-0.4-42367-m001-minimal-sel-r1/s02.md)

## The agent's notes at the end

```
Episode 1 findings (DREAM4 10-gene time series)

- Data: 3 training recordings and 1 validation recording, 21 samples each, 50-unit spacing, no missing values. Only 60 train transitions, with perturbation onset and removal causing strong transients.
- Evidence: the mean Euclidean change norm at 0→50 and 500→550 was 0.511 versus 0.255 at other intervals (ratio 2.005; H2 supported). These observed boundary events plausibly include exogenous inputs not represented in state-only models.
- State-only standardized linear ridge (alpha 100) achieved pooled leave-one-recording-out change R² 0.0157, only a tiny gain over persistence (H1 supported under its weak criterion). This was not convincing gene-level causal evidence.
- The fitted shrinkage model was unstable/poor in truth-free checks: rollout change R² -1.356 at one step, -13.518 at ten; push tests moved as far as 3.19 data ranges. Submitted validation one-step R² was -2.7175, worse than the stated VAR(1) reference -1.8144 and persistence 0. The model clearly did not generalize. Graph scores came from ridge coefficient magnitudes, not validated causal edges; all are speculative.
- Next episode: first prioritize a reliable prediction baseline and validation score. Compare strict persistence, heavily shrunken/target-wise models, and a phase-aware or bounded model if its inputs permit; avoid interpreting the time-locked perturbation response as gene-to-gene causation. Check all-variable metrics and rollout stability before submission. With a second submission, try persistence if the first candidate performs badly.
```
