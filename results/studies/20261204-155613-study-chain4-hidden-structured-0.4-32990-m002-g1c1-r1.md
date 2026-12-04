# Study: chain4-hidden · `20261204-155613-study-chain4-hidden-structured-0.4-32990-m002-g1c1-r1`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0367 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.750 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.020 | 0.011 | 0.750 | – | The observed dynamics are best approximated for one-step prediction by a compact linear derivative VAR fitted to finite differences; conditional quadratic HAC tests support u3→u2, u2→u1, and u1→u2. Remaining ordered pair |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (4 supported, 4 refuted), 8 tests, 1 decisions; 126 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train/validation each consist of independent recordings (3×2500 and 2×2500), sampled every 0.1 time units. All three dimensionless quantities are positive with no missing values; u1 range 0.756–2.864 train, u2 0.001–2.118, u3 0.001–1.027. Lagged level correlations are persistent (lag 1 diagonal-like | inconclusive |
| H1 | 1 | hypothesis | u1 directly drives the instantaneous dynamics of u3 after conditioning on u2, u3, and quadratic state dependence. · predicts: In a quadratic derivative regression for du3/dt, the joint coefficients on u1, u1^2, u1*u2, and u1*u3 are nonzero beyond serially correlated residual variation. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Wald chi-square=9.6832, df=4, HAC p=0.04612; coefficients [u1,u1^2,u1*u2,u1*u3]=[0.2572,-0.0518,-0.0505,-0.0507]. | refuted |
| H2 | 1 | hypothesis | u3 directly drives u2's instantaneous dynamics, conditional on u1, u2 and quadratic state terms. · predicts: The block of u3, u3^2, u1*u3, and u2*u3 coefficients in a quadratic regression for du2/dt has a HAC Wald p-value below 0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Wald chi-square=104.8830, df=4, HAC p=8.97e-22; coefficients [u3,u3^2,u1*u3,u2*u3]=[0.0452,-0.1061,0.0231,-0.3249]. | supported |
| H3 | 1 | hypothesis | Quadratic state dependence improves out-of-recording one-step change prediction over a linear state model. · predicts: Leave-one-recording-out average R² for quadratic polynomial derivative regression exceeds that of linear derivative regression. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Linear LOO R²=0.0162691; quadratic LOO R²=0.0154524; difference=-0.00081676. | refuted |
| H4 | 1 | hypothesis | u2 directly influences the dynamics of u1, conditional on u1, u3 and quadratic state dependence. · predicts: A joint HAC test of u2, u2^2, u1*u2 and u2*u3 terms in the du1/dt model rejects the zero block. | inconclusive |
| T4 | 1 | test | tests H4 with `test_h4.py`: Wald chi-square=48.4564, df=4, HAC p=7.58e-10; coefficients [u2,u2^2,u1*u2,u2*u3]=[0.0510,0.0906,-0.0418,0.1476]. | supported |
| H5 | 2 | hypothesis | u1 directly influences u2's instantaneous dynamics conditional on all observed states and quadratic state terms. · predicts: A HAC Wald joint test of u1, u1^2, u1*u2, and u1*u3 coefficients in du2/dt will have p<0.01. | inconclusive |
| H6 | 2 | hypothesis | u2 directly influences u3's instantaneous dynamics conditional on all observed states and quadratic state terms. · predicts: A HAC Wald joint test of u2, u2^2, u1*u2, and u2*u3 coefficients in du3/dt will have p<0.01. | inconclusive |
| H7 | 2 | hypothesis | u3 directly influences u1's instantaneous dynamics conditional on all observed states and quadratic state terms. · predicts: A HAC Wald joint test of u3, u3^2, u1*u3, and u2*u3 coefficients in du1/dt will have p<0.01. | inconclusive |
| T5 | 2 | test | tests H5 with `screen_edges.py`: u1->u2 chi2=23.3325923 pvalue=0.00010865296664 coeff=[0.06783021807015266, -0.019728050829677126, -0.07669065115595193, 0.0230834052207061] | supported |
| T6 | 2 | test | tests H6 with `screen_edges.py`: u2->u3 chi2=12.0446715 pvalue=0.0170221498377 coeff=[0.017855485102079502, 0.030510229098681115, -0.050514231554554936, 0.21740823167805465] | refuted |
| T7 | 2 | test | tests H7 with `screen_edges.py`: u3->u1 chi2=5.75626536 pvalue=0.218104949917 coeff=[-0.10252174692316786, 0.20942526908239312, -0.14497725665911665, 0.14761178301601174] | refuted |
| H8 | 2 | hypothesis | A ridge-regularized linear state-to-change model predicts one-step changes better across held-out recordings than ordinary least squares linear state-to-change regression. · predicts: Leave-one-recording-out average per-variable R² difference (ridge minus OLS), with ridge alpha selected on the train | inconclusive |
| T8 | 2 | test | tests H8 with `ridge_cv.py`: mean_ols=0.01626913415094391 mean_ridge=0.016325388160116267 difference=5.6254009172355957e-05; selected alpha=100 in all folds | supported |
| D1 | 2 | decision | Keep the compact linear derivative VAR for prediction and retain every ordered pair in graph.json. Conditional quadratic screening adds a supported u1→u2 association, while the quadratic model failed LOO prediction comparison and the ridge advantage was practically negligible. Rank all six edges by  | inconclusive |

Sessions: [s01](20261204-155613-study-chain4-hidden-structured-0.4-32990-m002-g1c1-r1/s01.md) · [s02](20261204-155613-study-chain4-hidden-structured-0.4-32990-m002-g1c1-r1/s02.md)

## The agent's notes at the end

```
autocorrelated, so pooled level correlations are not causal evidence.
- H1 tested u1→u3 using quadratic finite-difference regression and HAC lag-10 joint Wald. p=0.0461, which misses the preregistered 0.01 threshold: not supported (this is not evidence that the edge is absent).
- H2 tested u3→u2 in the same way. p=8.97e-22, supporting conditional dependence/edge as an observational inference. The coefficient block was [u3, u3², u1*u3, u2*u3]=[0.0452,-0.1061,0.0231,-0.3249]. Hidden causes and measurement artifacts are not excluded.
- H3 compared linear and quadratic derivative regressions using leave-one-recording-out prediction. Linear average R²=0.01627; quadratic=0.01545 (difference -0.000817), so the quadratic expansion did not improve held-out recording prediction.
- H4 tested u2→u1 with HAC quadratic finite-difference regression. p=7.58e-10, supporting conditional dependence/edge as an observational inference. Block coefficients [u2,u2²,u1*u2,u2*u3]=[0.0510,0.0906,-0.0418,0.1476].
- A linear derivative VAR fitted on train data was saved in model.py/equations.json. `check` found training one-step change R²=0.027 and 10-step rollout change R²=0.128; pushes were stable (maximum 0.21 data range at 3 SD, over 10 steps). These are training-only checks, not validation evidence.

## Next episode agenda
- Start by reading the Strategy in playbook.md, then check whether the saved submission was accepted/what the brief reports.
- Probe remaining directed edges with preregistered tests. Distinguish failure to pass p<0.01 from evidence of absence; do not omit an edge without testing absence.
- Try robust ways of predicting one-step changes from measured state (e.g. regularized linear, smooth/nonlinear basis with recording-held-out CV); noisy finite differences make highly expressive fits dangerous. Derivative coefficients from quadratic regressions identify association, not structural equations.
- For model selection, use train recordings as folds and check both one-step changes and multi-step stability; reserve validation for the harness submission.

## Episode 2 update
- Screening the remaining directed pairs with the same conditional quadratic finite-difference/HAC procedure supported u1→u2 (p=1.09e-4; H5). u2→u3 (p=0.0170; H6) and u3→u1 (p=0.218; H7) did not meet the preregistered 0.01 existence criterion. These failures are not proof of absence.
- A nested-ish, very small-sample leave-one-recording-out ridge comparison yielded a tiny positive R² difference over OLS, +5.63e-5 (H8); the predictive benefit is negligible and unstable, so retain the all-training OLS linear dynamics for the submitted one-step model. Quadratic terms did not help recording-held-out prediction (H3).
- Graph lists all six directed pairs (none omitted), ranking conditional evidence: strongest u3→u2, u2→u1, u1→u2; weaker/nonconfirmed u2→u3, u1→u3, u3→u1. Statistical conditional dependence is not proof of structural causation; hidden causes and measurement noise remain possible.
```
