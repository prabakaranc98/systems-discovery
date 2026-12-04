# Study: common-cause · `20261204-154842-study-common-cause-structured-0.4-777-m002-m001-g2c2-sel-r1`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0510 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.012 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.012 | 0.012 | 0.800 | – | A parsimonious linear transition model is the strongest supported predictive account: u1 provides reproducible conditional predictive information for Δu2, while u3 is mean-reverting and u2 contributes to Δu3. u1→u2 is th |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (3 supported, 2 inconclusive), 5 tests, 2 decisions; 216 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 2500-step recordings; validation has 2 independent 2500-step recordings; dt=0.1 throughout. No missing values. All variables dimensionless. Train ranges: u1 [-2.992,2.498], u2 [-2.500,3.625], u3 [-1.061,1.277]; validation ranges u1 [-2.662,3.589], u2 [-2.151,3.568], u3 [-1.41 | inconclusive |
| H1 | 1 | hypothesis | u1 directly drives u2: conditioning on current u2 and u3, current u1 contains predictive information about the next change in u2. · predicts: Adding polynomial terms involving u1 to a cubic state model for Δu2 yields a positive held-out predictive gain that exceeds circular-shift null gains. | inconclusive |
| T1 | 1 | test | tests H1 with `test_u1_u2.py`: blocked-CV ΔR² gain=0.01506; circular-shift null 95th percentile=0.00731; one-sided permutation p=0.035 (199 shifts). | inconclusive |
| H2 | 1 | hypothesis | At least one observed quantity directly drives a different observed quantity; conditional polynomial transition prediction improves beyond a null preserving source autocorrelation. · predicts: The maximum blocked-CV gain over the six directed cross-variable edges is larger than the maximum gain unde | inconclusive |
| T2 | 1 | test | The largest observed edge gain was u1→u2 (0.015057168756585193). The familywise circular-shift test was not significant at the registered .01 level. | inconclusive |
| D1 | 1 | decision | The cubic conditional screen is inconclusive and cubic CV models substantially overfit. Changes are noisy (one-step SD about 0.094 per variable), and the linear benchmark is the strongest supported baseline. I will test a low-complexity linear state-to-change predictor, preserve uncertain edges as p | inconclusive |
| H3 | 1 | hypothesis | A pooled linear VAR(1) model for one-step changes predicts better than persistence on unseen contiguous portions of the training recordings. · predicts: Three-fold contiguous blocked CV gives positive pooled Δ-change R² versus zero-change persistence. | inconclusive |
| T3 | 1 | test | The pooled linear VAR slightly improves predictions of changes over persistence in blocked CV. | supported |
| H4 | 2 | hypothesis | At least one of the six observed cross-quantity links carries linear one-step predictive information about a different quantity after conditioning on the other observed state variables. · predicts: The largest blocked-CV reduction in held-out change SSE, normalized by target change variance, will ex | inconclusive |
| T4 | 2 | test | The linear conditional screen found a familywise-significant u1→u2 predictive increment; other estimated cross-edge gains were near or below zero. | supported |
| H5 | 2 | hypothesis | The u1→u2 predictive increment is reproducible across the three independent training recordings rather than being driven by a single run. · predicts: When each recording is evaluated separately with the same contiguous three-fold conditional linear comparison, all three normalized held-out SSE gains | inconclusive |
| T5 | 2 | test | The u1→u2 increment was positive in each independent training recording, though much smaller in recording 0 than in the other two. | supported |
| D2 | 2 | decision | I will retain a parsimonious pooled linear transition model. The cubic screen and polynomial blocked-CV diagnostics showed no generalizable advantage and substantial overfit, while linear VAR prediction is modestly positive; the conditional linear edge screen and independent-run replication consiste | inconclusive |

Sessions: [s01](20261204-154842-study-common-cause-structured-0.4-777-m002-m001-g2c2-sel-r1/s01.md) · [s02](20261204-154842-study-common-cause-structured-0.4-777-m002-m001-g2c2-sel-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

## Findings
- Data are 3 training and 2 validation recordings, 2500 steps each at dt=0.1, with no missing values. One-step changes are noisy (SD about 0.094 per variable); high state autocorrelation makes raw lagged correlations poor causal evidence.
- Conditional cubic blocked-CV + circular shifts suggested u1→u2 (gain ΔR²≈0.015), but its p=.035 and the six-edge familywise p=.030 did not meet the preregistered .01 threshold. No causal edge was established; do not treat the other five as absent.
- A pooled linear VAR change model beat persistence in blocked CV, R²=.01213 (supported prediction H3), but this is weak predictive evidence, not causal evidence. The linear VAR coefficients in model.py / equations.json are provisional.
- Truth-free check: 1-step change R²=.009, 10-step rollout change R²=.118; 1-SD and 3-SD pushes for 10 steps moved at most .20 and .31 data ranges. All six graph pairs were listed. No validation feedback was collected.

## Next steps
- Run a more powerful, preregistered familywise edge test with carefully regularized low-complexity models and more circular-shift permutations; account for shared slow trends and avoid cubic overfit.
- Compare linear, ridge and low-degree nonlinear regressors with contiguous blocked CV. Examine lagged-state models if sensor noise obscures one-step derivatives. Fit one-step transitions separately from smoothed derivative estimates.
- Submit the next model before the episode limit; use check before submission and inspect the validation score as only a predictive metric, not graph truth.
```
