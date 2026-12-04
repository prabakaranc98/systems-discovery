# Study: biology · `20261204-131759-study-biology-structured-41517-c001-five-systems-r0`

Experiment E007 · harness agent-study 0.3 · model `gpt-6-luna` · 2 episodes · $0.0545 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.627 | – | 0.080 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.112 | 0.019 | 0.627 | – | A sparse nonlinear response model predicts each gene's next-step change from its own cubic state-response and a few selected cross-gene predictors. The five cross-predictors improve whole-recording held-out training perf |
| 2 (chosen) | 1 | 0.126 | 0.080 | 0.627 | – | A sparse nonlinear response model predicts each gene's next-step change from its own cubic state-response and a few selected cross-gene predictors. The five cross-predictors improve whole-recording held-out training perf |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (3 supported, 1 refuted), 4 tests, 3 decisions; 139 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | First data report generated from the CSVs, by recording and without cross-recording differences. Expression units are normalized/dimensionless; t is seconds, sampled every 50 s. No missing values. Autocorrelation and lagged-correlation values are printed by the report script. | inconclusive |
| H1 | 1 | hypothesis | A target-wise cubic increment model with self terms plus the five playbook-selected cross predictors (G7→G3, G1→G4, G2→G4, G1→G5, G9→G10) generalizes across recordings better than a self-only cubic model; this is a predictive claim, not proof of direct regulation. · predicts: The mean leave-one-reco | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: fold_self_cross [(0.14553569867089125, 0.17784619823136832), (0.1050632022684641, 0.13479871064468868), (0.10930241971856627, 0.15307346216252488)]
mean_delta 0.03527235012688675 | supported |
| D1 | 1 | decision | Use the sparse target-wise cubic model selected in the playbook: whole-recording LOO supports its predictive benefit over self-only cubic, and the playbook reports a stronger validation baseline (R² 0.1264) than alternatives. Treat its cross-predictors as low-confidence predictive dependencies, not  | inconclusive |
| H2 | 1 | hypothesis | For the selected cubic feature library, ridge regression with the constant included and penalized (alpha=1, no separate unpenalized intercept) predicts held-out recordings better than the fit-intercept implementation used in the first submission. · predicts: Mean leave-one-recording-out per-gene cen | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: fold_fitintercept_penalized_constant [[0.17784619823136832, 0.16512783049628663], [0.13479871064468868, 0.12669677544565455], [0.15307346216252488, 0.14944559972376595]]
mean_delta -0.008149388457624918 | refuted |
| D2 | 1 | decision | The first submission scored 0.1119, below the playbook's known 0.1264 candidate. The exact raw-feature ridge variant corresponding to that playbook model uses a penalized constant rather than an unpenalized intercept; its grouped LOO scores reproduce the documented [0.1651, 0.1267, 0.1494], although | inconclusive |
| O2 | 2 | observation | Data report on raw CSVs, calculating lagged associations only within recordings. Train: 3 groups of 21; validation: 1 group of 21; every within-recording step is 50 seconds and there are no missing entries. Units are normalized expression levels (dimensionless), t in seconds. The report includes per | inconclusive |
| H3 | 2 | hypothesis | A prespecified restricted cubic increment predictor using self terms and candidate cross-gene terms G7→G3, G1/G2→G4, G1→G5, and G9→G10 predicts held-out recordings better than a self-only cubic model. This is predictive, not a causal-edge claim. · predicts: The mean recording-wise leave-one-recordin | inconclusive |
| T3 | 2 | test | tests H3 with `test_h1.py`: fold_self_cross [(0.14553569867089125, 0.17784619823136832), (0.1050632022684641, 0.13479871064468868), (0.10930241971856627, 0.15307346216252488)]; mean_delta 0.03527235012688675 | supported |
| H4 | 2 | hypothesis | Among the five candidate cross-predictors, dropping G2 from the G4 increment equation will not materially harm held-recording predictive performance relative to the complete candidate model. · predicts: The mean LOO centered change R² difference (four-term model minus five-term model) will be greate | inconclusive |
| T4 | 2 | test | tests H4 with `test_drop.py`: full_folds [0.16512783049628663, 0.12669677544565455, 0.14944559972376595]; drop_G2_to_G4_folds [0.16452768570443063, 0.1262135519514516, 0.14771916364084356]; delta_drop_minus_full -0.0009366014563270686 | supported |
| D3 | 2 | decision | Use the restricted cubic change model, since grouped LOO supports its predictive gain over self-only (H3). Omit G2→G4 from the submitted graph/model: the ablation changed mean LOO R² by only -0.00094 (H4), providing no practical benefit for retaining that extra predictor. Retain the remaining cross  | inconclusive |

Sessions: [s01](20261204-131759-study-biology-structured-41517-c001-five-systems-r0/s01.md) · [s02](20261204-131759-study-biology-structured-41517-c001-five-systems-r0/s02.md)

## The agent's notes at the end

```
# Notes

## Episode 2 findings (second/last episode)
- Re-ran an explicit within-recording data report: three training trajectories, one validation trajectory, 21 points each, 50 s spacing, no missing expression values. Lagged correlations are broad and heterogeneous; they are not causal evidence, particularly because intervention identity/phase are unobserved by `predict(X)`.
- Tested the existing sparse cubic candidate against self-only cubic with grouped LOO (script `test_h1.py`). Fold self/cross means: (0.1455, 0.1778), (0.1051, 0.1348), (0.1093, 0.1531); average incremental R²=0.03527. This supports the restricted model's predictive utility, not the literal causality of its inputs. Only 3 folds, and the terms were selected using the same recordings.
- Ablation `test_drop.py` removed G2 from the G4 equation while keeping the same fit setup. Full mean LOO=0.14709; drop-G2→G4 mean=0.14615; delta=-0.00094. All folds were slightly worse but practically tied. The model/graph now exclude G2→G4 as an unnecessary weak predictive term; coefficients were refit by `build_drop.py`.
- Graph remains deliberately tentative: four low-score candidate predictive links (G7→G3, G1→G4, G1→G5, G9→G10). These are not established causal regulatory edges. Self-cubic increment dynamics remain the best supported coarse model. No new submission validation feedback was received in this episode; the previously reported full five-term model scored 0.1264.
- Next run, if any: first compare this four-term refit against the known five-term 0.1264 candidate, then consider stopping. Obtain more independent perturbation trajectories/intervention labels before attempting confident DREAM4 topology recovery. Avoid random transition splits and large model searches.
```
