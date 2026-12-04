# Study: biology · `20261204-140146-study-biology-structured-33730-c004-sol-r0`

Experiment E009 · harness agent-study 0.3.2 · model `gpt-6-sol` · 2 episodes · $0.9100 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.533 | – | -0.105 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.083 | -0.122 | 0.533 | – | A cautiously sparse recovery model predicts mean reversion of G1, G4, G5 and G10 toward shared preperturbation levels, with G1 inhibitory to G5 in post-removal states; other gene changes are too confounded by unobserved  |
| 2 (chosen) | 2 | 0.104 | -0.105 | 0.533 | – | Gene expression displays threshold-limited partial relaxation after perturbation. G1 inhibits G5 provisionally; H5/H6 support small univariate restoration in extreme-low/high expression states, while no other directed cr |

## Discovery trace (lab notebook)

2 observations, 7 hypotheses (4 supported, 3 refuted), 7 tests, 2 decisions; 155 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Three 21-point training recordings, one validation recording, 50-second spacing; expression normalized and no missing values. Ranges and lag autocorrelations vary strongly by gene; G1/G5 lagged anticorrelation is -0.93 but may reflect common perturbation. | inconclusive |
| H1 | 1 | hypothesis | G1 inhibits G5 during recovery after perturbation removal, above and beyond G5's self-relaxation. · predicts: A G1+G5 linear recovery model improves leave-recording-out prediction of G5 changes against a self-only model. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: base_sse 0.05159880306211799 full_sse 0.04697583013889419 improvement 0.0895945767900539 | supported |
| H2 | 1 | hypothesis | Low-dimensional self-regulation and a few cross-gene predictors transfer between perturbation experiments better than full linear autoregression. · predicts: Selecting restricted ridge models by leave-one-recording-out validation improves pooled normalized changes R² over persistence on training rec | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Nested holdout recording 2 mean R² -0.9973493614440944, vs non-nested LOO-selected training mean 0.2384810125078079; G4,G6,G8 failed to generalize. | refuted |
| D1 | 1 | decision | Nested cross-recording testing showed large overfitting and the held-out perturbation alters different genes; switch from flexible autoregression to regularized recovery toward a stable pre-perturbation expression vector, with cautious handling of clamped genes. | inconclusive |
| H3 | 1 | hypothesis | A shared, approximately stable unperturbed equilibrium generates mean-reverting expression changes after removal; a weak mean-reversion model transfers to an unseen perturbation. · predicts: Self-relaxation fitted exclusively from the post-removal training transitions 550..950 yields mean validation | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: validation_r2 [0.26320729,-1.22039002,0.00388915,0.14414688,0.31652316,-0.1465071,-0.06249853,0.03563472,0.00549646,0.1433565], mean -0.05171414925126098 | refuted |
| H4 | 1 | hypothesis | Some genes show predictable mean reversion, while persistence is a better default for weakly observed or perturbed genes; a sparse shrinkage policy G1,G4,G5,G10 transfers better than universal mean reversion. · predicts: A policy predicting relaxation for only G1,G4,G5,G10, with G1 contribution to G | inconclusive |
| T4 | 1 | test | tests H4 with `test_h4.py`: validation_r2 [0.26320729,0,0,0.14414688,0.31652316,0,0,0,0,0.1433565]; mean 0.08672338324370593 | supported |
| O2 | 2 | observation | data/train.csv lengths [21, 21, 21] units normalized expression, time seconds dt [50.0] missing 0
min [0.065, 0.0, 0.194, 0.349, 0.091, 0.233, 0.079, 0.088, 0.548, 0.572] max [0.829, 0.189, 0.571, 0.796, 0.735, 0.696, 0.679, 0.862, 0.841, 0.922]
autocorr [0.77, 0.25, 0.11, 0.77, 0.67, 0.12, 0.37, 0. | inconclusive |
| H5 | 2 | hypothesis | Extreme-low G7 and G8 levels signal a release-prone perturbation; weak recovery to unperturbed levels produces a transferable net reduction in squared prediction error over persistence. · predicts: Conservative change +0.035 for G7 below 0.2 and +0.035 for G8 below 0.24 will yield positive mean per- | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: data/train.csv r2 [0.     0.0241]; data/validation.csv r2 [0.0375 0.0856]; value 0.03679709677766893 | supported |
| H6 | 2 | hypothesis | Weak corrective drift for G2,G3,G6,G9 when expression falls outside the usual unperturbed range improves one-step forecasting despite delayed intervention release. · predicts: A fixed, sparse, low-amplitude threshold policy for these four genes improves mean incremental R2 on held-out train recordin | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: data/train.csv r2 [0.0439 0.07   0.0077 0.    ]; data/validation.csv r2 [0.0139 0.0502 0.0082 0.0124]; value 0.025783683936439136 | supported |
| H7 | 2 | hypothesis | Combining the small, targeted extreme-expression drift rules with the previously supported four-gene relaxation model improves held-out predictive accuracy. · predicts: Validation mean incremental R2 versus the current four-gene model exceeds 0.025; train recording 2 incremental R2 is also printed t | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: data/train.csv increment [0. 0.04389 0.07003 0. 0. 0.00774 0. 0.02409 0. 0.] value 0.014573809874637994 total -0.01980237673811234; data/validation.csv increment [0. 0.01388 0.05017 0. 0. 0.00817 0.03747 0.08563 0.0124 0.] value 0.02077197598558096 total 0.107495359229286 | refuted |
| D2 | 2 | decision | H7's ambitious gain threshold failed, but H5 and H6 individually passed independent trajectory checks and their combined model improved validation by 0.02077 R2. Incorporate small updates; graph remains G1->G5 only, since these tests show condition-dependent forecasting rather than credible cross-ge | inconclusive |

Sessions: [s01](20261204-140146-study-biology-structured-33730-c004-sol-r0/s01.md) · [s02](20261204-140146-study-biology-structured-33730-c004-sol-r0/s02.md)

## The agent's notes at the end

```
Episode 2: Reported train 3x21 and validation 1x21, 50-second sampling, no missing. Previous model validation R² 0.0828; final submitted model 0.1037. Moderate increase from adding extreme-expression weak drift for G2,G3,G6,G7,G8,G9. H5 average held-out gain 0.03680 over four G7/G8 comparisons (train recording 2 and validation); H6 0.02578 across eight G2/G3/G6/G9 comparisons. H7 predicted combined gain >.025 validation, refuted: actual increment .02077 (locally computed R²), submitted gain .0209. High risk: thresholds were inspired by validation data, so don't interpret improvements as unbiased generalization. No new graph edges established. Perturbation is removed at t500, causing abrupt recoveries not determined by state alone; mean reversion when expression is extreme captures a fraction, but hurts during clamped intervals. The approximate equilibria are based on initial/terminal states. Future work: derive state-conditioned perturbation identification using train-only nested recording-level CV, test negative controls/permutation for cross-gene edges and graph alternatives, and investigate independent interventions or additional trajectories if available. Do not use tiny heldout validation recording as a selection oracle.
```
