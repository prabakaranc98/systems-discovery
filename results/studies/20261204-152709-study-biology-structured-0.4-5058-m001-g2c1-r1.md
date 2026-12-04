# Study: biology · `20261204-152709-study-biology-structured-0.4-5058-m001-g2c1-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0514 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.545 | – | 0.008 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.011 | 0.008 | 0.545 | – | The available short noisy trajectories do not support a transportable pooled linear model for all genes. A univariate current-G3 to next-change signal modestly improved leave-one-recording-out prediction, but this remain |
| 2 | 2 | 0.011 | 0.008 | 0.545 | – | A modest G3 self-level predictive dependence is the only signal supported across grouped prediction and within-recording sign replication; this does not establish direct causal autoregulation. The pooled own-level dynami |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (1 open, 2 supported, 2 refuted), 4 tests, 1 decisions; 179 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Three training recordings and one validation recording, each 21 samples at 50-unit spacing from t=0 to 1000; 10 normalized genes, no missing values. Expression ranges are approximately 0.002–0.897. Strong lagged correlations vary across recordings, consistent with perturbation-specific trajectories  | inconclusive |
| H1 | 1 | hypothesis | A pooled, regularized linear state-to-change model captures reproducible state-dependent dynamics and predicts next-step changes in an unseen training recording better than persistence. · predicts: Leave-one-recording-out cross-validated R² for changes will exceed 0.05 with ridge regression (fixed a | inconclusive |
| T1 | 1 | test | tests H1 with `cv_dynamics.py`: alpha=10 pooled_LOO_R2 -0.6089592550; SSE=8.6476305767; SST=5.3746734416; persistence_R2=0; per-gene R²: G1 -0.1714, G2 0.0350, G3 0.0743, G4 0.0038, G5 -0.0525, G6 -3.4333, G7 -0.9917, G8 -1.8492, G9 0.1041, G10 0.1647 | refuted |
| H2 | 1 | hypothesis | Each gene's own current level provides a robust univariate mean-reversion signal for its next change that generalizes across recordings, even if cross-gene pooled coefficients do not. · predicts: A leave-one-recording-out model using each gene's own level only (separate affine regression per target, | inconclusive |
| H3 | 1 | hypothesis | G3 exhibits a modest, transportable self-level dependence: its current expression predicts its own next-step change beyond persistence across the three training recordings. · predicts: The G3-only affine delta-on-current-G3 model, trained on two recordings and evaluated on the third in turn, will yi | inconclusive |
| T2 | 1 | test | tests H3 with `test_g3.py`: G3_LOO_R2=0.0964653657; SSE=0.4509251123; SST=0.4990678777. Held-out fold slopes for standardized G3 were -0.041292, -0.059631, -0.034097. | supported |
| H4 | 2 | hypothesis | Across genes as a pooled prediction task, each gene's own current expression provides a robust univariate mean-reversion signal for its next change that generalizes across recordings better than persistence. · predicts: The pooled leave-one-recording-out R² of ridge-shrunk, own-level-only affine cha | inconclusive |
| T3 | 2 | test | The pooled own-level affine prediction failed the preregistered threshold. Some individual held-out gene scores are positive, but this joint statistic cannot license decisions about those edges; per-gene figures are exploratory and multiple comparisons are unadjusted. | refuted |
| H5 | 2 | hypothesis | Within each training recording, G3's current level has a negative linear association with its next-step change, consistent with modest mean-reverting predictive dependence. · predicts: The number of the three recording-specific least-squares G3 slopes that are negative is 3. · refines H3 | inconclusive |
| T4 | 2 | test | All three within-recording least-squares slopes are negative, meeting the preregistered sign-replication criterion. This is useful replication of association across trajectories, but slopes are estimated from just 20 transitions each and are not independent randomized perturbations. | supported |
| D1 | 2 | decision | Keep the existing conservative G3-only equation rather than adding other targets or changing shrinkage: the prior validation result was 0.011 and the training-only check gives 0.013 one-step change R², while 10-step rollout fit falls to -0.188. The same model was resubmitted for the final validation | inconclusive |

Sessions: [s01](20261204-152709-study-biology-structured-0.4-5058-m001-g2c1-r1/s01.md) · [s02](20261204-152709-study-biology-structured-0.4-5058-m001-g2c1-r1/s02.md)

## The agent's notes at the end

```
# Episode 2 notes — DREAM4 10-gene time series

## Data and protocol
- `data/train.csv`: 3 independent recordings × 21 observations (20 transitions each); `data/validation.csv`: 1 recording × 21. Ten normalized expression variables G1–G10, 50 time-unit interval, no missing values (see O1/report.py). Never form differences across recording boundaries.
- Perturbations last through t=500 and are removed thereafter; short recording-specific trajectories and latent perturbation/phase effects make pooled transfer difficult.
- One-step score is R² of predicted changes. Persistence is 0. Linear VAR(1) was a very poor reference (validation -1.814).

## Findings and tests
- H1 refuted: pooled ridge state-to-change model (LOO by recording, alpha=10) R² = -0.60896.
- H4 (episode-2 follow-up of H2) refuted: pooled own-level-only affine change model LOO R² = -0.18951; per-gene figures are exploratory and not evidence for individual causal edges.
- H3 supported as a modest predictive association only: G3-only own-level change predictor had grouped LOO R² = 0.09647. It was selected after exploratory comparisons, so selection bias matters.
- H5 supported as descriptive replication: separate within-recording ΔG3-on-G3 slopes were all negative (count 3/3). This does not establish causality; level-change mathematical coupling/regression to mean, noise, and shared perturbation trajectories remain alternatives.
- The conservative quarter-strength G3-only model submitted in both episodes scored validation one-step R² = 0.0110 (persistence 0; VAR reference -1.8144). No improvement in the second submission.
- `check` on this model: training one-step change R² 0.013; 10-step rollout R² -0.188. Push stability was finite (largest move 0.52 data range at 1 SD and 0.85 at 3 SD); only 2 equation terms.
- Graph ranks all directed gene pairs with the G3 self-pair highest. The other ranks are screening scores, not causal identification; do not interpret untested edges or omitted edges as known absences. No individual non-edge was tested.

## Next investigations
- With just three training trajectories and 60 transitions, treat grouped CV as a rough transport check, not strong causal inference. Use multiple-testing control for any 90-pair screen and do not convert lagged association into direct edges.
- Consider perturbation-aware/phase-aware models only if their added complexity can be validated by holding out whole recordings. Prefer shrinkage and persistence where transfer is not supported.
- Test G3 on a genuinely independent recording or via a method that controls for trajectory phase and measurement-error coupling before asserting a causal self-edge. Compare small shrinkage variants only using training grouped CV and run `check` before submission.
- Current equations and model agree on scaling: equations encode per-time derivative and `model.py` maps one 50-unit step. Keep the interval conversion explicit.
```
