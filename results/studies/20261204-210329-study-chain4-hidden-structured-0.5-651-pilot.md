# Study: chain4-hidden · `20261204-210329-study-chain4-hidden-structured-0.5-651-pilot`

Experiment E014 · harness agent-study 0.5.0 · model `gpt-6-luna` · 2 episodes · $0.0495 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.625 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.020 | 0.011 | 0.625 | – | A weakly predictable but noisy, approximately first-order system: state changes have small linear dependence on current observed quantities. HAC-adjusted regressions support u2→u1 (positive) and u3→u2 (negative); other d |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (5 supported, 2 refuted), 7 tests, 1 decisions; 136 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | report.py output: train rows 7500 recordings 3 missing {'recording': 0, 't': 0, 'u1': 0, 'u2': 0, 'u3': 0} units dimensionless, dt=0.1; u1 range 0.755731 2.86357 mean 1.748818 sd 0.368374; u2 range 0.001 2.11827 mean 0.914128 sd 0.336595; u3 range 0.001 1.02715 mean 0.287339 sd 0.204215. Per-recordi | inconclusive |
| H1 | 1 | hypothesis | u2 directly drives u1 with a positive contribution to its local rate of change. · predicts: In a multivariable linear regression of each within-recording Δu1/0.1 on current u1,u2,u3, the coefficient of u2 is positive and statistically nonzero after allowing for temporal dependence. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: coef_u2=0.1909274, Newey-West SE=0.0224457, z=8.5062, two-sided p=1.79741e-17 | supported |
| H2 | 1 | hypothesis | u3 directly drives u2 with a negative contribution to its local rate of change. · predicts: In a multivariable linear regression of within-recording Δu2/0.1 on current u1,u2,u3, the u3 coefficient is negative and nonzero with temporal dependence accounted for. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: coef_u3=-0.2490227, Newey-West SE=0.0237981, z=-10.4640, two-sided p=1.26417e-25 | supported |
| H3 | 1 | hypothesis | A first-order linear dynamical model using all three observed states predicts changes on unseen recordings better than persistence. · predicts: Leave-one-recording-out predictions from linear regressions for Δu1, Δu2, Δu3 have positive mean R² across held-out recordings and outcomes. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: fold/output R²=[[0.016555,0.011056,0.008211],[0.019146,0.020348,0.011264],[0.026026,0.027203,0.006613]], mean=0.0162691 | supported |
| D1 | 1 | decision | Use a parsimonious linear rate model for submission. Leave-one-recording-out linear models predict changes positively on all folds, while polynomial fits offered little average held-out gain and became unstable at higher degree. Keep all nine screened state-to-rate terms in the graph rather than ass | inconclusive |
| H4 | 2 | hypothesis | u1 directly contributes to the local rate of change of u2. · predicts: In a regression of Δu2/0.1 on the current u1,u2,u3, the Newey–West HAC two-sided p-value for the u1 coefficient is below 0.01. | inconclusive |
| H5 | 2 | hypothesis | u2 directly contributes to the local rate of change of u3. · predicts: In a regression of Δu3/0.1 on the current u1,u2,u3, the Newey–West HAC two-sided p-value for the u2 coefficient is below 0.01. | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: u1 coefficient=-0.0653406473, HAC SE=0.0144501, z=-4.52182, two-sided p=6.13092e-06 | supported |
| T5 | 2 | test | tests H5 with `test_h5.py`: u2 coefficient=0.0503171, HAC SE=0.0151264, z=3.32645, two-sided p=0.000879592 | supported |
| H6 | 2 | hypothesis | u1 directly contributes to the local rate of change of u3. · predicts: In a regression of Δu3/0.1 on the current u1,u2,u3, the Newey–West HAC two-sided p-value for the u1 coefficient is below 0.01. | inconclusive |
| H7 | 2 | hypothesis | u3 directly contributes to the local rate of change of u1. · predicts: In a regression of Δu1/0.1 on the current u1,u2,u3, the Newey–West HAC two-sided p-value for the u3 coefficient is below 0.01. | inconclusive |
| T6 | 2 | test | tests H6 with `test_h67.py`: u1→u3 coefficient=0.00670181, HAC SE=0.0143347, z=0.46752, two-sided p=0.640126 (script also reports u3→u1) | refuted |
| T7 | 2 | test | tests H7 with `test_h67.py`: u3→u1 coefficient=-0.0688816, HAC SE=0.0387645, z=-1.77692, two-sided p=0.0755808 (script also reports u1→u3) | refuted |

Sessions: [s01](20261204-210329-study-chain4-hidden-structured-0.5-651-pilot/s01.md) · [s02](20261204-210329-study-chain4-hidden-structured-0.5-651-pilot/s02.md)

## The agent's notes at the end

```
# Episode 2 summary

## Study evidence
- The original report O1 remains the data report: three training recordings and two validation recordings, 2500 samples each, dt=0.1, no missing observations, dimensionless positive states and very high serial autocorrelation.
- Conditional linear rate regressions with recording fixed effects and within-recording Newey–West HAC lag 100 find u1→u2 (H4; coefficient -0.06534, p=6.13e-6) and u2→u3 (H5; +0.05032, p=8.80e-4). These are positive evidence for conditional linear association, but hidden confounding and nonlinear effects remain possible; do not call this intervention-level causal proof.
- The same screening regression did not meet the pre-registered p<0.01 existence criterion for u1→u3 (H6; p=0.640) or u3→u1 (H7; p=0.0756). This is not evidence that either edge is absent; retain as uncertain/rank low rather than omit.
- Earlier H1 and H2 support u2→u1 (+0.191, HAC p=1.80e-17) and u3→u2 (-0.249, p=1.26e-25). H3’s whole-recording CV supports better-than-persistence prediction (mean R²=0.0163). Overall evidence is a small but statistically reliable observed-state dependence with possible hidden forcing.
- Linear pooled rate model was retained; its first submission scored validation R²=0.0198, essentially the supplied VAR(1) score 0.020. Training check this episode reports 1-step change R² 0.027, 10-step rollout change R² 0.128, with pushes at 1 and 3 SD moving at most 0.15 and 0.21 of data range over ten steps. Model has 12 total terms. Validation feedback and training check are different measures; avoid claiming a validation improvement.
- Graph scores rank supported evidence high: u2→u1, u3→u2, u1→u2, u2→u3; other pairs remain listed because a nonsignificant association is not an absence test. No pair is omitted.

## Next episode
- Recheck whether the graph format expects self-pairs; it supports all ordered pairs, and an omitted pair explicitly claims absence. Continue to avoid dropping unresolved links without an absence/equivalence test.
- Explore whether a parsimonious smooth nonlinear or latent-driver model improves whole-recording held-out prediction over the pooled linear state-to-rate model. Pre-register training-only recording holdout prediction comparisons; do not use validation repeatedly.
- Replicate key conditional effects across individual recordings or by a second robust method and assess temporal nonstationarity. Distinguish direct causal claims from conditional observed-state predictive associations.
- Keep HAC/block analysis for serially correlated observations and carefully avoid differencing across recording boundaries. Use the stability/rollout checker before final submission.
```
