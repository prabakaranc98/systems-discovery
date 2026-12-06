# Study: common-cause · `20261205-214125-study-common-cause-structured-0.4-46369-c011-direct-r1`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0561 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | – | -0.000 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 2 | -0.008 | -0.010 | 1.000 | – | The observed dynamics have weak conditional predictive signals u1→next Δu2 and u2→next Δu3, with a pooled linear derivative model showing a small improvement over persistence in leave-one-recording-out training folds (me |
| 2 (chosen) | 2 | -0.000 | -0.000 | 1.000 | – | The best validated one-step forecast among the submissions is persistence. Although training evidence supports weak conditional predictive links u1→u2 and u2→u3 and the linear fit marginally improves training held-out-re |

## Discovery trace (lab notebook)

1 observations, 9 hypotheses (3 supported, 1 refuted, 5 inconclusive), 9 tests, 0 decisions; 172 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 3 independent recordings of 2500 rows each and validation 2 of 2500. u1/u2/u3 have no missing values; ranges train: u1 [-2.992,2.498], u2 [-2.500,3.625], u3 [-1.061,1.277], validation: u1 [-2.662,3.589], u2 [-2.152,3.568], u3 [-1.411,1.208]. All quantities dimensionless, dt=0.1. Lag-1 a | inconclusive |
| H1 | 1 | hypothesis | u2 is a positive predictive signal for the next u3 change conditional on current observed state · predicts: In each independent training recording, the coefficient of u2 in OLS of Δu3/0.1 on an intercept and (u1,u2,u3) is positive; the mean slope across recordings is positive with a one-sided t-test | inconclusive |
| T1 | 1 | test | The coefficient is positive in all three runs, and the run-level one-sided t-test meets the preregistered p<.01 criterion. This supports a predictive association, not a direct edge: a hidden common driver or shared phase could generate it despite control for the other measured states. Run-level repl | supported |
| H2 | 1 | hypothesis | u1 is a positive predictive signal for the next u2 change conditional on current observed state · predicts: The u1 coefficient in separate per-recording regressions of Δu2/0.1 on an intercept and current u1,u2,u3 is positive on average across independent recordings, one-sided t-test p<0.05. | inconclusive |
| T2 | 1 | test | All run-specific partial coefficients are positive and the one-sided test meets p<.05. Thus u1 is a reproducible predictor for u2 changes at the run level, though its magnitude varies appreciably among recordings. | supported |
| H3 | 1 | hypothesis | u2 directly causes u3 · predicts: Conditional OLS of the next u3 change on current u1,u2,u3 yields a positive u2 coefficient with p<0.01 across independent recording-level estimates. | inconclusive |
| T3 | 1 | test | Conditional coefficients are strongly positive, but the direct-edge claim is not identified by this design. Observational adjustment for measured u1/u3 cannot rule out an unobserved common driver or phase. Following the preregistered restriction, this is inconclusive for direct causation even though | inconclusive |
| H4 | 2 | hypothesis | u1 is a nonzero predictive signal for the next u3 change conditional on current observed state · predicts: The run-level OLS coefficients on u1 in regressions of Δu3/dt on [1,u1,u2,u3] will have a two-sided t-test p-value below 0.05 across the three training recordings. | inconclusive |
| H5 | 2 | hypothesis | u2 is a nonzero predictive signal for the next u1 change conditional on current observed state · predicts: The run-level OLS coefficients on u2 in regressions of Δu1/dt on [1,u1,u2,u3] will have a two-sided t-test p-value below 0.05 across the three training recordings. | inconclusive |
| H6 | 2 | hypothesis | u3 is a nonzero predictive signal for the next u1 change conditional on current observed state · predicts: The run-level OLS coefficients on u3 in regressions of Δu1/dt on [1,u1,u2,u3] will have a two-sided t-test p-value below 0.05 across the three training recordings. | inconclusive |
| H7 | 2 | hypothesis | u3 is a nonzero predictive signal for the next u2 change conditional on current observed state · predicts: The run-level OLS coefficients on u3 in regressions of Δu2/dt on [1,u1,u2,u3] will have a two-sided t-test p-value below 0.05 across the three training recordings. | inconclusive |
| T4 | 2 | test | The conditional u1 coefficient for Δu3 is inconsistent in sign across recordings and the preregistered existence test did not cross the significance threshold; this is inconclusive, not evidence of absence. | inconclusive |
| T5 | 2 | test | The conditional u2 coefficients for Δu1 were positive in two runs and near zero in the third; the preregistered two-sided existence test did not cross the threshold and is inconclusive. | inconclusive |
| T6 | 2 | test | The u3 coefficients for Δu1 change sign across runs and the preregistered two-sided existence test did not cross threshold; result is inconclusive. | inconclusive |
| T7 | 2 | test | The conditional u3 coefficient for Δu2 changes sign across recordings and the preregistered two-sided test was not significant; this remains inconclusive. | inconclusive |
| H8 | 2 | hypothesis | The full-state linear derivative model predicts held-out recording changes better than the zero-change persistence baseline on average. · predicts: Leave-one-recording-out cross-validation across the three training runs will yield a mean R² of predicted Δ/dt greater than zero across variables and he | inconclusive |
| T8 | 2 | test | Linear derivative CV has small but positive held-out R² in every fold-target combination except one, with mean 0.01191. This supports weak predictive utility over persistence in these folds, not a direct mechanism. | supported |
| H9 | 2 | hypothesis | Multiplying the pooled linear derivative slopes by 0.25 while retaining the intercept will improve mean leave-one-recording-out change R² over unshrunk full-state OLS. · predicts: Across the same three held-out recording folds, the fixed 0.25-slope model will have a higher mean R² across all targets | inconclusive |
| T9 | 2 | test | The preselected 0.25 slope shrinkage reduced mean held-out R² from 0.01191 to 0.00544, so this specific conservative shrinkage strategy did not generalize better and is refuted under the preregistered predictive criterion. | refuted |

Sessions: [s01](20261205-214125-study-common-cause-structured-0.4-46369-c011-direct-r1/s01.md) · [s02](20261205-214125-study-common-cause-structured-0.4-46369-c011-direct-r1/s02.md)

## The agent's notes at the end

```
r episode's report stands for the whole study. Existing tested findings H1/H2/H3 are carried forward, not re-run.

## Predictive and causal evidence
- H1 (supported predictive existence): current u2 positively predicts next Δu3 conditional on current state. Slopes per training run were approximately 0.0988, 0.0886, 0.1124; one-sided run-level p=0.0023746. This is not an identified direct cause.
- H2 (supported predictive existence): current u1 positively predicts next Δu2 conditional on state. Per-run slopes approximately 0.0918, 0.2254, 0.2279; one-sided run-level p=0.02806. Only three independent runs and visible heterogeneity limit inference.
- H3 (direct u2→u3): inconclusive. The conditional predictive association is strong, but no intervention/instrument/design rules out hidden common causes or latent phase.
- Episode-2 screening used conditional full-state linear derivative regressions separately by run, with two-sided run-level tests. u1→u3: coefficients [0.00981, 0.00581, -0.02978], p=0.744; u2→u1: [0.07106, 0.02605, -0.00379], p=0.289; u3→u1: [0.05652, -0.04327, 0.02769], p=0.690; u3→u2: [0.06551, -0.04673, -0.10707], p=0.619. All are inconclusive, not refuted absences; n=3 is underpowered, coefficients are heterogeneous, and no direct-cause conclusion follows.

## Modeling and submissions
- Leave-one-recording-out linear derivative OLS yielded mean R²=0.01191 for Δ/dt against each held-out run's mean baseline. This is weak predictive value (H8); individual target/fold scores mostly positive but very small. Fixed shrinkage of slopes to 25% reduced mean CV R² to 0.00544 (difference -0.00647; H9 refuted for that fixed factor).
- The pooled linear derivative model (equations/model initially from `fit.py`) was first submission and scored validation one-step change R²=-0.0078, below persistence and the supplied VAR(1) reference 0.0125. Second submission was persistence and scored -0.0000, effectively 0. Therefore persistence is the selected validation forecast; this does not mean the true dynamics are static.
- `check` was run before both submissions' final state: linear fit check showed 1-step train score -0.008, 10-step -0.036, stable under 1/3 SD pushes (largest 0.24/0.35 data ranges), 12 terms. Persistence check was stable and yielded near-zero scores (-0.001), 3 constant terms. Checks are training-only and truth-free.
- Graph ranks predictive signals u2→u3 and u1→u2 highest, but direct status remains uncertain. All six observed ordered pairs were retained because absence was not established; lower scores for the other four indicate weak/inconclusive screens, not zero probabilities.

## Scripts and protocol
- `screen.py`: conditional run-level screening for four remaining directions.
- `cvlinear.py`: leave-one-recording-out baseline, H8.
- `cvshrink.py`: fixed 0.25 slope shrinkage CV, H9.
- `fit.py`, `model.py`, `equations.json`, `graph.json`: model/submission artifacts; final model is persistence, while graph is a ranked hypothesis list.
```
