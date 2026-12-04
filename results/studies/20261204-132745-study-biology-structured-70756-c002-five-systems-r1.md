# Study: biology · `20261204-132745-study-biology-structured-70756-c002-five-systems-r1`

Experiment E007 · harness agent-study 0.3.1 · model `gpt-6-luna` · 2 episodes · $0.0524 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.633 | – | 0.019 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.055 | 0.007 | 0.500 | – | The validated predictive signal is primarily gene-specific nonlinear self-state dependence in one-step increments; with only three short trajectories and unknown perturbation identities, no directed cross-gene edges are  |
| 2 (chosen) | 2 | 0.114 | 0.019 | 0.633 | – | A gene-wise nonlinear mean-reverting baseline combined with a small set of source-level predictors improves held-out prediction across recordings. The selected cross predictors are plausible predictive dependencies, but  |
| 3 | 2 | 0.112 | 0.019 | 0.628 | – | A self-cubic increment predictor with the five preselected cross-level terms improves grouped out-of-recording prediction; the terms are candidate predictive dependencies, not established direct regulation. The G2→G4 con |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (2 supported, 2 refuted), 4 tests, 3 decisions; 130 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Report: train has 3 recordings of 21 samples (60 within-record transitions), validation 1 recording of 21 (20 transitions), t=0..1000 at 50 s; 10 normalized dimensionless genes, no missing values. Reported per-record ranges, lag-1 autocorrelations, and x_i(t) versus next-step change correlations; th | inconclusive |
| H1 | 1 | hypothesis | A compact nonlinear increment model with self-state terms and candidate cross-gene predictors G7→G3, G1→G4, G1→G5, G9→G10 has better grouped out-of-recording prediction than self-only dynamics; this is predictive evidence, not proof of direct regulation. · predicts: Grouped leave-one-recording-out m | inconclusive |
| T1 | 1 | test | tests H1 with `test_candidate.py`: fold_self_cross [[0.08334949971791733, 0.05522856834869215], [0.09323640514786748, 0.046701738076034026], [0.04675107460843497, 0.052292416254305994]] mean_gain -0.023038085598395864 | refuted |
| H2 | 1 | hypothesis | Gene-specific nonlinear mean-reverting dynamics contain a modest but reproducible one-step predictive signal beyond persistence across recordings. · predicts: A ridge model using only each gene's own current level, square and cube will reduce held-out squared increment error by more than 2% relative | inconclusive |
| T2 | 1 | test | tests H2 with `test_self.py`: fold_skill [0.1469372993557136, 0.1068029549619192, 0.11044795715295516] mean_skill 0.121396070490196 | supported |
| D1 | 1 | decision | The additive candidate cross-gene level predictors failed the preregistered grouped-LOO comparison, while gene-specific self-cubic predictors beat zero-change in all three folds. Given only three recordings and confounding from unknown perturbations, I will avoid presenting the candidate edges as ca | inconclusive |
| H3 | 2 | hypothesis | Adding the five preselected cross-gene level predictors G7→G3, G1→G4, G2→G4, G1→G5, and G9→G10 to per-gene self-cubic increment models improves out-of-recording prediction; any gain is predictive rather than direct causal proof. · predicts: The mean grouped-LOO per-gene centered-change R² gain of th | inconclusive |
| T3 | 2 | test | tests H3 with `test_five.py`: fold_self_five [[0.14729670738719347, 0.1795534777007665], [0.10691439558038388, 0.13661142276879587], [0.11086938122484584, 0.1545262714669902]] mean_gain 0.035203562581376455 | supported |
| H4 | 2 | hypothesis | The extra G2→G4 level predictor contributes a practically meaningful out-of-recording predictive gain beyond the other four cross terms. · predicts: Adding G2 to the G4 regression increases grouped-LOO centered-change R² by more than 0.005 relative to the four-cross-term model. | inconclusive |
| T4 | 2 | test | tests H4 with `test_g2.py`: fold_four_five [[0.17905734951878052, 0.1795534777007665], [0.13617465485102506, 0.13661142276879587], [0.15273245642184347, 0.1545262714669902]] mean_gain_g2 0.0009089037149678328 | refuted |
| D2 | 2 | decision | Use the sparse self-cubic increment model plus the four cross predictors that survived the grouped-LOO candidate comparison, excluding G2→G4 because its additional held-out gain was below the preregistered practical threshold. Treat the four cross links as weak predictive candidate edges rather than | inconclusive |
| D3 | 2 | decision | The four-cross model submitted first scored 0.1136 on validation, better than the earlier self-only submission but below the prior-run five-cross candidate's recorded 0.1264. The grouped-LOO ablation suggests G2→G4 adds only a small, non-material gain, not a harmful one; with the final submission av | inconclusive |

Sessions: [s01](20261204-132745-study-biology-structured-70756-c002-five-systems-r1/s01.md) · [s02](20261204-132745-study-biology-structured-70756-c002-five-systems-r1/s02.md)

## The agent's notes at the end

```
# Notes

## Episode 1 findings (this run)
- Data report (`report.py`): 3 training recordings ×21 samples, 1 validation recording ×21; no missing values; normalized dimensionless expression, dt=50. There are just 60 training transitions and 20 validation transitions. Lagged correlations vary strongly by recording and include many large cross-correlations, so they are not causal evidence.
- Tested H1 additive candidate edge predictors using a feature design containing all genes' own x, x², x³ in every target regression, plus source levels on four proposed edges. This DID NOT beat the baseline design in grouped LOO: mean change in centered-change R² = -0.0230 (folds [0.0833→0.0552, 0.0932→0.0467, 0.0468→0.0523]). Refuted as specified; also note the comparator was multigene, not a true univariate self-only baseline, so this is not a valid test of the known sparse candidate described in the playbook.
- Tested proper gene-wise self-cubic increment model: each delta(Gi) fit from current Gi, Gi², Gi³, ridge alpha=1; grouped LOO skill vs zero increment in uncentered change MSE: [0.1469,0.1068,0.1104], mean 0.1214. Supported H2 (predictive, not mechanistic). Fitted on all training data and submitted self-only model, validation one-step change R²=0.0547.
- First submission files were self-only cubic equations, empty graph, model.py predicts X plus fitted increments. They represented the cautious strategy based on available tests. A later build_cross.py rewrote files with additive candidate sources G7→G3, G1→G4, G1→G5, G9→G10 after the submission, but this version was NOT tested or submitted; do not treat it as validated evidence. (It is at most a possible next experiment.)
- Key correction for next run: compare actual univariate-self baseline to carefully specified sparse candidate; do not use a multigene-polynomial baseline and call it self-only. Use preregistered grouped LOO, evaluate per gene/fold, and avoid concluding causal edges from prediction alone.
```
