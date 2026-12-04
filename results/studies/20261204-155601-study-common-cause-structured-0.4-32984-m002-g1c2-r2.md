# Study: common-cause · `20261204-155601-study-common-cause-structured-0.4-32984-m002-g1c2-r2`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0442 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.013 | 0.013 | 0.800 | – | The system is weakly predictable one step ahead from its current observed state. Conditional one-step changes show reproducible positive associations u1→u2 and u2→u3, so these are the best-supported cross-variable links. |
| 2 | 2 | 0.013 | 0.013 | 0.800 | – | The best-supported observed direct effects are positive u1→u2 and u2→u3: both were conditionally associated in training and replicated with positive coefficients and HAC p<0.01 in independent validation recordings. The o |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (5 supported, 1 inconclusive), 6 tests, 1 decisions; 145 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Three independent training recordings (2500 points each) and two validation recordings (2500 each), dt=0.1. All variables dimensionless, no missing values. Train ranges u1 [-2.992,2.498], u2 [-2.500,3.625], u3 [-1.061,1.277]. Strong lag-1 autocorrelations [0.995,0.995,0.967]; cross correlations high | inconclusive |
| H1 | 1 | hypothesis | u1 directly positively drives u2 over one time step, conditional on u2, u3 and own nonlinear state effects. · predicts: In a regression of u2's one-step change on current u1,u2,u3 (including squared and cubic own-state terms), the coefficient on u1 is positive with HAC autocorrelation-robust p<0.01. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: u1 coefficient 0.0192813 change units per state unit; HAC SE 0.00257060, t=7.50070, two-sided p=7.07791e-14 | supported |
| H2 | 1 | hypothesis | u2 directly positively drives u3, conditional on all three current states and their nonlinear marginal effects. · predicts: The coefficient of current u2 in the regression for the u3 one-step change is positive with autocorrelation-robust p<0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: For u3 change, linear u2 coefficient=0.00693362, HAC SE=0.00257871, t=2.68879, p=0.00718703. | supported |
| H3 | 1 | hypothesis | A linear current-state change model trained on the three training runs predicts validation one-step changes better than a nonlinear cubic-interaction model and achieves positive mean R² above 0.01. · predicts: On two held-out validation runs, linear model mean per-variable one-step change R² exceeds | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Validation per-variable R²=[0.00210055, 0.01440542, 0.02096254], mean=0.0124895. | supported |
| H4 | 2 | hypothesis | At least one of the four previously unaddressed cross-variable directions (u1→u3, u2→u1, u3→u1, u3→u2) has a nonzero direct linear effect on the target's one-step change, conditional on all three current states and cubic marginal state controls. · predicts: A joint HAC Wald test of the four correspo | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: W=4.12915, chi-square(4) p=0.388809; individual p: u2→u1 0.320901, u3→u1 0.233662, u3→u2 0.547676, u1→u3 0.394066. | inconclusive |
| H5 | 2 | hypothesis | The u1→u2 effect supported in training replicates as a positive direct linear effect on u2's one-step change in the two held-out validation recordings, conditional on current states and cubic/pairwise controls. · predicts: The validation-only HAC two-sided p-value for the u1 coefficient in the u2 ch | inconclusive |
| H6 | 2 | hypothesis | The u2→u3 effect supported in training replicates as a positive direct linear effect on u3's one-step change in the two held-out validation recordings, conditional on current states and cubic/pairwise controls. · predicts: The validation-only HAC two-sided p-value for the u2 coefficient in the u3 ch | inconclusive |
| T5 | 2 | test | tests H5 with `replicate.py`: Validation u1→u2 coefficient 0.0157269, HAC SE 0.00281646, t=5.58392, p=2.47613e-08 (positive). | supported |
| T6 | 2 | test | tests H6 with `replicate.py`: Validation u2→u3 coefficient 0.00992258, HAC SE 0.00299679, t=3.31106, p=0.000936033 (positive). | supported |
| D1 | 2 | decision | Independent validation-only HAC replication supports the previously proposed positive u1→u2 and u2→u3 effects (H5/H6). The four remaining arrows have a non-significant joint screen (H4), which is inconclusive rather than evidence of absence. I will retain the linear one-step-change model (the earlie | inconclusive |

Sessions: [s01](20261204-155601-study-common-cause-structured-0.4-32984-m002-g1c2-r2/s01.md) · [s02](20261204-155601-study-common-cause-structured-0.4-32984-m002-g1c2-r2/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

## What was learned
- Data report established 3 train and 2 validation independent recordings, each 2500 rows, dt=0.1, no missing entries. Variables were dimensionless and highly autocorrelated; cross-correlations alone could not identify causal direction.
- OLS on one-step changes with cubic state terms and pairwise interactions, using within-recording differences and HAC lag 20, found positive conditional linear effects u1->u2 (change coefficient 0.01928, p=7.08e-14) and u2->u3 (0.006934, p=0.00719). These are conditional associations, not decisive intervention-level causality; hidden drivers/measurement error remain plausible.
- A linear change-on-current-state model gave validation per-variable R² [0.00210, 0.01441, 0.02096], mean 0.01249, equal to the stated VAR(1) reference. Cubic and interaction regressions underperformed (mean validation R² ~0.0087-0.0094), so use the linear model for prediction.
- Check reported 1-step training change R² .009, 10-step rollout R² .118, push response stable (largest move 0.20 and 0.31 ranges at 1 SD and 3 SD), 12 terms. It flagged 9 graph entries for 6 expected ordered pairs because self loops were included; in the next episode use only six off-diagonal directed pairs unless the schema explicitly supports self-loops.
- Submission #1 achieved validation one-step R² 0.0125, matching baseline VAR(1). No validation improvement demonstrated.

## Next work
Retain the notebook evidence, but improve edge robustness with independent-run estimates or a blocked/residual-permutation test and explicitly distinguish evidence for a nonzero conditional effect from proof of direct causation. Validate graph schema by using six non-self pairs. Compare regularized/shrunk linear models, perhaps modest smoothing/lag features only if evaluated on held-out recordings. Keep one-step validation as the objective and avoid high-order polynomials without held-out gain.
```
