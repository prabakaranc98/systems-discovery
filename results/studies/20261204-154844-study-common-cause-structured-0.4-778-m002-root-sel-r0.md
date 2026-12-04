# Study: common-cause · `20261204-154844-study-common-cause-structured-0.4-778-m002-root-sel-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0606 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.013 | 0.013 | 0.800 | – | A simple linear drift is the best-supported predictive model: u1 has a positive conditional effect on Δu2 and u2 a positive conditional effect on Δu3; linear self-restoring terms are also prominent in the screen. All nin |
| 2 | 2 | 0.013 | 0.013 | 0.800 | – | The strongest supported cross-variable conditional directions are u1→u2 and u2→u3: both effects are positive and robust to HAC bandwidth changes. Each variable also has a supported negative self-predictive term. The four |

## Discovery trace (lab notebook)

1 observations, 12 hypotheses (7 supported, 1 refuted, 4 inconclusive), 12 tests, 2 decisions; 206 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train: 3 independent recordings ×2500 samples; validation 2×2500; dt=0.1. No missing values, all variables dimensionless. Training ranges u1[-2.992,2.498], u2[-2.500,3.625], u3[-1.061,1.277]; lag-one autocorrelations by recording are high (u1 .992-.997, u2 .990-.997, u3 .962-.969). State-at-t correl | inconclusive |
| H1 | 1 | hypothesis | The observed dynamics have reproducible state-dependent drift beyond persistence, with nonlinear self/cross terms potentially relevant; polynomial feature regression should predict held-out recording increments better than zero drift. · predicts: Leave-one-recording-out mean increment R² of degree-3 | inconclusive |
| T1 | 1 | test | tests H1 with `fit.py`: LOO recording polynomial ridge increment R²: degree 1 0.011953; degree 2 0.010314; degree 3 0.008643; degree 4 -0.000150. Pre-registered statistic for degree 3 was 0.008643. | refuted |
| H2 | 1 | hypothesis | u1 directly drives u2 with a positive linear contribution to its one-step change, conditional on current u2 and u3. · predicts: In the pooled within-recording regression Δu2 ~ intercept(recording)+u1+u2+u3, the HAC-adjusted two-sided p-value for the u1 coefficient is below 0.01 and the coefficient i | inconclusive |
| T2 | 1 | test | tests H2 with `hac.py`: For Δu2, conditional u1 coefficient 0.0181223, HAC SE 0.0018595, z=9.7457, two-sided p=1.9252e-22. | supported |
| H3 | 1 | hypothesis | u2 directly drives u3 positively, conditional on u1 and current u3. · predicts: The HAC-adjusted two-sided p-value for u2 in pooled Δu3 ~ recording intercepts + u1+u2+u3 is below 0.01, with positive coefficient. | inconclusive |
| T3 | 1 | test | tests H3 with `allhac.py`: For Δu3, conditional u2 coefficient 0.0096673, HAC SE 0.0018641, z≈5.19, two-sided p=2.1482e-07. Per-recording estimates are 0.00988, 0.00886, 0.01124, all positive. | supported |
| H4 | 1 | hypothesis | A simple linear state-dependent drift model generalizes across runs and predicts one-step changes better than persistence. · predicts: Leave-one-recording-out linear regression on state predicts pooled held-out increments with R² greater than 0.005. | inconclusive |
| T4 | 1 | test | tests H4 with `linear_cv.py`: Pooled leave-one-recording-out linear increment R²=0.0119527201, just above the baseline persistence prediction of zero; pooled fitted increment intercept [-0.00076135, 0.00146643, -0.00115082] and slope rows by target printed by script. | supported |
| D1 | 1 | decision | Use a parsimonious pooled linear change model: it slightly but reproducibly predicts held-out-run increments (LOO R²≈0.012), while polynomial extensions and added lags did not improve. Rank u1→u2 and u2→u3 highest based on supported HAC tests, while acknowledge that observational conditioning cannot | inconclusive |
| H5 | 2 | hypothesis | u2 directly contributes a nonzero linear term to the conditional one-step change in u1, given all three current observed states. · predicts: The two-sided Newey-West HAC p-value for the u2 coefficient in the Δu1 regression is below 0.01. | inconclusive |
| H6 | 2 | hypothesis | u3 directly contributes a nonzero linear term to the conditional one-step change in u2, given all three current observed states. · predicts: The two-sided Newey-West HAC p-value for the u3 coefficient in the Δu2 regression is below 0.01. | inconclusive |
| H7 | 2 | hypothesis | u1 directly contributes a nonzero linear term to the conditional one-step change in u3, given all three current observed states. · predicts: The two-sided Newey-West HAC p-value for the u1 coefficient in the Δu3 regression is below 0.01. | inconclusive |
| H8 | 2 | hypothesis | u3 directly contributes a nonzero linear term to the conditional one-step change in u1, given all three current observed states. · predicts: The two-sided Newey-West HAC p-value for the u3 coefficient in the Δu1 regression is below 0.01. | inconclusive |
| T5 | 2 | test | tests H5 with `screening.py`: u2->u1 coef=0.00330580245008 se=0.00205245504401 p=0.107254357606 | inconclusive |
| T6 | 2 | test | tests H6 with `screening.py`: u3->u2 coef=-0.00356944211018 se=0.0035164365229 p=0.31007071382 | inconclusive |
| T7 | 2 | test | tests H7 with `screening.py`: u1->u3 coef=-0.000789545563549 se=0.00176703286032 p=0.655005053729 | inconclusive |
| T8 | 2 | test | tests H8 with `screening.py`: u3->u1 coef=0.000896026396469 se=0.00368635173554 p=0.807954348218 | inconclusive |
| D2 | 2 | decision | Retain the linear-in-state increment model because it is the only model with previously demonstrated whole-recording generalization and its validation R² from submission 1 (.0125) was modest. In this episode, screen the four remaining directed pairs using the same conditional HAC regression for comp | inconclusive |
| H9 | 2 | hypothesis | The positive conditional u1→u2 association from H2 is robust to a substantially different Newey-West bandwidth choice. · predicts: The largest two-sided HAC p-value among bandwidths 10, 100, and 200 for u1's Δu2 coefficient is below 0.01. · refines H2 | inconclusive |
| H10 | 2 | hypothesis | The positive conditional u2→u3 association from H3 is robust to a substantially different Newey-West bandwidth choice. · predicts: The largest two-sided HAC p-value among bandwidths 10, 100, and 200 for u2's Δu3 coefficient is below 0.01. · refines H3 | inconclusive |
| T9 | 2 | test | tests H9 with `robust_hac.py`: u1->u2 p-values at L=10,100,200 are 3.34137428947e-21, 2.48984543938e-24, 9.53511859556e-24; max_p=3.34137428947e-21. | supported |
| T10 | 2 | test | tests H10 with `robust_hac.py`: u2->u3 p-values at L=10,100,200 are 2.54194460605e-06, 1.33726105037e-07, 1.38735632034e-07; max_p=2.54194460605e-06. | supported |
| H11 | 2 | hypothesis | Each observed variable has a nonzero conditional self-effect on its own next-step change after controlling for the other observed states. · predicts: The largest two-sided Newey-West HAC p-value among the three diagonal state coefficients is below 0.01. | inconclusive |
| T11 | 2 | test | tests H11 with `self_hac.py`: Diagonal coefficients/p-values: u1→u1=-0.00743075, p=1.74429908774e-05; u2→u2=-0.0191080, p=7.20404605918e-22; u3→u3=-0.0445834, p=2.06682265207e-43; max p=1.74429908774e-05. | supported |
| H12 | 2 | hypothesis | Excluding four weak cross-variable terms (u2→u1, u3→u1, u3→u2, u1→u3) while retaining the three self terms and supported links u1→u2 and u2→u3 improves whole-recording generalization over the full linear increment model. · predicts: The leave-one-recording-out pooled increment R² difference (sparse  | inconclusive |
| T12 | 2 | test | tests H12 with `sparse_cv.py`: full_LOO_R2=0.0119527200762 sparse_LOO_R2=0.0121402511402 difference=0.00018753106402 | supported |

Sessions: [s01](20261204-154844-study-common-cause-structured-0.4-778-m002-root-sel-r0/s01.md) · [s02](20261204-154844-study-common-cause-structured-0.4-778-m002-root-sel-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 handoff (final episode; variables u1,u2,u3; dt=0.1)

## Learned about this system
- Data report O1: 3 train runs and 2 validation runs, 2500 samples each, no missing values, dimensionless; strong lag-one autocorrelation (.99-ish u1/u2 and .96-ish u3). The correct split is by recording.
- Conditional increment regression with recording intercepts and HAC(50) supports positive u1→u2 (coef .01812 per sample; p=1.93e-22) and positive u2→u3 (.00967; p=2.15e-7). Both remain significant with HAC bandwidths 10, 100, 200 (H9/H10).
- Conditional self terms are negative and significant for all variables (H11, max HAC p=1.74e-5); likely mean-reversion terms, but observational data cannot eliminate measurement error or hidden causes.
- Screen of other cross-pairs: u2→u1 coef .00331, p=.107; u3→u2 -.00357, p=.310; u1→u3 -.00079, p=.655; u3→u1 .00090, p=.808. H5–H8 are inconclusive, not evidence of absence. Keep them listed at low confidence, not omitted.
- A full linear increment model gave LORO R²=.01195 and submission #1 validation R²=.0125 (equal to VAR(1) reference). Training check showed stable short rollouts (1-step change R²=.009; 10-step=.118; pushes of 3 SD moved at most .31 data range).
- Late test H12: a restricted linear model retaining diagonal terms and supported u1→u2/u2→u3 terms improved three-fold LORO R² by .0001875 (full .0119527, restricted .0121403). This is small and only 3 folds, but the restriction aligns with the graph screen. Current submitted model was still the full linear model, and submission #2 also scored validation R²=.0125. If another episode/follow-up is possible, fit the restricted coefficients on all training data and compare on an untouched validation set before replacing the full model.
- Best interpretation: u1→u2 and u2→u3 are the strongest supported observed conditional directions; observational conditional coefficients are not proof of intervention causality. Hidden/unobserved drivers remain possible.

## What to try next
- If further data/episodes are available, independently replicate directions in additional runs, use interventions or a latent-state/errors-in-variables model, and test whether the tiny sparse-vs-full CV difference survives more run-level folds.
- Preserve recording boundaries; do not use random row splits or difference across recordings. Avoid interpreting nonsignificant coefficients as proven absent.
```
