# Study: chain4-hidden · `20261205-214143-study-chain4-hidden-structured-0.4-46366-c011-direct-r0`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0522 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.875 | – | 0.012 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 2 | 0.020 | 0.011 | 0.875 | – | All six observed ordered pairs exhibit repeatable predictive information about smoothed changes in leave-one-recording-out tests (H1–H6), but these tests do not identify direct causality in the presence of possible unobs |
| 2 (chosen) | 2 | 0.021 | 0.012 | 0.875 | – | The predictive graph rankings rest on supported H1–H6; the alternative quadratic dynamics model uses a ridge-regularized degree-2 basis fitted only to training one-step changes. Compared with the prior compact linear mod |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (6 supported), 6 tests, 2 decisions; 183 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 separate recordings of 2500 samples and validation 2 of 2500, dt=0.1; all values present and positive. Train ranges u1=.756–2.864, u2=.001–2.118, u3=.001–1.027; validation ranges u1=.635–2.801, u2=.001–1.792, u3=.001–1.050. Lag-one autocorrelation is very high (~.98–.994); lagged state/c | inconclusive |
| H1 | 1 | hypothesis | Predictive, not direct: current u2 improves prediction of the low-frequency change in u1 beyond current u1. · predicts: Leave-one-recording-out models using smoothed u1 and u2 will have mean held-out R² at least 0.01 higher than using u1 alone. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Pooled leave-one-recording-out R² uplift=0.02856; fold-specific baseline→augmented R²: rec0 0.00003→0.00758, rec1 -0.00003→0.02633, rec2 -0.00000→0.05330. | supported |
| H2 | 1 | hypothesis | Predictive, not direct: current u3 improves prediction of low-frequency u2 changes beyond current u2. · predicts: Leave-one-recording-out mean R² uplift for du2/dt on adding u3 to u2 will exceed 0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Pooled R² uplift=0.09311. Held-out residual SSE improvement was positive in each recording (2.156, 4.145, 4.164). | supported |
| H3 | 1 | hypothesis | Predictive, not direct: current u1 improves prediction of low-frequency u2 changes beyond current u2. · predicts: Pooled leave-one-recording-out R² uplift for du2/dt after adding u1 exceeds 0.01. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Pooled R² uplift=0.07602; held-out residual SSE improvements were positive in all recordings (1.200, 2.557, 4.787). | supported |
| D1 | 2 | decision | Build on H1–H3 rather than repeat the report. The remaining three ordered pairs will be screened for incremental prediction of smoothed state changes, with recording-level holdout. These tests can rank predictive links but cannot establish direct edges because the recordings may share unobserved dri | inconclusive |
| H4 | 2 | hypothesis | Predictive, not direct: current u1 improves prediction of low-frequency u3 changes beyond current u3. · predicts: Pooled leave-one-recording-out R² uplift adding u1 over u3 for smoothed du3/dt exceeds 0.01. | inconclusive |
| H5 | 2 | hypothesis | Predictive, not direct: current u2 improves prediction of low-frequency u3 changes beyond current u3. · predicts: Pooled leave-one-recording-out R² uplift adding u2 over u3 for smoothed du3/dt exceeds 0.01. | inconclusive |
| H6 | 2 | hypothesis | Predictive, not direct: current u3 improves prediction of low-frequency u1 changes beyond current u1. · predicts: Pooled leave-one-recording-out R² uplift adding u3 over u1 for smoothed du1/dt exceeds 0.01. | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: Pooled uplift=0.019491; held-out residual SSE improvements were positive in each training recording (0.4743, 0.1372, 0.5676). | supported |
| T5 | 2 | test | tests H5 with `test_h5.py`: Pooled uplift=0.051982; held-out residual SSE improvements were positive in each training recording (0.1634, 1.2404, 1.7407). | supported |
| T6 | 2 | test | tests H6 with `test_h6.py`: Pooled uplift=0.013777; held-out residual SSE improvements were positive in each training recording (2.0270, 0.9523, 1.4656). | supported |
| D2 | 2 | decision | All six ordered pairs now have repeatable held-out predictive evidence, but none of these tests controls for unobserved common causes. I will therefore retain every pair in graph.json (no tested absence) but rank edges by the measured incremental prediction rather than label them as proven direct me | inconclusive |

Sessions: [s01](20261205-214143-study-chain4-hidden-structured-0.4-46366-c011-direct-r0/s01.md) · [s02](20261205-214143-study-chain4-hidden-structured-0.4-46366-c011-direct-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

## Study record
- O1 report is inherited: 3 training and 2 validation recordings, 2500 points each, dt=0.1; positive measurements, no missing values, highly autocorrelated traces. Do not recreate the report unnecessarily.
- H1–H3 inherited and supported as predictive (not direct) links: u2→u1 uplift .028563, u3→u2 .093106, u1→u2 .076018. Leave-one-recording-out improvements were positive on all three held-out runs in each test.
- Completed remaining directions: H4 u1→u3 .019491; H5 u2→u3 .051982; H6 u3→u1 .013777. The three tests use window-41 cubic Savitzky–Golay-smoothed states/derivatives and recording-level held-out folds; each fold showed a positive SSE improvement. As with H1–H3, hidden common causes/shared slow trends remain plausible, so findings are predictive and do not identify direct edges.

## Model and submission outcome
- First submission, linear state-dependent change model: validation one-step change R² 0.0198, matching the provided VAR(1) reference. Training-only check: 0.027 one-step, 0.128 10-step rollout R²; 1/3-SD pushes moved at most 0.15/0.21 of data range.
- Second submission: ridge-regularized degree-2 polynomial model of one-step changes, fit on training data only. Validation score 0.0206, a modest improvement over both linear model and reference. Training-only check: 0.029 one-step and 0.133 10-step rollout R²; bounded pushes of 0.11/0.27 data ranges. It uses 30 equation terms. Submission #2 is the final artifact.
- Keep all six graph pairs because none of the tested evidence establishes an absence and direct causality is not identifiable from these tests. Rank based on relative predictive evidence, and label the confounding limitation.

## Next
- If another episode continues this study, first verify final `model.py`, `equations.json`, and `graph.json` match submission #2. Avoid spending validation feedback on small repeated tuning.
- For causal identification, seek a design/test that can address latent common causes (intervention, measured confounders, or stronger independent assumptions); additional ordinary prediction uplift tests alone will not resolve directness.
```
