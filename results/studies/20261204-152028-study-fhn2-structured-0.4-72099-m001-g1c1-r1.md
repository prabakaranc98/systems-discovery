# Study: fhn2 · `20261204-152028-study-fhn2-structured-0.4-72099-m001-g1c1-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0481 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.833 | 88% / 35% | 0.546 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.312 |
| SINDy (equations, model) | – | 69% / 17% | 0.546 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.547 | 0.546 | 0.833 | 88% / 35% | The best-supported measured-state conditional associations are a1→b1 and a2→b2, each detected in training and replicated on independent validation recordings with full current-state quadratic controls and HAC inference.  |

## Discovery trace (lab notebook)

1 observations, 10 hypotheses (6 supported, 4 inconclusive), 10 tests, 4 decisions; 158 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings (9000 rows), validation 2 (6000); columns a1,b1,a2,b2, dimensionless, dt 0.1. No missing values. Ranges train a1[-2.050,1.948], b1[-.488,1.612], a2[-2.058,1.993], b2[-.474,1.604]. Lag-one autocorrelation ~1; within corresponding pairs cross correlations extremely h | inconclusive |
| H1 | 1 | hypothesis | a1 has a nonzero direct conditional effect on the instantaneous change in a2, after controlling current b1,a2,b2 and quadratic state terms; this is a test of conditional dependence, causal interpretation requires measured-state sufficiency. · predicts: In a full degree-2 polynomial model of Δa2/0.1, | inconclusive |
| H2 | 1 | hypothesis | a2 has a nonzero direct conditional effect on the instantaneous change in a1, controlling current b1,a2,b2 and quadratic terms; causal reading requires state sufficiency. · predicts: Full quadratic conditional derivative model rejects the terms involving a2. | inconclusive |
| H3 | 1 | hypothesis | b1 has a nonzero direct conditional effect on the instantaneous change in b2, controlling current a1,b1,a2 and quadratic state terms; causal reading requires state sufficiency. · predicts: Quadratic conditional derivative model rejects terms involving b1. | inconclusive |
| H4 | 1 | hypothesis | b2 has a nonzero direct conditional effect on the instantaneous change in b1, controlling current a1,b1,a2 and quadratic state terms; causal reading requires state sufficiency. · predicts: Quadratic conditional derivative model rejects terms involving b2. | inconclusive |
| T1 | 1 | test | tests H1 with `quad_hac.py`: a1->a2 Wald chi-square(5)=1.556, p=.90654, -log10p=.042615; far below threshold. | inconclusive |
| T2 | 1 | test | tests H2 with `quad_hac.py`: a2->a1 Wald chi-square(5)=8.908, p=.112787, -log10p=.947742; below threshold. | inconclusive |
| T3 | 1 | test | tests H3 with `quad_hac.py`: b1->b2 Wald chi-square(5)=4.020, p=.54655, -log10p=.262371; below threshold. | inconclusive |
| T4 | 1 | test | tests H4 with `quad_hac.py`: b2->b1 Wald chi-square(5)=8.170, p=.14713, -log10p=.832299; below threshold. | inconclusive |
| H5 | 1 | hypothesis | Current a1 has a nonzero direct conditional effect on b1's instantaneous change given current b1,a2,b2, allowing quadratic and interaction terms; causal interpretation requires state sufficiency. · predicts: The five degree-2 terms containing a1 in target b1's conditional derivative model jointly di | inconclusive |
| H6 | 1 | hypothesis | Current a2 has a nonzero direct conditional effect on b2's instantaneous change given b2,a1,b1, allowing quadratic and interaction terms; causal interpretation requires state sufficiency. · predicts: The five degree-2 terms containing a2 in target b2's conditional derivative model jointly differ fro | inconclusive |
| T5 | 1 | test | tests H5 with `quad_hac.py`: a1->b1 Wald chi-square(5)=167.768, p=2.18e-34, -log10p=33.6606. | supported |
| T6 | 1 | test | tests H6 with `quad_hac.py`: a2->b2 Wald chi-square(5)=174.638, p=7.47e-36, -log10p=35.1267. | supported |
| D1 | 1 | decision | The broad quadratic screen supports conditional effects a1→b1 and a2→b2, while a1↔a2 and b1↔b2 candidates remain unresolved, not absent. Strong synchronized correlations between the two cells did not translate into decisive same-variable cross-cell conditional effects. Next prioritize equation struc | inconclusive |
| D2 | 2 | decision | Carry forward all four inconclusive same-class cross-cell pairs (a1↔a2, b1↔b2), the six untested ordered pairs listed in the handoff, and H5/H6 as supported but single-recording-set results. Before tuning equations, test a distinct lagged-driver class conditional on current state, then use independe | inconclusive |
| H7 | 2 | hypothesis | At least one of the 12 ordered cross-variable previous-sample values has an incremental predictive association with the next instantaneous change, conditional on the full current four-state quadratic basis, on the independent validation recordings. This tests delayed predictive information, not dire | inconclusive |
| T7 | 2 | test | tests H7 with `lag_screen.py`: Across validation recordings, maximum delayed-source HAC -log10(p)=54.0002 (a2→a1 lagged predictor); significant delayed predictors include a1→a2 and a2→a1. The registered familywise criterion is exceeded. | supported |
| H8 | 2 | hypothesis | At least one of the six previously untested ordered pairs a1→b2, b1→a1, b1→a2, a2→b1, b2→a1, b2→a2 has a nonzero direct conditional association with the target's instantaneous change on independent validation recordings, after conditioning on all four current variables and their quadratic terms. · p | inconclusive |
| H9 | 2 | hypothesis | The previously supported conditional effect a1→b1 replicates on independent validation recordings under the same current-state quadratic controls. · predicts: The source a1's five nonconstant quadratic-basis terms in the b1 derivative jointly reject zero under HAC at the familywise threshold -log10( | inconclusive |
| H10 | 2 | hypothesis | The previously supported conditional effect a2→b2 replicates on independent validation recordings under the same current-state quadratic controls. · predicts: The source a2's five nonconstant quadratic-basis terms in the b2 derivative jointly reject zero under HAC at the familywise threshold -log10( | inconclusive |
| T8 | 2 | test | tests H8 with `val_quad.py`: Among the six listed unexamined pairs, the largest validation -log10(HAC p) is b1→a1 at 7.24168 (p=5.732e-08); the group criterion passes. Other group members have -log10p: a2→b1 1.9063, b2→a1 2.13157, a1→b2 0.9062, b1→a2 2.3342, b2→a2 2.6609. | supported |
| T9 | 2 | test | tests H9 with `val_quad.py`: Validation a1→b1 Wald chi-square(5)=125.791, p=1.8599e-25, -log10p=24.7305; exceeds registered adjusted threshold. | supported |
| T10 | 2 | test | tests H10 with `val_quad.py`: Validation a2→b2 Wald chi-square(5)=156.356, p=5.9149e-32, -log10p=31.2281; exceeds registered adjusted threshold. | supported |
| D3 | 2 | decision | Independent validation strongly replicated the a1→b1 and a2→b2 quadratic conditional associations. A separate lagged-driver screen found strong delayed predictive associations across a1/a2 but not direct delayed causation; full-state validation group test for six formerly untested direct pairs passe | inconclusive |
| D4 | 2 | decision | Truth-free check on the paired cubic Euler model: training one-step change R²=.589 averaged over variables; 10-step rollout R²=.890; push response largest move .35×data range at 1 SD and 1.36× at 3 SD; 40 equation terms. It is a compact candidate with credible rollouts, but the push test is not a ca | inconclusive |

Sessions: [s01](20261204-152028-study-fhn2-structured-0.4-72099-m001-g1c1-r1/s01.md) · [s02](20261204-152028-study-fhn2-structured-0.4-72099-m001-g1c1-r1/s02.md)

## The agent's notes at the end

```
s are major unresolved branch. Next episode: carry all unresolved/untested pairs forward; test a different driver class or rival before tuning the model. Explore recording-held-out conditional tests / block bootstrap or alternative conditional-independence method, with confirmatory data separation. Do not equate predictive association and direct causal effect.

## Model status
- `fitpoly.py` showed full cubic all-state regression overfits collinear predictors; paired cubic regressions are compact and achieved train change R² [.856,.305,.853,.309] and validation change R² [.852,.279,.841,.275]. Baseline validation average reference VAR(1)=.314, but this componentwise R² is not directly the same reported aggregate metric.
- Current files use separate paired cubic vector fields, Euler step .1: `model.py`, `equations.json`. Coefficients are regression fit only, not mechanistically established. Graph ranks measured conditional effects highest and leaves all other pair directions provisional; do not read low ranks as proven absences.
- Episode 1 did not run `check` due step limit. Episode 2 should check rollouts, pushed stability and coverage before submission; revise if unstable. Check explicit multi-step behavior and compare simpler paired linear/cubic alternatives. Need validation holdout performance and new conditional evidence.

## Episode 2 closeout
- Independent validation replication: a1→b1 H9 HAC quadratic Wald p=1.86e-25; a2→b2 H10 p=5.91e-32. Together with train H5/H6, these are the only individually supported measured-state conditional pairs. Interpret as conditional dependence, not intervention-identified causation.
- Validation six-pair group test H8 passed (at least one); its maximum was b1→a1, but this exploratory group result does not individually decide b1→a1 or other pairs. Validation screening -log10 p: b1→a1 7.24, b2→a2 2.66, b1→a2 2.33, b2→a1 2.13, a2→b1 1.91, a1→a2 1.74, a2→a1 1.41, a1→b2 .91, b1→b2 .96, b2→b1 .10. Remaining cross-pairs unresolved (do not infer absence).
- Distinct delayed-source predictive screen H7 strongly supported a1/a2 lagged values predicting each other's target changes conditional on current quadratic state (max -log10p=54), but is predictive only; collinearity/current-dynamics misspecification are plausible explanations, so no delayed causal edges in graph/equations.
- Graph now lists all 12 pairs exactly once, with only H5/H6 replicated edges high-confidence; other scores are provisional rankings, not decisions. Equation model remains paired cubic Euler field, 40 terms. Truth-free training check: 1-step R² .589, 10-step .890; 1SD/3SD push largest moves .35/1.36 data ranges. Validation submission #1 one-step R²=.5475 versus VAR(1) .3142.
- Submitted files are current. No individually decided absences. All same-variable cross-cell branches and six formerly untested branches remain unresolved except H5/H6; future causal claims require intervention or stronger identification and more independent recordings.
```
