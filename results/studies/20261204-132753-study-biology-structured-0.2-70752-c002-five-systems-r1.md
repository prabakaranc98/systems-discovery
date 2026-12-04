# Study: biology · `20261204-132753-study-biology-structured-0.2-70752-c002-five-systems-r1`

Experiment E007 · harness agent-study 0.2.1 · model `gpt-6-luna` · 2 episodes · $0.0448 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.633 | – | 0.080 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.128 | 0.080 | 0.633 | – | The system is represented predictively by a target-wise cubic self-response model with four sparse cross-gene predictors: G7→G3, G1→G4, G1→G5, and G9→G10. Dynamics are fitted as ridge-regularized increments per 50-unit s |
| 2 | 2 | 0.080 | 0.014 | 0.633 | – | A per-target self-cubic expression response with four sparse raw-state cross predictors (G7→G3, G1→G4, G1→G5, G9→G10), fitted to within-recording changes with ridge penalty 0.3, is a modest predictive one-step model. The |
| 3 | 2 | 0.128 | 0.080 | 0.633 | – | A per-target self-cubic expression response with four sparse raw-state cross predictors (G7→G3, G1→G4, G1→G5, G9→G10), fitted to within-recording changes with ridge penalty 1, is modestly predictive. The cross-predictors |

## Discovery trace (lab notebook)

4 observations, 5 hypotheses (1 open, 3 supported, 1 inconclusive), 4 tests, 3 decisions; 100 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | The supplied data have 3 training recordings of 21 points each (60 within-recording transitions) and one 21-point validation recording. State variables are bounded expression levels in [approximately 0,1], trajectories vary substantially and include coordinated/nonstationary changes. Prior playbook  | inconclusive |
| H1 | 1 | hypothesis | A low-complexity self-only cubic expression response, augmented only by the four supported cross-gene interaction candidates (G7→G3, G1→G4, G1→G5, G9→G10), predicts one-step changes better across unseen recordings than a dense VAR. These cross terms are predictive candidates rather than established  | inconclusive |
| T1 | 1 | test | tests H1 with `test_raw.py`: Grouped LOO centered-change R² (folds holding recordings 0,1,2 out): self-only cubic = [0.13267, 0.10053, 0.10774], mean 0.11365; five raw cross-predictors = [0.16513, 0.12670, 0.14945], mean 0.14709; four after dropping G2→G4 = [0.16453, 0.12621, 0.14772], mean 0.14615. | supported |
| D1 | 1 | decision | Use the four-cross-predictor specification (omit G2→G4). Its grouped LOO performance is effectively unchanged from the five-term model while it removes the weakest/negligible candidate; retain the remaining cross-links only as low-confidence predictive hypotheses. Fit the selected target-wise ridge  | inconclusive |
| O2 | 1 | observation | The submitted four-cross-predictor cubic model achieved validation one-step R²=0.1280, modestly above persistence (0) and close to the playbook's prior five-predictor score (0.1264). This supports some predictive signal but is not evidence that the candidate cross-links are direct regulation. | inconclusive |
| H2 | 1 | hypothesis | The four-predictor model's grouped predictive performance is not an artifact of the exact ridge penalty; alpha near 1 is likely a robust choice among penalties, while much weaker regularization may overfit. · predicts: Grouped leave-one-recording-out mean centered-change R² over alpha={0,0.01,0.1,1, | inconclusive |
| T2 | 1 | test | tests H2 with `test_alpha.py`: Grouped LOO mean R² by alpha: 0 -> -4.4574 (folds 0.3221,-5.7229,-7.9713), 0.01 -> 0.0256 (0.2955,0.0323,-0.2510), 0.1 -> 0.1471 (0.2728,0.1043,0.0640), 1 -> 0.1462 (0.1645,0.1262,0.1477), 10 -> 0.0323 (0.0370,0.0295,0.0303), 100 -> 0.0030. Alpha 0.1 and 1 have essenti | supported |
| D2 | 1 | decision | Keep alpha=1 and the four-predictor model from submission #1. The alpha=0.1 grouped-LOO mean is only 0.0009 higher and is less consistent across folds; changing regularization based on that tiny difference is not justified, especially since the submitted model already reached validation R²=0.1280. D | inconclusive |
| H3 | 1 | hypothesis | The submitted model.py and equations.json encode the same fitted increment coefficients, with equations scaled to derivatives per time unit and model.py applying one 50-unit increment. · predicts: Evaluating model.py produces finite arrays of identical shape to input; coefficients in equations.json  | inconclusive |
| O3 | 2 | observation | Episode 2 workspace retains the previous sparse cubic increment model: target-specific intercept and self-expression powers 1–3, plus four raw-source predictors (G7→G3, G1→G4, G1→G5, G9→G10). It predicts the discrete 50-unit increment in model.py; equations.json divides fitted increments by 50. Prio | inconclusive |
| H4 | 2 | hypothesis | The four sparse raw-source cubic predictor remains a preferable predictive model to its self-only baseline, while modest ridge-penalty changes or removal of unnecessary self-cubic terms may improve robustness across held-out recordings. · predicts: Grouped leave-one-recording-out centered-change R²  | inconclusive |
| T3 | 2 | test | tests H4 with `compare_models.py`: Grouped LOO fold mean centered-change R²: four-source cubic alpha=.3: [0.23838, 0.14181, 0.17387] (mean 0.18469); alpha=1: [0.16453, 0.12621, 0.14772] (mean 0.14615); alpha=3: [0.09064, 0.07283, 0.08032] (mean 0.08126). With alpha=1, quadratic mean 0.12218, linear  | supported |
| D3 | 2 | decision | Grouped validation-by-recording favors the existing four-source cubic model with ridge alpha=0.3 over alpha=1 in every fold, while cubic terms outperform linear/quadratic variants. Choose alpha=0.3 for the next full-data fit; retain the same four candidate cross-predictors and low-confidence graph b | inconclusive |
| O4 | 2 | observation | Submission of the alpha=0.3 full-data four-source cubic fit returned validation one-step R²=0.0804, below the prior alpha=1 fit's recorded validation R²=0.1280 despite alpha=0.3's better grouped LOO scores. This conflict shows the small grouped folds do not predict the single validation recording re | inconclusive |
| H5 | 2 | hypothesis | The known alpha=1 four-source cubic model is the safer final candidate than alpha=0.3 for the validation regime, despite the latter's higher grouped LOO mean. · predicts: The full-data alpha=1 model will reproduce the previously recorded validation score near 0.128 and exceed the alpha=0.3 submissio | inconclusive |
| T4 | 2 | test | tests H5 with `test_consistency.py`: After build.py refit at alpha=1, equations.json coefficients equal model.py increment coefficients divided by 50; test_consistency.py confirms finite prediction with expected shape. Validation comparison remains pending submission. | inconclusive |

Sessions: [s01](20261204-132753-study-biology-structured-0.2-70752-c002-five-systems-r1/s01.md) · [s02](20261204-132753-study-biology-structured-0.2-70752-c002-five-systems-r1/s02.md)

## The agent's notes at the end

```
Episode 1 yielded validation R²=0.1280 from 4 sparse raw cross-predictors plus per-gene self cubic response, ridge alpha=1. Grouped LOO supports predictive utility but not causation. Alpha=0.1 had a tiny mean improvement but worse fold consistency. See appended playbook notes and lab.jsonl scripts/results. Keep candidate cross-links weak.

What worked: target-specific ridge fits trained on within-recording increments, with an intercept and own x/x²/x³ plus four sparse raw source-expression features. Grouped leave-one-recording-out testing showed gains on each held-out recording; alpha=1 generalized more consistently than alpha=0.1. The tested model/equation files are consistent; model predicts one sampled step and equation coefficients are rates (increments / 50).

Cautions/next run: validation R² is only 0.128, and three training recordings make true causal topology unidentifiable. Do not promote these four predictors to high-confidence direct regulation. Try a very small predeclared alpha grid around 0.3–3 and compare grouped folds, or test stable low-order self-only baselines; avoid broad feature searches. If intervention phase/identity can be inferred from recording trajectories, consider phase-aware modeling only with strict grouped validation. Consider using the second submission on an alternative only if grouped CV shows a clear, consistent gain over the four-feature alpha=1 model.
```
