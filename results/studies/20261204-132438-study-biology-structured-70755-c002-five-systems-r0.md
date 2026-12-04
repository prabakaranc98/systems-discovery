# Study: biology · `20261204-132438-study-biology-structured-70755-c002-five-systems-r0`

Experiment E007 · harness agent-study 0.3.1 · model `gpt-6-luna` · 2 episodes · $0.0517 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.633 | – | 0.041 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.114 | 0.019 | 0.633 | – | Each gene's coarse one-step change is modeled as a regularized cubic function of its own current expression, with four weakly supported cross predictors (G7→G3, G1→G4, G1→G5, G9→G10). The predictors improve recording-hel |
| 2 (chosen) | 2 | 0.115 | 0.041 | 0.633 | – | A parsimonious state-to-change model uses cubic self-state terms for each gene and four weakly supported cross-predictors (G7→G3, G1→G4, G1→G5, G9→G10). These predictors improve grouped held-out recording prediction but  |

## Discovery trace (lab notebook)

2 observations, 5 hypotheses (5 supported), 5 tests, 3 decisions; 133 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 separate 21-point recordings (60 within-recording transitions), validation 1×21. All 10 normalized-expression variables are complete; train ranges span roughly G1 0.065–0.829, G2 0.00002–0.189, ..., G10 0.572–0.922. Time is 0–1000 in 50 s steps. Lag-1 autocorrelation varies strongly by g | inconclusive |
| H1 | 1 | hypothesis | Adding the four retained cross-gene predictors (G7→G3, G1→G4, G1→G5, G9→G10) to self-only cubic state features improves prediction of one-step expression changes across unseen recordings; this is predictive evidence, not proof of direct regulation. · predicts: Mean grouped leave-one-recording-out ce | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: self-only fold R² [0.145536, 0.105063, 0.109302]; cross-model fold R² [0.177345, 0.134361, 0.151271]; mean gain 0.034359. | supported |
| H2 | 1 | hypothesis | Self-only cubic features capture nonlinear one-step change dependence beyond a linear autoregressive response for these trajectories. · predicts: Grouped leave-one-recording-out mean per-gene centered-change R² for self cubic features exceeds the self-linear model by more than 0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: linear self-only fold R² [0.078108, 0.062118, 0.068223]; cubic self-only fold R² [0.145536, 0.105063, 0.109302]; mean gain 0.050484. | supported |
| D1 | 1 | decision | Use grouped-LOO-supported self-cubic dynamics plus the four cross-gene terms that improved every recording fold. Keep graph scores weak because the tests concern prediction only and intervention/shared-response confounding is unresolved. Coefficients are refit by ridge (alpha=1) on all 60 within-rec | inconclusive |
| H3 | 1 | hypothesis | G2's state adds useful incremental predictive information for G4 changes beyond G4 self-cubic and G1 terms. · predicts: Adding G2 as a predictor for G4 increases grouped leave-one-recording-out G4 centered-change R² by more than 0.005. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: G4 grouped fold R² gains from adding G2 were [0.005011, 0.004373, 0.018020], mean 0.0091345. | supported |
| D2 | 1 | decision | Revise the first submission by adding G2 as a G4 predictor: H3 shows a consistent positive target-specific grouped-LOO gain above its preregistered threshold, and the earlier playbook reports the five-term candidate had validation R² 0.1264. Retain low graph confidence because predictive gain is not | inconclusive |
| O2 | 2 | observation | Report confirms train has 3 separate recordings ×21 samples and validation 1×21, all 10 normalized dimensionless expression variables complete, t=0..1000 s in 50 s steps. Ranges vary markedly by recording; lag-1 autocorrelation and cross-lag correlations are heterogeneous (including major cross corr | inconclusive |
| H4 | 2 | hypothesis | Self-cubic change models with four cross-gene features (G7→G3, G1→G4, G1→G5, G9→G10) have greater grouped leave-one-recording-out predictive skill than self-only cubic models; this is predictive evidence, not proof of direct regulation. · predicts: The average held-out-recording mean per-gene center | inconclusive |
| T4 | 2 | test | tests H4 with `test_h1.py`: self_only_folds [0.145536, 0.105063, 0.109302]; cross_model_folds [0.177345, 0.134361, 0.151271]; mean_gain 0.034358900311017807 | supported |
| H5 | 2 | hypothesis | Adding G2 as a predictor of G4's change, beyond G4 cubic and G1 linear features, improves held-out-recording prediction for G4. · predicts: Mean target-specific grouped-LOO R² gain for G4 exceeds 0.005, with positive gain in each fold. | inconclusive |
| T5 | 2 | test | tests H5 with `test_h3.py`: fold_gains [0.005011, 0.004373, 0.01802]; mean_gain 0.00913449815868709 | supported |
| D3 | 2 | decision | For the final candidate, use the four cross predictors supported in grouped LOO (G7→G3, G1→G4, G1→G5, G9→G10), omit G2→G4 despite its small target-specific CV gain because including it slightly reduced validation average gene R² here, and keep the self-cubic ridge formulation. A ridge penalty of 1.5 | inconclusive |

Sessions: [s01](20261204-132438-study-biology-structured-70755-c002-five-systems-r0/s01.md) · [s02](20261204-132438-study-biology-structured-70755-c002-five-systems-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 findings

- Data report (`report.py`): train is 3 independent recordings ×21 points / 60 within-recording transitions; validation is 1×21. No missing values. Expression values are normalized dimensionless, t in seconds at 50 s spacing. Lag-1 correlations vary widely by gene and recording; pooled lag correlations are strongly vulnerable to shared perturbation trajectories.
- H1 (`test_h1.py`): fixed four cross-predictor model (G7→G3, G1→G4, G1→G5, G9→G10) improved mean grouped-LOO per-gene change R² by 0.03436 over self-only cubic; gains in all three folds. This is predictive association, not causal evidence.
- H2 (`test_h2.py`): self cubic improved mean grouped-LOO R² by 0.05048 over self-linear; gains in all folds. Cubics are coarse predictive terms, not literal gene-regulatory ODE mechanisms.
- First submission (four cross predictors) scored validation one-step R²=0.1136. A five-term candidate including G2→G4 was prepared but not submitted in this episode.
- H3 (`test_h3.py`): adding G2 to G4's own cubic + G1 model improved G4 grouped-LOO R² by 0.00913 on average; fold gains [0.00501,0.00437,0.01802]. Supports predictive usefulness for G4, not a direct regulatory edge.
- Current workspace `graph.json`, `equations.json`, `model.py` were updated to five predictors (G7→G3, G1/G2→G4, G1→G5, G9→G10), ridge alpha 1, coefficients refit on all 60 transitions. Equations are per-second rates (fitted step change divided by 50). Graph edge scores are deliberately low (0.2).
- Supported notebook hypotheses: H1, H2, H3. First submission only cited H1/H2. The updated five-term model is unsubmitted; only one submission was used.

## Next run

1. Submit the current five-term model early and compare the validation score with four-term R²=0.1136; don't spend many tests tuning to the one validation recording.
2. If allowed, test incremental value of candidate links in grouped recording holdout, with preregistered thresholds and all-fold results. Distinguish predictive edge utility from causal topology.
3. Preserve recording grouping, no cross-recording differences. Explore robust scaling / shrinkage and phase/recording-aware features cautiously (predict() receives only X, no t or recording identity).
4. Seek independent interventions with target metadata before promoting graph edges. These recordings are too few and perturbation confounding is severe.
```
