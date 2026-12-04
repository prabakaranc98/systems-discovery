# Study: chain4-hidden · `20261204-154856-study-chain4-hidden-structured-0.4-771-m002-m001-g2c2-sel-r1`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0412 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.688 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.020 | 0.011 | 0.688 | – | The observed state supports a compact linear derivative model, but predicts changes only weakly. Recording-held-out evidence supports incremental predictive information from u2 to u1 (H3) and, in an exploratory four-edge |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (4 supported, 2 refuted), 6 tests, 3 decisions; 113 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 2500-step recordings, validation 2x2500; dt=0.1, all dimensionless, no missing values. Train ranges u1 [0.756,2.864], u2 [0.001,2.118], u3 [0.001,1.027]. Strong lag-1 autocorrelation (.983-.993) means raw lag correlations are confounded by persistence; source-target lag-1 cor | inconclusive |
| H1 | 1 | hypothesis | The observed state at time t contains repeatable information about the next change beyond persistence, such that a compact state-only dynamical model predicts held-out recordings. · predicts: Leave-one-recording-out predictions of Δu1,Δu2,Δu3 from current u values will have pooled change R² > 0.01 c | inconclusive |
| H2 | 1 | hypothesis | u1 and u2 each directly contribute to the other's observed next-step dynamics, beyond the other currently observed quantities. · predicts: In leave-one-recording-out prediction of Δu1 and Δu2, removing all degree-2 basis terms involving the proposed source reduces held-out change R² by more than 0.0 | inconclusive |
| T1 | 1 | test | tests H2 with `test_H2.py`: Held-out change-R² gains: u2->u1=0.00914523; u1->u2=-0.000996015; minimum=-0.000996015. | refuted |
| T2 | 1 | test | tests H1 with `test_H1.py`: Pooled LOO change R²=0.0156256; targets [0.0166421, 0.0170427, 0.0126587]. | supported |
| H3 | 1 | hypothesis | Current u2 provides incremental predictive information about the next change in u1, conditional on u1 and u3. · predicts: The degree-2 state model improves held-out Δu1 R² by more than 0.005 over a model dropping all u2 terms. · refines H1 | inconclusive |
| T3 | 1 | test | tests H3 with `test_H2.py`: For Δu1, full-model LOO R²=0.0166421 versus drop-u2 R²=0.00749686; incremental gain=0.00914523. | supported |
| H4 | 1 | hypothesis | Adding quadratic and pairwise interaction terms to a linear derivative model yields a meaningful cross-recording improvement in predicting observed changes. · predicts: LOO pooled change R² for the degree-2 model exceeds the linear model by more than 0.002. · refines H1 | inconclusive |
| T4 | 1 | test | tests H4 with `test_H4.py`: Linear LOO change R²=0.0168205; degree-2 LOO R²=0.0156256; difference=-0.00119490. | refuted |
| D1 | 1 | decision | Use a linear state-to-derivative model: it marginally outperformed degree-2 terms in leave-one-recording-out prediction, while overall gains are small. Treat u2→u1 as supported only as a predictive edge; do not infer the reverse edge. Keep untested graph pairs ranked as unresolved, and label equatio | inconclusive |
| H5 | 2 | hypothesis | At least one of the four previously unaddressed source-target pairs (u1→u3, u2→u3, u3→u1, u3→u2) provides repeatable incremental prediction of the target's next observed change beyond the other current observed variables. · predicts: The largest pooled leave-one-recording-out change-R² gain from rem | inconclusive |
| T5 | 2 | test | tests H5 with `test_H5.py`: LOO gains: u1→u3=-0.00007447, u2→u3=0.00049672, u3→u1=0.00067554, u3→u2=0.01426142; max=0.01426142. | supported |
| D2 | 2 | decision | Continue from the prior state rather than repeat the data report. The unaddressed-edge screen shows a large recording-held-out u3→u2 predictive gain in a linear model, while the other three are small; treat this as predictive evidence only. First validate the inherited corrected linear implementatio | inconclusive |
| H6 | 2 | hypothesis | The u3→u2 incremental predictive signal is not driven by a single held-out recording: removing u3's linear term worsens out-of-recording prediction of Δu2 for every one of the three held-out runs. · predicts: The minimum of the three per-recording held-out change-R²(full minus drop-u3) gains is grea | inconclusive |
| T6 | 2 | test | tests H6 with `test_H6.py`: Per-recording gains (recordings 0,1,2) were 0.00866931, 0.01515552, and 0.01901095; minimum=0.00866931. | supported |
| D3 | 2 | decision | Retain the inherited pooled linear derivative equations: they pass the training stability/rollout check, and the degree-2 comparison from episode 1 did not improve cross-recording prediction. The first submission scored 0.0198 validation one-step change R², matching the supplied VAR(1) reference. Pr | inconclusive |

Sessions: [s01](20261204-154856-study-chain4-hidden-structured-0.4-771-m002-m001-g2c2-sel-r1/s01.md) · [s02](20261204-154856-study-chain4-hidden-structured-0.4-771-m002-m001-g2c2-sel-r1/s02.md)

## The agent's notes at the end

```
Episode 1: The system is weakly predictable in observed one-step changes; linear derivative model cross-recording R²≈0.0168. Degree-2 terms failed to improve on linear. Evidence supports predictive dependence u2→u1 only, not reciprocal dependence; this is not conclusive direct causality because hidden common causes are plausible. Fit linear coefficients by OLS with tiny ridge; data report in report.py, CV tests in test_H1.py/test_H2.py/test_H4.py. `check` exposed a bug: model.py originally used the u1 intercept for all three targets. Fixed to vector intercept at episode end, but not rechecked and not submitted. Next episode: inspect inherited files, rerun check, submit early, inspect validation one-step R², and consider noise/hidden state plus a cautious screen of remaining edges.

Episode 2 (final): Continued from Episode 1's O1 report and tests. Fixed linear model passed `check`: one-step training change R² 0.027, 10-step change R² 0.128, modest pushes stable; 12 terms total. First submission scored validation one-step change R² 0.0198, equal to the provided VAR(1) reference. Retained the linear derivative fit; degree-2 terms had already failed LOO improvement.

Screened four formerly unaddressed edges using source-drop linear LOO on whole recordings (H5): u3→u2 gain 0.01426; u3→u1 0.000676; u2→u3 0.000497; u1→u3 -0.000074. The u3→u2 signal was positive in each of the three held-out runs (gains 0.00867, 0.01516, 0.01901; H6). Along with H3, rank u2→u1 and u3→u2 highest in graph. These are predictive edges only; hidden common causes and small number of recordings leave direct causality unresolved. Graph retains all six pairs with provisional scores rather than claiming absence. No second submission; use the same compact linear dynamics because nonlinear CV evidence was negative and validation gave no advantage over the VAR reference.
```
