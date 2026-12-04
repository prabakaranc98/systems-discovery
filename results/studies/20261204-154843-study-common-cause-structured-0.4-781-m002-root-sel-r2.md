# Study: common-cause · `20261204-154843-study-common-cause-structured-0.4-781-m002-root-sel-r2`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0475 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.013 | 0.013 | 0.800 | – | Observed increments are noisy and modestly predictable from current state. The strongest tested directed relationship is u1 -> u2, supported by a 0.0119 increase in within-recording blocked-CV derivative R². Other candid |
| 2 | 2 | 0.013 | 0.013 | 0.800 | – | Use the fitted linear instantaneous drift equations, with the strongest observed predictive edge u1→u2, and a weaker positive predictive screen for u2→u3. Other ordered pairs remain low-confidence candidates rather than  |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (2 supported, 6 refuted), 8 tests, 1 decisions; 156 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 rows each and validation 2 of 2500; dt=0.1, all dimensionless, no missing values. Train ranges u1 [-2.992,2.498], u2 [-2.500,3.625], u3 [-1.061,1.277]. Lag-1 autocorrelations are very high (u1/u2 roughly .99, u3 .96-.97); lagged cross-correlations are also  | inconclusive |
| H1 | 1 | hypothesis | u1 directly influences the instantaneous dynamics of u3 beyond u3 and u2; a source-specific nonlinear term for u1 improves prediction of u3 changes on unseen training recordings. · predicts: Leave-one-recording-out derivative prediction R² for u3 improves by more than 0.005 when u1 polynomial terms  | inconclusive |
| T1 | 1 | test | tests H1 with `test_edges.py`: u3 baseline u2,u3 held-out R²=-0.0004416; adding u1 gives -0.0004585; improvement=-0.0000169 (criterion >0.005 not met). | refuted |
| H2 | 1 | hypothesis | u2 directly influences u3 dynamics beyond u1 and u3. · predicts: In within-recording blocked cross-validation, adding a linear u2 term to a linear u1,u3 derivative model improves held-out u3 derivative R² by >0.005. | inconclusive |
| H3 | 1 | hypothesis | u1 directly influences u2 dynamics beyond u2 and u3. · predicts: Adding u1 to a linear u2,u3 model improves within-recording blocked-CV prediction R² for u2 derivative by >0.005. | inconclusive |
| T2 | 1 | test | tests H3 with `test_h3.py`: baseline u2,u3 R²=0.001748; adding u1 gives R²=0.013680; improvement=0.011932. | supported |
| H4 | 1 | hypothesis | u3 directly influences u2 dynamics beyond u1 and u2. · predicts: Adding u3 to a linear u1,u2 model improves within-recording blocked-CV u2 derivative R² by >0.001. | inconclusive |
| T3 | 1 | test | tests H4 with `test_h4.py`: baseline u1,u2 R²=0.013743; adding u3 gives R²=0.013680; improvement=-0.0000627. | refuted |
| T4 | 2 | test | tests H2 with `test_h2.py`: base_R2=0.019447913443442322; full_R2=0.022135643067886734; improvement=0.0026877296244444127 | refuted |
| H5 | 2 | hypothesis | u2 directly predicts u1 dynamics beyond u1 and u3 in a linear instantaneous drift model. · predicts: Adding u2 improves blocked-CV u1 derivative R² by >0.005. | inconclusive |
| H6 | 2 | hypothesis | u3 directly predicts u1 dynamics beyond u1 and u2 in a linear instantaneous drift model. · predicts: Adding u3 improves blocked-CV u1 derivative R² by >0.005. | inconclusive |
| H7 | 2 | hypothesis | The predictive u1-to-u2 relationship replicates when entire recordings are held out, reducing dependence on within-run blocked folds. · predicts: Leave-one-recording-out R² gain for adding u1 to a u2,u3 u2-drift model exceeds 0.005. · refines H3 | inconclusive |
| T5 | 2 | test | tests H5 with `screen_episode2.py`: blocked-CV base=0.0015789337533852477, full=0.001840493495330886, gain=0.00026155974194563836 | refuted |
| T6 | 2 | test | tests H6 with `screen_episode2.py`: blocked-CV base=0.001928581134206575, full=0.001840493495330886, gain=-0.0000880876388675689 | refuted |
| T7 | 2 | test | tests H7 with `screen_episode2.py`: LO-recording-out base=0.001204134356064479, full=0.012125884581298041, gain=0.010921750225233562; held-run R2 gains differ strongly across runs | supported |
| H8 | 2 | hypothesis | A quadratic polynomial state basis improves mean blocked-CV one-step derivative prediction over a linear drift model. · predicts: The aggregate mean u1/u2/u3 blocked-CV derivative R² gain from degree-2 polynomial features exceeds 0.001. | inconclusive |
| T8 | 2 | test | tests H8 with `test_quadratic.py`: mean_linear=0.012552132036129926; mean_quadratic=0.012088548038454975; gain=-0.0004635839976749514 | refuted |
| D1 | 2 | decision | Keep the compact linear derivative/VAR model: it has the best matched blocked-CV aggregate score against quadratic features, captured the validation score in submission #1 (0.0125), and the truth-free check found it stable with no rollout blow-up. Rank u1→u2 strongest (H3 and leave-one-recording-out | inconclusive |

Sessions: [s01](20261204-154843-study-common-cause-structured-0.4-781-m002-root-sel-r2/s01.md) · [s02](20261204-154843-study-common-cause-structured-0.4-781-m002-root-sel-r2/s02.md)

## The agent's notes at the end

```
ic additive regression: improvement -0.000017 versus registered >.005; refuted as a predictive criterion only. Three runs and an imperfect basis make this inconclusive about causal absence.
- H2 (u2 -> u3) using within-recording five contiguous folds, linear derivative model: R² gain .00269, below registered .005; refuted as a thresholded prediction claim, not proof of no effect.
- H3 (u1 -> u2), same blocked CV: baseline u2,u3 R²=.001748; full linear model R²=.013680; gain=.011932, supported. This is predictive evidence, not intervention proof.
- H4 (u3 -> u2), same CV: gain -0.000063, below threshold .001; refuted as a predictive claim only.
- A linear drift model fit on all training transitions was submitted. Validation one-step R²=.0125, equal to the reported linear VAR(1) reference. No `check` was run because only one step remained after writing deliverables; next time reserve a step for it.
- Submission files: graph ranks u1->u2 highest; equations are a fitted linear derivative regression; model.py uses Euler one-step updates.

## Next episode agenda
1. Re-read the data report and lab; retain the high-noise/high-autocorrelation caveat and supported H3 rather than restart.
2. Explicitly test the other untested directed pairs with one consistent blocked-CV protocol and report source-specific gains. Consider nonlinear terms and interactions only with blocked held-out evaluation; avoid fitting solely on in-sample derivative R².
3. Consider denoising/smoothing states or estimating an errors-in-variables/state-space model because finite-difference derivatives amplify observation noise. Keep run boundaries separate.
4. Compare candidate models by grouped/block CV on training only; fit chosen final model on all train. Always run `check` before submitting and reserve enough steps for submission.

## Episode 2 update
- Retained O1; no need to repeat the data report. Re-tested H2 using its registered within-recording blocked-CV test: adding u2 improved u3 drift R² by 0.00269, positive but below the preregistered 0.005 threshold. This refutes that prediction criterion, not causal existence.
- Screened both remaining inputs to u1. u2 addition gain was +0.000262; u3 addition gain -0.000088. Neither reaches 0.005.
- Replicated H3 using leave-one-recording-out testing. The aggregate held-run gain for adding u1 to u2's drift was +0.01092; run-level gains were heterogeneous, with one held-out run showing no gain and two showing gains. Predictive support only, not proof of direct causation.
- Matched blocked CV of quadratic vs linear drift gave mean R² 0.01209 vs 0.01255, so keep the linear equations. Existing model's first submission scored 0.0125 on validation. `check` showed rollout R² 0.009 at 1 step and 0.118 at 10, with bounded pushes (largest move 0.31 data ranges at 3 SD).
- Final graph lists all six ordered pairs and ranks u1→u2 highest; do not treat low-ranked edges as established absences. Supported hypotheses cited for final submission: H3 and H7.
```
