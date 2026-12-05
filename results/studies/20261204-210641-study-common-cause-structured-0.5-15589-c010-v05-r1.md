# Study: common-cause · `20261204-210641-study-common-cause-structured-0.5-15589-c010-v05-r1`

Experiment E014 · harness agent-study 0.5.0 · model `gpt-6-luna` · 2 episodes · $0.0400 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.013 | 0.013 | 0.800 | – | The leading conditional dependencies are u2→u1, u1→u2, and u2→u3, based on cubic conditional-drift HAC tests in the pooled training recordings. The u3→u2 test and prior u3→u1/u1→u3 tests did not meet the .01 existence th |

## Discovery trace (lab notebook)

1 observations, 9 hypotheses (1 open, 3 supported, 5 refuted), 8 tests, 1 decisions; 1559 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 rows each; validation 2 of 2500. All u1-u3 are dimensionless and complete (no missing). Train ranges: u1 [-2.992,2.498], u2 [-2.500,3.625], u3 [-1.061,1.277]; standard deviations 0.988, 0.991, 0.367. Validation ranges u1 [-2.662,3.589], u2 [-2.152,3.567], u | inconclusive |
| H1 | 1 | hypothesis | u2 directly drives u1 (its state contributes to the conditional expected instantaneous change in u1). · predicts: In a cubic polynomial drift regression for Δu1/0.1 conditional on all three contemporaneous states, the joint HAC-robust test for terms containing u2 rejects their zero coefficients at p | inconclusive |
| T1 | 1 | test | tests H1 with `testedge.py`: Wald=30.3849, df=10, p=0.000740845, n=7497 | supported |
| H2 | 1 | hypothesis | u1 directly drives u2, beyond the contemporaneous effects of u2 and u3. · predicts: The conditional cubic drift regression for Δu2/0.1 has a HAC joint p-value below 0.01 for polynomial terms containing u1. | inconclusive |
| T2 | 1 | test | tests H2 with `test_u1_u2.py`: Wald=103.301, df=10, p=1.18830e-17, n=7497 | supported |
| H3 | 1 | hypothesis | u3 directly drives u1 conditional on u1 and u2. · predicts: A cubic conditional drift regression finds the u3-term group nonzero for u1 at HAC p < 0.01. | inconclusive |
| T3 | 1 | test | tests H3 with `test_u3_u1.py`: Wald=19.6190, df=10, p=0.0330698, n=7497 | refuted |
| H4 | 1 | hypothesis | u2 directly drives u3 conditional on u1 and u3. · predicts: A cubic conditional drift regression finds the u2-term group nonzero for u3 at HAC p < 0.01. | inconclusive |
| T4 | 1 | test | tests H4 with `test_u2_u3.py`: Wald=49.4706, df=10, p=3.33910e-07, n=7497 | supported |
| H5 | 1 | hypothesis | u1 directly drives u3 conditional on u2 and u3. · predicts: A cubic conditional drift regression finds the u1-term group nonzero for u3 at HAC p < 0.01. | inconclusive |
| T5 | 1 | test | tests H5 with `test_u1_u3.py`: Wald=16.7135, df=10, p=0.0809492, n=7497 | refuted |
| H6 | 2 | hypothesis | u3 directly drives u2 conditional on the contemporaneous observed states u1 and u2. · predicts: In a cubic conditional-drift model for du2/dt, the joint HAC Wald test of all terms containing u3 will have p < 0.01. | inconclusive |
| T6 | 2 | test | tests H6 with `test_u3_u2.py`: wald=17.489332099948506, df=10, p=0.06421358547337742, n=7497 | refuted |
| H7 | 2 | hypothesis | The u2→u1 conditional drift effect replicates in an independent training recording rather than being driven solely by pooling runs. · predicts: In recording 0 alone, a cubic conditional-drift model yields a HAC joint Wald p-value below 0.01 for u2-containing terms in du1/dt. · refines H1 | inconclusive |
| T7 | 2 | test | tests H7 with `replicate_u2_u1.py`: wald=19.278770646009086, df=10, p=0.036861446311516104, n=2499 | refuted |
| H8 | 2 | hypothesis | A cubic polynomial drift model predicts held-out-recording changes better than a linear drift model on average. · predicts: Leave-one-recording-out evaluation on training runs will show an average change-R² gain greater than 0.001 for cubic over linear. | inconclusive |
| T8 | 2 | test | tests H8 with `cv_poly.py`: mean_gain=-0.0033375561460158667, mean_linear=0.011908233045911994, mean_cubic=0.008570676899896126 | refuted |
| D1 | 2 | decision | Retain the linear drift equations for submission: cubic terms failed the preregistered leave-one-recording-out predictive comparison, with mean held-out change-R² lower by 0.00334. Keep all six graph pairs ranked rather than omitting nonsignificant pairs, because the cubic existence tests do not est | inconclusive |
| H9 | 2 | hypothesis | A quadratic conditional-drift model improves held-out-recording change prediction over the linear drift model. · predicts: Leave-one-recording-out mean change-R² gain from degree-2 monomials exceeds 0.001. | inconclusive |

Sessions: [s01](20261204-210641-study-common-cause-structured-0.5-15589-c010-v05-r1/s01.md) · [s02](20261204-210641-study-common-cause-structured-0.5-15589-c010-v05-r1/s02.md)

## The agent's notes at the end

```
e 1's data report O1; did not re-run it. The data comprise three independent 2,500-row training recordings and two validation recordings, sampled at 0.1 time units, with complete dimensionless u1, u2, u3 measurements.
- Tested the remaining unaddressed pair u3→u2 using a cubic conditional drift model (all observed states, within-recording Newey–West/HAC lag 20). Result: Wald=17.4893, df=10, p=0.06421 (n=7,497), so the preregistered p<.01 existence criterion was not met. This is not proof of absence; a 10-df group test can have limited power.
- Attempted a single-recording replication of u2→u1 using the same cubic/HAC method. On the first training recording, Wald=19.2788, df=10, p=0.03686 (n=2,499): suggestive, but below the preregistered .01 criterion, hence not supported as a replication.
- Compared linear and cubic derivative regressions by leaving out each training recording in turn. Mean per-variable held-out change-R² was .01191 for linear and .00857 for cubic (cubic-minus-linear = -0.00334). Cubic did not improve the preregistered predictive criterion.
- Ran the truth-free check on the retained linear model: training change-R²=.009 at one step and .118 at 10 steps; pushes remained bounded (largest move .20 and .31 data ranges at 1 and 3 SD); 12 equation terms and all 6 ordered graph pairs listed.
- Submitted the linear model. Validation one-step change-R² was .0125, equal to the stated VAR(1) reference.

## Conclusions and caveats
- The previously supported cubic conditional-drift tests remain: u2→u1 (p=.0007408), u1→u2 (p=1.1883e-17), and u2→u3 (p=3.3391e-7), conditional on the other measured states. These are observational conditional associations, not definitive causal identification.
- Previous tests for u3→u1 (p=.03307) and u1→u3 (p=.08095), and this episode's u3→u2 result (p=.06421), failed their .01 existence threshold. Do not interpret these nonsignificant tests as evidence that the edges are absent.
- The u2→u1 single-run replication did not meet .01, so confidence should be tempered despite the pooled result.
- The linear predictor matched, but did not beat, the stated VAR(1) validation reference. Cubic terms worsened the training-recording holdout result; this supports retaining the simpler linear predictor, not a claim that the true dynamics are linear.

## What to try next (if another run is available)
- Explore low-dimensional, prespecified alternatives (e.g. source linear/quadratic terms or carefully chosen interactions) with leave-one-recording-out evaluation; avoid broad high-degree groups unless there is enough independent data.
- For edge replication, use independent recordings and report effect estimates/intervals as well as p-values. A failed threshold in one run is inconclusive about small effects.
- If using validation feedback, reserve it for final model selection; avoid repeated tuning against the same validation set. Seek gains over the VAR reference and check multi-step rollout/stability before a final submission.
```
