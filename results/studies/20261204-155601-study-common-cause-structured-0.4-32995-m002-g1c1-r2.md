# Study: common-cause · `20261204-155601-study-common-cause-structured-0.4-32995-m002-g1c1-r2`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0434 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.013 | 0.013 | 0.800 | – | The strongest evidence supports u1→u2 and u2→u3: each had a nonzero conditional linear coefficient in one-step change regressions with run-wise HAC errors. The remaining directions are retained as lower-confidence candid |
| 2 | 2 | 0.013 | 0.013 | 0.800 | – | The observed transition dynamics are weak and approximately linear at the one-step scale. There is strong conditional linear evidence for u1→u2 (H1) and u2→u3 (H2); the linear u3→u1 coefficient is bounded small (H4). Lea |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (4 supported, 3 inconclusive), 7 tests, 1 decisions; 162 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train: 3 independent recordings, 2500 samples each at dt=0.1; validation 2x2500. No missing values. Dimensionless ranges train u1 [-2.992,2.498], u2 [-2.500,3.625], u3 [-1.061,1.277]. Lag-1 autocorrelations are high (u1 .992-.997, u2 .990-.997, u3 .962-.969); contemporaneous lagged cross-correlation | inconclusive |
| H1 | 1 | hypothesis | u1 directly drives u2: after conditioning on u2 and u3 at time t, u1(t) has a nonzero linear effect on the short-term change in u2. · predicts: The HAC-robust two-sided p-value for the u1 coefficient in the regression Δu2/0.1 ~ 1 + u1 + u2 + u3, computed within recordings, is below 0.01. | inconclusive |
| T1 | 1 | test | tests H1 with `test_H1.py`: beta=0.18250523, HAC SE=0.019199786, z=9.5055865, p=1.98923808217e-21 | supported |
| H2 | 1 | hypothesis | u2 directly drives u3: controlling for u3 and u1 at time t, u2(t) has a nonzero linear effect on the immediate change in u3. · predicts: The run-HAC two-sided p-value for the u2 coefficient in Δu3/0.1 ~ 1 + u1 + u2 + u3 is below 0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `test_H2.py`: beta=0.096042718, HAC SE=0.019764266, z=4.8594122, p=1.17734763458e-06 | supported |
| H3 | 1 | hypothesis | u2 has a nonzero linear direct effect on the immediate change in u1, conditional on the current u1 and u3. · predicts: The run-HAC two-sided p-value for u2 in the u1 change regression is below 0.01. | inconclusive |
| T3 | 1 | test | tests H3 with `test_H3.py`: beta=0.036547668, HAC SE=0.017669803, z=2.0683687, p=0.03860536338 | inconclusive |
| H4 | 1 | hypothesis | The linear u3→u1 influence is small: the absolute coefficient of u3 in the conditional u1-change equation is below 0.1 derivative units per state unit. · predicts: A conservative 95% upper confidence bound /beta_u3/ + 1.96*HAC_SE is below 0.1. | inconclusive |
| H5 | 2 | hypothesis | u3 directly drives u2 through a nonzero linear effect on the immediate change in u2, conditional on current u1 and u2. · predicts: In a pooled transition regression with recording-specific HAC covariance, the coefficient of u3 in Δu2/0.1 differs from zero at two-sided p<0.01. | inconclusive |
| T4 | 2 | test | tests H5 with `test_H5.py`: beta=-0.035139837, HAC SE=0.035231866, z=-0.99738791, two-sided p=0.318576257255 | inconclusive |
| H6 | 2 | hypothesis | u1 directly drives u3 through a nonzero linear effect on the immediate change in u3, conditional on current u2 and u3. · predicts: The conditional current-state regression has a u1 coefficient in Δu3/0.1 with two-sided HAC p<0.01. | inconclusive |
| T5 | 2 | test | tests H6 with `test_H6.py`: beta=-0.0079628529, HAC SE=0.018400647, z=-0.43274854, two-sided p=0.665197463731 | inconclusive |
| T6 | 2 | test | tests H4 with `test_H4.py`: beta=0.009763753, HAC SE=0.034393282, /beta/+1.96*SE=0.077174586 | supported |
| H7 | 2 | hypothesis | A linear current-state change model generalizes better across recordings than a quadratic current-state model for predicting one-step changes. · predicts: In leave-one-recording-out cross-validation on the three training recordings, pooled one-step-change R² for the linear model exceeds that of the  | inconclusive |
| T7 | 2 | test | tests H7 with `test_H7.py`: linear LORO pooled R²=0.0119367135926, quadratic LORO pooled R²=0.0102980100606, difference=0.00163870353206 | supported |
| D1 | 2 | decision | Retain the sparse linear current-state derivative model: whole-recording cross-validation slightly favored linear over quadratic (H7), the two best-supported edges are u1→u2 and u2→u3 (H1/H2), and H4 bounds only the linear u3→u1 component as small. Do not interpret failed screening for u1→u3 or u3→u | inconclusive |

Sessions: [s01](20261204-155601-study-common-cause-structured-0.4-32995-m002-g1c1-r2/s01.md) · [s02](20261204-155601-study-common-cause-structured-0.4-32995-m002-g1c1-r2/s02.md)

## The agent's notes at the end

```
# Episode 2 of 2 — system study notes

## What I learned
- The inherited notebook was useful: do not redo the required observation when O1 exists; build upon existing hypotheses. The training data have three independent recordings, 2500 samples each, dt=0.1, and high autocorrelation.
- Conditional regressions of one-step changes on current observed states with Newey–West/HAC errors (20 lags summed separately within runs) reproduced strong u1→u2 and u2→u3 evidence. The important cautions are that the tests concern linear observed-state dependence, and hidden common drivers, nonlinear pathways and limited independent runs remain alternatives.
- The u3→u2 and u1→u3 linear screens did not meet p<0.01 (p=.319 and .665 respectively). These are inconclusive, not evidence for absent edges. The conditional u2→u1 estimate gave p=.0386 in episode 1, also inconclusive under the pre-set stringent cutoff.
- The conditional linear u3 coefficient in the u1 derivative was small: beta=.00976, HAC SE=.03439; the 95% upper magnitude bound was .0772 < .1. This supports a small linear component, not no overall causal effect.
- Leave-one-recording-out CV produced R²=.01194 for linear and .01030 for quadratic current-state models (difference .00164). This is a slight predictive preference, not a strong claim that the process is truly linear. Polynomial models were more complex and did worse.
- A linear Euler transition model scored validation one-step R²=.0125, matching the reported VAR(1) reference. The training check was stable: rollout change R² .009 at 1 step and .118 at 10 steps; pushes moved at most .20 and .31 data ranges for 1 and 3 SD pushes over 10 steps.

## What to try next
- Replicate the supported edges with run-wise or held-out-run tests, especially tests that are robust to the few independent recordings. Consider longer-lag distributed effects and nonlinear conditional models, but pre-register each and control multiple screening tests.
- Better separate direct causal effects from hidden common causes: if allowed, use interventions, known system structure, or negative controls. Correlated time series alone do not identify causality conclusively.
- Seek additional independent recordings; many thousands of adjacent observations do not replace independent runs.
- Keep graph ranks honest: supported edges first, uncertain pairs retained but assigned lower confidence, and omit pairs only after a reasonably powered absence test.
- Keep the simple linear model unless held-out whole-recording predictive improvement supports added terms. Always use the truth-free rollout/stability/coverage check before submission.
```
