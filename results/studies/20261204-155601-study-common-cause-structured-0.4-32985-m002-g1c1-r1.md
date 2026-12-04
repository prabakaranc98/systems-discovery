# Study: common-cause · `20261204-155601-study-common-cause-structured-0.4-32985-m002-g1c1-r1`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0422 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.013 | 0.013 | 0.800 | – | The observed dynamics have weak but positive linear state-based one-step change predictability. Correctly aligned conditional derivative tests support linear u1→u2 and u2→u3 effects; corrected tests do not support linear |

## Discovery trace (lab notebook)

1 observations, 11 hypotheses (2 open, 5 supported, 4 refuted), 9 tests, 0 decisions; 140 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train: 3 independent recordings × 2500 samples; validation: 2 × 2500; dt=0.1; all variables dimensionless, no missing values. Train ranges u1 [-2.992,2.498], u2 [-2.500,3.625], u3 [-1.061,1.277]; validation ranges u1 [-2.662,3.589], u2 [-2.152,3.568], u3 [-1.411,1.208]. Lagged source→future-target c | inconclusive |
| H1 | 1 | hypothesis | u3 has a direct linear influence on the instantaneous rate of change of u1, conditional on current u1 and u2. · predicts: The coefficient of u3 in a pooled regression of Δu1/0.1 on 1,u1,u2,u3 is nonzero with HAC-adjusted p<0.01. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: u3 coefficient 0.00976375, HAC SE 0.0343933, z=0.283885, two-sided p=0.776498 | refuted |
| H2 | 1 | hypothesis | u1 has a direct linear influence on the instantaneous rate of change of u3, conditional on u2 and u3. · predicts: The coefficient of u1 in the pooled regression of Δu3/0.1 on 1,u1,u2,u3 is nonzero with HAC-adjusted p<0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: u1 coefficient -10.00796, HAC SE 0.0184006, z=-543.892, two-sided p=0 (numerically underflowed) | supported |
| H3 | 1 | hypothesis | u2 has a direct linear influence on the instantaneous rate of change of u1, conditional on u1 and u3. · predicts: The coefficient of u2 in a pooled regression of Δu1/0.1 on 1,u1,u2,u3 is nonzero at HAC-adjusted p<0.01. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: u2 coefficient 0.0365477, HAC SE 0.0191860, z=1.90492, two-sided p=0.0567910 | refuted |
| H4 | 1 | hypothesis | u1 directly influences the instantaneous rate of change of u2 through a linear state term, conditional on u2 and u3. · predicts: The u1 coefficient in d(u2)/dt regressed on 1,u1,u2,u3 has HAC-adjusted p<0.01. | inconclusive |
| T4 | 1 | test | tests H4 with `test_h4.py`: u1 coefficient -9.81749, HAC SE 0.0191998, z=-511.334, two-sided p=0 (numerically underflowed) | supported |
| H5 | 1 | hypothesis | u2 directly influences the instantaneous rate of change of u3 through a linear state term conditional on u1 and u3. · predicts: The u2 coefficient in the derivative regression for u3 is nonzero with HAC p<0.01. | inconclusive |
| H6 | 1 | hypothesis | u3 directly influences the instantaneous rate of change of u2 through a linear state term, conditional on u1 and u2. · predicts: The u3 coefficient in the training derivative regression for u2 has HAC-adjusted two-sided p<0.01. | inconclusive |
| H7 | 2 | hypothesis | u2 directly influences the instantaneous rate of change of u3 through a linear state term conditional on u1 and u3, estimated from correctly aligned consecutive samples. · predicts: The HAC two-sided p-value for the u2 coefficient in the regression of (u3[t+1]-u3[t])/0.1 on a constant and current u1 | inconclusive |
| H8 | 2 | hypothesis | u3 directly influences the instantaneous rate of change of u2 through a linear state term conditional on u1 and u2, replicated with correctly aligned consecutive samples. · predicts: The HAC two-sided p-value for the u3 coefficient in regression of (u2[t+1]-u2[t])/0.1 on current u1,u2,u3 is below 0. | inconclusive |
| H9 | 2 | hypothesis | u1 directly influences the instantaneous rate of change of u3 through a linear state term conditional on u2 and u3, tested with correctly aligned consecutive samples. · predicts: The HAC two-sided p-value for the u1 coefficient in regression of (u3[t+1]-u3[t])/0.1 on current u1,u2,u3 is below 0.01.  | inconclusive |
| H10 | 2 | hypothesis | u1 directly influences the instantaneous rate of change of u2 through a linear state term conditional on u2 and u3, tested with correctly aligned consecutive samples. · predicts: The HAC two-sided p-value for the u1 coefficient in regression of (u2[t+1]-u2[t])/0.1 on current u1,u2,u3 is below 0.01.  | inconclusive |
| T5 | 2 | test | tests H7 with `correct_tests.py`: u2->u3 coef=0.096042718, HAC SE=0.0197642664, z=4.85941223, p=1.17734763e-06 | supported |
| T6 | 2 | test | tests H8 with `correct_tests.py`: u3->u2 coef=-0.0351398375, HAC SE=0.0352318663, z=-0.99738791, p=0.318576257 | refuted |
| T7 | 2 | test | tests H9 with `correct_tests.py`: u1->u3 coef=-0.0079628529, HAC SE=0.0184006466, z=-0.432748538, p=0.665197464 | refuted |
| T8 | 2 | test | tests H10 with `correct_tests.py`: u1->u2 coef=0.182505227, HAC SE=0.019199786, z=9.50558653, p=1.98923808e-21 | supported |
| H11 | 2 | hypothesis | A linear state model for one-step changes has positive leave-one-recording-out predictive skill on the training recordings. · predicts: The mean of the three held-out-recording delta R-squared values for a linear model is greater than zero. | inconclusive |
| T9 | 2 | test | tests H11 with `finish.py`: LO degree-1 scores 0.008750, 0.012764, 0.014350; mean=0.011954941468616457. Degree-2 mean=0.010310574017611707 and degree-3 mean=0.008639586257443802. | supported |

Sessions: [s01](20261204-155601-study-common-cause-structured-0.4-32985-m002-g1c1-r1/s01.md) · [s02](20261204-155601-study-common-cause-structured-0.4-32985-m002-g1c1-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

- Observation: train has 3 recordings and validation 2, each 2500 samples, dt=0.1, no missing data. Each recording must be treated as a separate run.
- Script `observe.py` reports ranges and lagged cross-correlations. Strong persistence and cross-correlations are not themselves causal evidence.
- Important test-script bug: the `sed` commands used to produce `test_h2.py`, `test_h4.py`, and `test_h5.py` changed only the `a[1:,0]` part of the difference and did not change the matching `a[:-1,0]`. Those scripts therefore regressed a mixed-time difference, not the intended target's derivative. Their very small p-values are invalid and must not be used as evidence.
- H1 (`test_h1.py`) and H3 (`test_h3.py`) changed only the tested coefficient index, retaining a valid target difference. HAC p-values were respectively 0.7765 for u3 in d(u1)/dt and 0.05679 for u2 in d(u1)/dt. These fail the preregistered p<.01 criterion but only address linear instantaneous effects.
- Correct H6 computation embedded in `finish.py`: coefficient of u3 in d(u2)/dt = -0.03514, HAC SE .03523, p=.31858. The claim is not supported.
- A pooled linear delta model had leave-one-recording-out R² (for changes) around .012; polynomial degree 2 and 3 models performed worse (.0103 and .00864 mean LO recording R²). `finish.py` nevertheless generated a cubic model; prefer a linear baseline or carefully regularized variants next episode. No submission occurred because the protocol rejected the unsupported citations at the final step.
```
