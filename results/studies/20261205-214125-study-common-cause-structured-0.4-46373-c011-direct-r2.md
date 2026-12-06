# Study: common-cause · `20261205-214125-study-common-cause-structured-0.4-46373-c011-direct-r2`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0531 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.013 | 0.013 | 0.800 | – | Observed one-step predictive structure is strongest for u1→u2 and u2→u3 after conditioning on the current observed state and recent target change, with Bonferroni-corrected HAC p-values 1.08e-21 and 9.98e-7. These are pr |
| 2 | 2 | 0.013 | 0.013 | 0.800 | – | A parsimonious linear drift predicts changes modestly better than persistence and a fixed quadratic alternative did not generalize better. The two reproducible cross-predictive relationships are u1→u2 and u2→u3, but thes |

## Discovery trace (lab notebook)

1 observations, 10 hypotheses (5 supported, 5 refuted), 10 tests, 3 decisions; 157 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 rows and validation 2 of 2500; all variables complete, dt=0.1, dimensionless. Ranges train u1[-2.99,2.50], u2[-2.50,3.63], u3[-1.06,1.28]. Mean within-recording lag-1 autocorrelations: u1 .994, u2 .994, u3 .966. Cross-lag correlations are substantial (u1→u2 | inconclusive |
| H1 | 1 | hypothesis | Predictive (not direct): current u1 contributes to predicting the next change in u2, conditional on the current observed state (u1,u2,u3) and the previous u2 change. · predicts: In a regression for Δu2(t+1), the HAC-adjusted coefficient on u1(t) is nonzero with two-sided p<0.0017 (Bonferroni control | inconclusive |
| H2 | 1 | hypothesis | Predictive (not direct): current u2 contributes to predicting the next change in u1, conditional on the current observed state and previous u1 change. · predicts: The HAC-adjusted coefficient on u2(t) in Δu1(t+1) is nonzero at p<0.0017 after six-link Bonferroni control. | inconclusive |
| H3 | 1 | hypothesis | Predictive (not direct): current u1 contributes to predicting the next change in u3, conditional on the current observed state and previous u3 change. · predicts: The HAC-adjusted coefficient on u1(t) in Δu3(t+1) is nonzero at p<0.0017 after six-link Bonferroni control. | inconclusive |
| H4 | 1 | hypothesis | Predictive (not direct): current u3 contributes to predicting the next change in u1, conditional on the current observed state and previous u1 change. · predicts: The HAC-adjusted coefficient on u3(t) in Δu1(t+1) is nonzero at p<0.0017 after six-link Bonferroni control. | inconclusive |
| H5 | 1 | hypothesis | Predictive (not direct): current u2 contributes to predicting the next change in u3, conditional on the current observed state and previous u3 change. · predicts: The HAC-adjusted coefficient on u2(t) in Δu3(t+1) is nonzero at p<0.0017 after six-link Bonferroni control. | inconclusive |
| H6 | 1 | hypothesis | Predictive (not direct): current u3 contributes to predicting the next change in u2, conditional on the current observed state and previous u2 change. · predicts: The HAC-adjusted coefficient on u3(t) in Δu2(t+1) is nonzero at p<0.0017 after six-link Bonferroni control. | inconclusive |
| T1 | 1 | test | tests H1 with `hac_edges.py`: u1->u2 coef=0.182582237 se=0.019080129 t=9.56923494 p=1.07699667e-21 | supported |
| T2 | 1 | test | tests H2 with `hac_edges.py`: u2->u1 coef=0.0389395124 se=0.0191142828 t=2.03719454 p=0.041630551 | refuted |
| T3 | 1 | test | tests H3 with `hac_edges.py`: u1->u3 coef=-0.00828778769 se=0.0183757826 t=-0.451016857 p=0.6519774 | refuted |
| T4 | 1 | test | tests H4 with `hac_edges.py`: u3->u1 coef=0.00948066489 se=0.0342069362 t=0.277156213 p=0.78166016 | refuted |
| T5 | 1 | test | tests H5 with `hac_edges.py`: u2->u3 coef=0.0966741958 se=0.0197616824 t=4.8920023 p=9.98152796e-07 | supported |
| T6 | 1 | test | tests H6 with `hac_edges.py`: u3->u2 coef=-0.0337544759 se=0.0352062212 t=-0.958764525 p=0.337677385 | refuted |
| H7 | 1 | hypothesis | A state-only linear drift model trained on two recordings predicts one-step changes in an unseen recording better than persistence. · predicts: Leave-one-recording-out pooled out-of-recording change R², averaged equally across u1,u2,u3, exceeds 0. | inconclusive |
| T7 | 1 | test | tests H7 with `cv_linear.py`: target_r2 u1=0.00115259032 u2=0.0120526255 u3=0.0226886294; mean_r2=0.0119646151 | supported |
| D1 | 1 | decision | Use the state-only linear drift model: it achieved mean held-out-by-recording change R² 0.01196, close to the provided training VAR benchmark, while nonlinear polynomial fits were weak and less stable in exploratory fits. The HAC screen supports predictive u1→u2 and u2→u3 relationships, but cannot e | inconclusive |
| D2 | 2 | decision | Episode 2 strategy: build on O1 and the prior conditional-increment screen rather than repeat the report. The observed increments are small, nearly uncorrelated across variables, while levels are highly persistent. The earlier observational tests do not identify direct causation, so I will look for  | inconclusive |
| H8 | 2 | hypothesis | Refinement of H7: a compact quadratic state-only drift model predicts next-step changes better than the linear drift model on an unseen recording. · predicts: Leave-one-recording-out mean R² for quadratic model minus the linear model is greater than 0. · refines H7 | inconclusive |
| T8 | 2 | test | tests H8 with `cv_quad.py`: linear_r2 u1=0.00115265234 u2=0.0120530283 u3=0.0226886819 mean=0.0119647875; quadratic_r2 u1=0.00101416844 u2=0.00977485434 u3=0.0202042677 mean=0.0103310968; delta -0.00165611983 | refuted |
| H9 | 2 | hypothesis | Refinement of H1: the u1-to-next-Δu2 predictive contribution generalizes across independent recordings after adjusting for current u2, u3 and previous Δu2. · predicts: Leave-one-recording-out mean change R² improvement from adding current u1 to that target-specific nuisance model is greater than 0.  | inconclusive |
| T9 | 2 | test | tests H9 with `cv_edge_u1_u2.py`: base_r2=0.000259499003 full_r2=0.0110712511 gain=0.0108117521 | supported |
| H10 | 2 | hypothesis | Refinement of H5: the u2-to-next-Δu3 predictive contribution generalizes across independent recordings after adjusting for current u1, u3 and previous Δu3. · predicts: Leave-one-recording-out mean change R² improvement from adding current u2 to that target-specific nuisance model is greater than 0.  | inconclusive |
| T10 | 2 | test | tests H10 with `cv_edge_u2_u3.py`: base_r2=0.0195406912 full_r2=0.0227138782 gain=0.00317318699 | supported |
| D3 | 2 | decision | The quadratic alternative failed to improve leave-one-recording-out prediction, so retain the parsimonious linear drift rather than spending terms on curvature. Independent recording holdouts did replicate incremental prediction for u1→Δu2 and u2→Δu3. These remain predictive findings: none of the te | inconclusive |

Sessions: [s01](20261205-214125-study-common-cause-structured-0.4-46373-c011-direct-r2/s01.md) · [s02](20261205-214125-study-common-cause-structured-0.4-46373-c011-direct-r2/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

System was observed in 3 independent training runs and 2 validation runs (2500 rows/run, dt=0.1); no missing values. Within-run lag-1 autocorrelation was very high for u1/u2 (~0.994) and high for u3 (~0.966). Do not infer edges from ordinary correlations.

Tested current-state conditional cross-prediction for the next increment using a within-run HAC regression (20 lags) with current observed state and previous target increment. Familywise p threshold was 0.0017 over six links. Supported predictive links: u1→u2 (coef 0.1826 derivative units; p=1.08e-21) and u2→u3 (coef 0.0967; p=9.98e-7). The other four failed this criterion. These are predictive associations only; observational tests did not eliminate unobserved common causes, so the direct graph is not identified.

Linear state-only drift model, fit on train, held-out-by-recording mean change R²=0.01196 (per target u1=.00115, u2=.01205, u3=.02269); submitted validation one-step R²=.0125, matching the stated VAR(1) benchmark. The model is 12 linear terms, stable in the truth-free check (10-step rollout change R²=.118; 3-SD push for 10 steps largest move .31 data range). Check and submission gave no evidence for graph correctness. For next episode, investigate direct-edge identification with stronger controls/alternative tests and consider whether a compact nonlinear model improves out-of-recording performance before adding terms. Workspace contains report.py, hac_edges.py, cv_linear.py, fit_model.py, model.py, equations.json, graph.json.

Episode 2: Leave-one-recording-out comparison found the specified quadratic drift worse than linear (mean R² 0.01033 vs 0.01196; delta -0.00166), so retain the linear equations. Held-out recordings confirmed incremental predictive R² gains of 0.01081 for adding u1 to Δu2 prediction, and 0.00317 for adding u2 to Δu3 prediction. Validation one-step R² remained 0.0125, equal to the VAR(1) reference. The direct graph remains unidentified: ranking these two predictive links above the others is not evidence that they are direct, as hidden common causes remain possible. All six directions are included at graded scores to avoid implying untested direct absences. The truth-free check reports 12 equation terms, rollout change R² 0.009 at one step and 0.118 at 10 steps, and 3-SD push movement at most 0.31 data range.
```
