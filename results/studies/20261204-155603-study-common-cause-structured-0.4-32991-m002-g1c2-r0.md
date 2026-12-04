# Study: common-cause · `20261204-155603-study-common-cause-structured-0.4-32991-m002-g1c2-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0506 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.013 | 0.013 | 0.800 | – | The observed change dynamics are weak and noisy, but conditional linear-rate regressions provide a modest held-out-run prediction gain. HAC tests support positive direct conditional effects u1→u2 and u2→u3; other cross-e |
| 2 | 2 | 0.013 | 0.013 | 0.800 | – | The best-supported observed conditional drivers are u1→u2 and u2→u3. Their positive effects in conditional change regressions persist after quadratic adjustment with HAC error control; grouped leave-one-recording-out lin |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (1 open, 5 supported), 5 tests, 2 decisions; 142 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings × 2500 rows; validation 2 × 2500. All three observed quantities are complete and dimensionless; dt=0.1. Train ranges u1 [-2.992,2.498], u2 [-2.500,3.625], u3 [-1.061,1.277]. Lag-1 autocorrelations are .995,.995,.967; cross-correlations are substantial and asymmetri | inconclusive |
| H1 | 1 | hypothesis | u1 directly drives u2: conditional on current u2 and observed u3, larger u1 predicts a positive change in u2 over the next 0.1 time units. · predicts: The pooled conditional slope of Δu2/Δt on u1 is positive and remains distinguishable from zero with a Newey–West HAC standard error (within-recording | inconclusive |
| T1 | 1 | test | tests H1 with `hac_test.py`: u1 slope=0.182505; HAC SE=0.017879; z=10.2080; two-sided p=1.8256e-24. Recording-specific slopes: 0.09179, 0.22541, 0.22790. | supported |
| H2 | 1 | hypothesis | u2 directly drives u3: controlling for current u3 and u1, u2 has a positive effect on the next change in u3. · predicts: The u2 coefficient in Δu3/0.1 is positive with HAC-adjusted two-sided p<0.01, lag 100 within each recording. | inconclusive |
| T2 | 1 | test | tests H2 with `edge_hac.py`: For target u3, u2 slope=0.096043, HAC SE=0.018730, z=5.1278, p=2.9316e-07. (Same script screens all predictors: u1 coefficient -0.00796, p=.643.) | supported |
| H3 | 1 | hypothesis | A linear conditional one-step model using current observed state predicts changes better than persistence on an unseen recording. · predicts: Leave-one-recording-out mean per-target R² for linear Δu regression exceeds 0.005. | inconclusive |
| H4 | 2 | hypothesis | A linear model of the current observed state predicts next-step changes better than persistence on recordings not used for fitting. · predicts: Mean leave-one-recording-out R² across the three targets exceeds 0.005. | inconclusive |
| T3 | 2 | test | tests H4 with `cv_linear.py`: run_r2 [[0.00268385,0.00038553,0.02306799],[0.00078079,0.01670254,0.02104141],[-0.00010543,0.01870126,0.02391616]]; variable means [0.0011197370,0.0119297773,0.0226751848]; overall mean 0.0119082330 | supported |
| H5 | 2 | hypothesis | The u1→u2 conditional effect persists after adjusting for quadratic curvature in all three observed state variables. · predicts: In a quadratic-feature regression for Δu2/dt, the linear u1 coefficient has a two-sided HAC p-value below 0.01. · refines H1 | inconclusive |
| H6 | 2 | hypothesis | The u2→u3 conditional effect persists after adjusting for quadratic curvature in all three observed state variables. · predicts: In a quadratic-feature regression for Δu3/dt, the linear u2 coefficient has a two-sided HAC p-value below 0.01. · refines H2 | inconclusive |
| T4 | 2 | test | tests H5 with `quad_hac.py`: slope 0.18627999, HAC SE 0.01905481, z 9.77601, two-sided p=1.427293e-22 | supported |
| T5 | 2 | test | tests H6 with `quad_hac.py`: slope 0.09080342, HAC SE 0.02027576, z 4.47842, two-sided p=7.519695e-06 | supported |
| D1 | 2 | decision | Grouped CV confirms the existing linear form transports modestly; polynomial models underperform. The first training check showed stable rollouts and no coverage issues, but only modest one-step change R². I will make a targeted, mild ridge-regularization change to the linear coefficients: among the | inconclusive |
| D2 | 2 | decision | The second submission retains the linear model because grouped CV showed no meaningful nonlinear gain, stability checks passed, and validation R² matched the VAR(1) reference at 0.0125. Quadratic-HAC robustness tests strengthen confidence in the two positive conditional links, but other edges remain | inconclusive |

Sessions: [s01](20261204-155603-study-common-cause-structured-0.4-32991-m002-g1c2-r0/s01.md) · [s02](20261204-155603-study-common-cause-structured-0.4-32991-m002-g1c2-r0/s02.md)

## The agent's notes at the end

```
al u1→u2 effect, though hidden common causes remain possible (H1/T1).
- For Δu3/dt conditioned on u1,u2,u3, u2 slope +0.0960 (HAC SE=.0187, p=2.93e-7), supporting conditional u2→u3 (H2/T2). These do not settle causal mechanism or rule out hidden drivers.
- Other conditional linear coefficients were screened: u2→u1 +.0365 (p=.071), u3→u1 +.0098 (p=.80), u3→u2 −.0351 (p=.292), u1→u3 −.0080 (p=.643). Lack of significance is not proof of absence.
- Linear model LO-recording-out train R² averaged .01191, but the attempted test record was rejected due to a reproducibility/record-format mismatch; treat this CV statistic as exploratory, not a supported hypothesis. Polynomial degrees 2–4 performed worse than linear in LO-recording-out experiments. Submission #1 validation one-step R²=.0125, matching the VAR(1) reference .0125.
- Submitted linear equations are conditional OLS fits to train; cross-effect graph scores ranked u1→u2 and u2→u3 highest, other edges low and retained as uncertain.

## Next episode
Try stronger causal checks exploiting separate recordings, potentially lead/lag asymmetry or block/bootstrap inference, and tests for latent common-driver explanations. Improve prediction without validation peeking by grouped cross-validation and consider explicit observation noise/smoothing, but keep one-step score in mind. Run the formal `check` to learn rollout/stability/coverage failure modes and revise accordingly. Register and test the grouped-CV prediction hypothesis carefully (the first test record was refused). Use the second submission only after inspecting first-submission feedback and targeted checks.

## Episode 2 update
- Registered and successfully tested grouped leave-one-recording-out prediction H4: linear current-state model mean R²=.011908, across three held-out runs (.0011, .0119, .0227 variable means). It modestly predicts better than persistence on held-out recordings, though only three runs limit precision.
- Re-tested the two leading links with quadratic state controls and Newey–West lag 100: u1→u2 slope .1863 (SE .0191, p=1.43e-22), and u2→u3 slope .0908 (SE .0203, p=7.52e-6). Both remain supported conditional effects; hidden confounding remains possible.
- Initial linear equations are pooled OLS. A small ridge penalty alpha=10 was selected from grouped-CV comparison; this slightly increased mean grouped-CV R² from .0119082 to .0119302. Polynomial candidates did worse. Updated equations/model.py accordingly.
- Both training checks gave 1-step change R²=.009, 10-step rollout R²=.118, push magnitudes .20 and .31 data ranges at 1SD and 3SD. All six graph pairs listed. No stability or graph coverage failure. Final submission #2 validation R²=.0125, same as supplied VAR(1) reference. No further tuning justified.
- Best-supported observed links: u1→u2 and u2→u3. Remaining four links have no reliable positive conditional evidence in the linear screening (p-values noted in prior episode) and are retained as uncertain, not claimed absent.
```
