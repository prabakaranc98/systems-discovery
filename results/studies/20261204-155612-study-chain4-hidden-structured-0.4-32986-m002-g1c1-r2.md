# Study: chain4-hidden · `20261204-155612-study-chain4-hidden-structured-0.4-32986-m002-g1c1-r2`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0480 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.688 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.020 | 0.011 | 0.688 | – | The observed dynamics are adequately represented by first-order conditional rate equations: u2 positively drives u1 and u3; u1 and u3 negatively drive u2. The u3→u1 linear coefficient is negative but uncertain, and u1→u3 |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (4 supported, 1 refuted, 2 inconclusive), 7 tests, 1 decisions; 162 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train and validation each contain 3 observed dimensionless positive variables, with 3 and 2 independent recordings respectively, 2500 samples per recording at 0.1 time units, no missing values. Training ranges u1 0.756–2.864, u2 0.001–2.118, u3 0.001–1.027; validation ranges 0.635–2.801, 0.001–1.792 | inconclusive |
| H1 | 1 | hypothesis | u2 directly drives u1: conditional on current u1 and u3, u2 has a nonzero positive linear effect on the instantaneous rate of change of u1. · predicts: In a pooled regression of Δu1/0.1 on intercept, u1, u2, u3, the HAC-robust 95% lower confidence bound for the u2 coefficient is above zero. | inconclusive |
| T1 | 1 | test | tests H1 with `hac_test.py`: beta=0.18603, HAC SE=0.02506, t=7.4236, one-sided p=6.33e-14, 95% one-sided lower bound=0.14480. | supported |
| H2 | 1 | hypothesis | u3 directly drives u2 negatively, conditional on current u1 and u2. · predicts: The linear conditional derivative coefficient of u3 in Δu2/0.1 is negative with a one-sided HAC p-value below 0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `hac_h2.py`: beta=-0.24707, HAC SE=0.02523, t=-9.7926, one-sided p=8.27e-23, 95% one-sided upper bound=-0.20557. | supported |
| H3 | 1 | hypothesis | u1 directly drives u2 negatively, conditional on current u2 and u3. · predicts: The u1 coefficient in the linear conditional rate equation for u2 is negative with one-sided HAC p<0.01. | inconclusive |
| T3 | 1 | test | tests H3 with `hac_h3.py`: beta=-0.06470, HAC SE=0.01530, t=-4.2277, negative-direction one-sided p=1.19e-5. | supported |
| H4 | 2 | hypothesis | u2 directly drives u3 positively, conditional on current u1 and u3, in the linear instantaneous-rate equation. · predicts: The coefficient of u2 in pooled Δu3/0.1 regressed on an intercept and all three current states is positive, with a one-sided Newey–West p-value below 0.01. | inconclusive |
| H5 | 2 | hypothesis | u3 directly drives u1 negatively, conditional on current u1 and u2, in the linear instantaneous-rate equation. · predicts: The coefficient of u3 in pooled Δu1/0.1 regressed on an intercept and all three current states is negative, with a one-sided Newey–West p-value below 0.01. | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: beta=0.04608348, HAC_SE=0.01476272, t=3.121612, positive_p=0.000902740082927 | supported |
| T5 | 2 | test | tests H5 with `test_h5.py`: beta=-0.07040952, HAC_SE=0.04120304, t=-1.708843, negative_p=0.0437607500455 | inconclusive |
| H6 | 2 | hypothesis | Adding quadratic state terms to the linear conditional rate equations improves prediction of unseen training recordings, indicating systematic nonlinear dynamics beyond the identified linear effects. · predicts: A degree-2 polynomial rate model trained on two recordings will improve equally weighted | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: quadratic_R2=0.01545237, linear_R2=0.01626913, difference=-0.00081676 | refuted |
| H7 | 2 | hypothesis | u1 directly drives u3 positively, conditional on current u2 and u3, in the linear instantaneous-rate equation. · predicts: The coefficient of u1 in pooled Δu3/0.1 regressed on an intercept and all three current states is positive, with a one-sided HAC p-value below 0.01. | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: beta=0.00622916, HAC_SE=0.01353323, t=0.460286, positive_p=0.322662032821 | inconclusive |
| D1 | 2 | decision | The quadratic expansion did not improve recording-held-out rate prediction, so I retain a sparse first-order conditional-rate model rather than fitting high-order polynomial terms to noisy finite differences. I add the newly supported u2→u3 association to the strongest graph tier; u3→u1 remains unce | inconclusive |

Sessions: [s01](20261204-155612-study-chain4-hidden-structured-0.4-32986-m002-g1c1-r2/s01.md) · [s02](20261204-155612-study-chain4-hidden-structured-0.4-32986-m002-g1c1-r2/s02.md)

## The agent's notes at the end

```
# Episode 2 notes / handoff

## What was learned
- Used the existing data report O1; no need to repeat it. The data are three independent training recordings and two validation recordings, 2500 samples each, dt=0.1, with high lag-one autocorrelation and no missing values.
- The conditional linear-rate/HAC workflow from episode 1 was extended to cover all ordered pairs. Lag-50 Newey–West tests supported u2→u3 (positive; beta 0.04608, SE 0.01476, p=0.000903). The tested u3→u1 negative association was inconclusive at the predeclared 0.01 threshold (beta=-0.07041, p=0.04376). The u1→u3 positive test was also inconclusive (beta=0.00623, p=0.32266). Do not treat either as demonstrated absence.
- Conditional rates for u1/u2/u3 fitted linearly by pooled OLS. A quadratic model did not improve leave-one-recording-out instantaneous-rate R²: quadratic 0.01545 vs linear 0.01627, difference -0.00082. This is limited evidence against that specific quadratic predictor, not proof that true dynamics are linear.
- The check reported change R² 0.027 at one step and 0.128 at 10 steps; 1- and 3-SD pushes remained bounded (largest move 0.15 and 0.21 data range). Submitted model validation one-step R² was 0.0198, matching the supplied VAR(1) reference. Do not overstate it as a validation improvement.
- There was no second submission. All six pairs were ranked in graph.json; none were omitted.

## What to try next (if more data/time become available)
1. Replicate the existing H1–H4 edge evidence by estimating effects independently per recording and with a second method. Add explicit block/recording uncertainty rather than relying only on a pooled HAC standard error.
2. Revisit u3→u1 and u1→u3 with nonlinear conditional terms, a smoothed-rate/longer-horizon analysis, and more independent recordings; distinguish weak evidence from evidence of absence.
3. Investigate measurement/process noise and latent common drivers. High autocorrelation and noisy instantaneous differences make causal attribution and derivative fitting difficult.
4. Try carefully regularized mechanistic/sparse models, evaluated by recording-held-out prediction and rollout stability. Compare against a linear-rate baseline and do not select complex terms from in-sample fit alone.
5. A validation score equal to the baseline suggests trying improved estimation only when justified by training/held-out evidence; avoid tuning to the validation score, which is only returned as a scalar.
```
