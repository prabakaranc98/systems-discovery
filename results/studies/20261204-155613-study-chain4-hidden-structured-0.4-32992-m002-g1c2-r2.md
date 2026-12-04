# Study: chain4-hidden · `20261204-155613-study-chain4-hidden-structured-0.4-32992-m002-g1c2-r2`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0629 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.500 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.020 | 0.011 | 0.500 | – | The observed dynamics are approximately affine in the measured state, with u2 positively driving u1 and u3 negatively driving u2. The other observed cross-pairs remain lower-confidence possibilities: the expanded polynom |
| 2 | 2 | 0.020 | 0.011 | 0.625 | – | The observed dynamics are moderately predicted by an affine continuous-time vector field fit to within-recording finite differences. Conditional linear evidence supports u2→u1 and u3→u2, while this episode's HAC tests al |

## Discovery trace (lab notebook)

1 observations, 13 hypotheses (6 supported, 5 refuted, 2 inconclusive), 13 tests, 4 decisions; 198 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 3 independent recordings (7500 rows total), validation 2 (5000 rows); all three variables are complete, positive, and dimensionless. Train ranges: u1 0.756–2.864, u2 0.001–2.118, u3 0.001–1.027. Lag-1 autocorrelations are 0.993, 0.993, 0.983. Lagged cross-correlations show u1(t)->u2(t+1 | inconclusive |
| H1 | 1 | hypothesis | u1 directly drives u2 dynamics. · predicts: A conditional polynomial derivative model allowing current u1 terms for u2 will reduce held-recording error by >0.001 of the baseline squared error, averaged over three leave-one-recording-out folds. | inconclusive |
| H2 | 1 | hypothesis | u2 directly drives u1 dynamics. · predicts: A conditional polynomial derivative model allowing current u2 terms for u1 will reduce held-recording error by >0.001 of the baseline squared error, averaged over three leave-one-recording-out folds. | inconclusive |
| H3 | 1 | hypothesis | u1 directly drives u3 dynamics. · predicts: A conditional polynomial derivative model allowing current u1 terms for u3 will reduce held-recording error by >0.001 of the baseline squared error, averaged over three leave-one-recording-out folds. | inconclusive |
| H4 | 1 | hypothesis | u3 directly drives u1 dynamics. · predicts: A conditional polynomial derivative model allowing current u3 terms for u1 will reduce held-recording error by >0.001 of the baseline squared error, averaged over three leave-one-recording-out folds. | inconclusive |
| H5 | 1 | hypothesis | u2 directly drives u3 dynamics. · predicts: A conditional polynomial derivative model allowing current u2 terms for u3 will reduce held-recording error by >0.001 of the baseline squared error, averaged over three leave-one-recording-out folds. | inconclusive |
| H6 | 1 | hypothesis | u3 directly drives u2 dynamics. · predicts: A conditional polynomial derivative model allowing current u3 terms for u2 will reduce held-recording error by >0.001 of the baseline squared error, averaged over three leave-one-recording-out folds. | inconclusive |
| T1 | 1 | test | tests H1 with `edge_test.py`: mean held-out fractional MSE gain = -0.01426822; folds [-0.04254467, -0.00549423, 0.00523426]. The expanded u1-containing library increased error on two of three held-out recordings. | refuted |
| T2 | 1 | test | tests H2 with `edge_test.py`: mean held-out fractional MSE gain = 0.00471314; folds [-0.01394690, 0.00912731, 0.01895901]. | supported |
| T3 | 1 | test | tests H3 with `edge_test.py`: mean held-out fractional MSE gain = -0.00203667; folds [-0.00840662, -0.00171621, 0.00401282]. | refuted |
| T4 | 1 | test | tests H4 with `edge_test.py`: mean held-out fractional MSE gain = -0.00325102; folds [-0.00595668, -0.00245208, -0.00134430]. | refuted |
| T5 | 1 | test | tests H5 with `edge_test.py`: mean held-out fractional MSE gain = -0.00030405; folds [0.00046465, 0.00074599, -0.00212278]. | refuted |
| T6 | 1 | test | tests H6 with `edge_test.py`: mean held-out fractional MSE gain = 0.00398444; folds [-0.02142761, 0.01666389, 0.01671704]. | supported |
| H7 | 1 | hypothesis | A quadratic autonomous polynomial vector field predicts one-step changes better than a linear vector field across independent runs. · predicts: Leave-one-recording-out fractional squared-error reduction averaged across all outputs and held-out recordings for degree-2 over degree-1 derivative regress | inconclusive |
| T7 | 1 | test | tests H7 with `degree_test.py`: Mean held-out fractional MSE reduction from linear to quadratic = -0.0008167612. Fold gains: recording 0 [-0.0078352,-0.0108292,0.0022738]; recording 1 [-0.0033631,0.0011978,0.0023728]; recording 2 [-0.0005898,0.0023223,0.0070996]. | refuted |
| H8 | 1 | hypothesis | The linear conditional effect of u2 on the instantaneous change of u1 is positive and nonzero after controlling for u1 and u3. · predicts: A Newey-West HAC Wald test on the pooled finite-difference linear regression will give a two-sided p-value below 0.01 for the u2 coefficient in the u1 equation.  | inconclusive |
| H9 | 1 | hypothesis | The linear conditional effect of u3 on the instantaneous change of u2 is negative and nonzero after controlling for u1 and u2. · predicts: A Newey-West HAC Wald test on the pooled finite-difference linear regression will give a two-sided p-value below 0.01 for the u3 coefficient in the u2 equation.  | inconclusive |
| T8 | 1 | test | tests H8 with `hac_test.py`: u2 coefficient in du1/dt = 0.186026457, HAC SE 0.025058813, z=7.423594, two-sided p=1.13984101722e-13 (Bartlett HAC lag 50). | supported |
| T9 | 1 | test | tests H9 with `hac_test.py`: u3 coefficient in du2/dt = -0.247072829, HAC SE 0.025230689, z=-9.792552, two-sided p=1.21197807261e-22 (Bartlett HAC lag 50). | supported |
| D1 | 1 | decision | Use the pooled affine vector field as the primary equation: quadratic polynomial terms failed the pre-registered whole-recording predictive comparison, while the affine coefficients are interpretable and several cross-effects are consistent across runs. Give highest graph confidence to u2→u1 and u3→ | inconclusive |
| D2 | 2 | decision | I will continue from O1 and the prior supported edge evidence, not repeat the data report. The earlier edge screen was predictive and the absence claims were not existence tests. I will use HAC conditional-effect tests for the four unresolved directions, treating these as tests of linear effects rat | inconclusive |
| H10 | 2 | hypothesis | The linear conditional effect of u1 on the instantaneous change of u2 is nonzero after controlling for u2 and u3. · predicts: The two-sided Bartlett-HAC p-value for the u1 coefficient in du2/dt is below 0.01. | inconclusive |
| H11 | 2 | hypothesis | The linear conditional effect of u1 on the instantaneous change of u3 is nonzero after controlling for u2 and u3. · predicts: The two-sided Bartlett-HAC p-value for the u1 coefficient in du3/dt is below 0.01. | inconclusive |
| H12 | 2 | hypothesis | The linear conditional effect of u3 on the instantaneous change of u1 is nonzero after controlling for u1 and u2. · predicts: The two-sided Bartlett-HAC p-value for the u3 coefficient in du1/dt is below 0.01. | inconclusive |
| H13 | 2 | hypothesis | The linear conditional effect of u2 on the instantaneous change of u3 is nonzero after controlling for u1 and u3. · predicts: The two-sided Bartlett-HAC p-value for the u2 coefficient in du3/dt is below 0.01. | inconclusive |
| T10 | 2 | test | tests H10 with `unresolved_hac.py`: u1->u2 coef=-0.064704680 se=0.015304886 p=2.36077670767e-05 | supported |
| T11 | 2 | test | tests H11 with `unresolved_hac.py`: u1->u3 coef=0.006229161 se=0.013533230 p=0.645310709166 | inconclusive |
| T12 | 2 | test | tests H12 with `unresolved_hac.py`: u3->u1 coef=-0.070409519 se=0.041203043 p=0.0874800881393 | inconclusive |
| T13 | 2 | test | tests H13 with `unresolved_hac.py`: u2->u3 coef=0.046083482 se=0.014762718 p=0.00179863683653 | supported |
| D3 | 2 | decision | The training-only check found stable 1- and 3-SD rollouts and complete six-pair graph coverage; no equation instability warrants changing the affine vector field, and the prior held-recording quadratic comparison was negative. However, this check cannot judge confidence ranking. I will revise graph  | inconclusive |
| D4 | 2 | decision | The revised submission matches the episode's earlier VAR(1) validation R² of 0.0198, so it provides no evidence-based reason to consume the second submission. Keep the affine model and present uncertainty rather than tuning to the validation scalar. | inconclusive |

Sessions: [s01](20261204-155613-study-chain4-hidden-structured-0.4-32992-m002-g1c2-r2/s01.md) · [s02](20261204-155613-study-chain4-hidden-structured-0.4-32992-m002-g1c2-r2/s02.md)

## The agent's notes at the end

```
 to infer edges.
- `edge_test.py`: leave-one-recording-out nested polynomial (degree ≤3) screening for each directed pair, conditioning on the other observed states. Only u2→u1 and u3→u2 crossed the preregistered mean fractional-MSE gain threshold; benefits were uneven across folds. This is predictive support, not a causal identification.
- `degree_test.py`: quadratic did not beat linear by the preregistered CV threshold (mean gain -0.000817). Favor affine parsimony over adding quadratic terms without held-run evidence.
- `hac_test.py`: pooled affine finite-difference regression with Bartlett HAC lag 50 gave u2 coefficient in du1/dt = 0.1860 (SE 0.0251, p=1.14e-13), and u3 coefficient in du2/dt = -0.2471 (SE 0.0252, p=1.21e-22). These condition on measured states but latent common drivers remain possible.
- Submitted affine derivative model with all six directed pairs listed in the graph, strong confidence for u2→u1 and u3→u2, lower for the rest. One-step prediction clips at 0.001. `check` reported change R² 0.027 at one step and 0.128 at 10 steps; 1-SD/3-SD pushes stayed bounded (largest move 0.15/0.21 data ranges). 12 equation terms, all six graph pairs represented.
- Submission #1 validation one-step change R² = 0.0198, exactly the stated VAR(1) reference. This is modest and no improvement over baseline. The submitted files are `model.py`, `equations.json`, `graph.json`.
- Next episode: start from these findings/files rather than re-run basic data reporting; investigate whether noise, flooring or latent state limits the affine one-step performance. Recheck changed models with `check`; keep coefficients/equations consistent and rank all six graph pairs. Use second allowed submission only if a training-based revision offers a defensible gain; validation feedback is only scalar and may be uninformative.

## Episode 2

- Continued from O1 and prior hypotheses; did not repeat the report. `unresolved_hac.py` tested conditional affine coefficients with within-recording Bartlett HAC (lag 50). The new conditional linear effects u1→u2 (coef -0.06470, p=2.36e-5; H10) and u2→u3 (coef 0.04608, p=0.00180; H13) were supported. For u1→u3 (p=0.645) and u3→u1 (p=0.0875), existence tests were inconclusive, not refuted. HAC significance does not rule out latent confounding or functional-form misspecification.
- Prior H2/H6 (held-run predictive), H8/H9 (HAC conditional effects), and H7 (quadratic CV failure) remain important. New graph scores rank u2→u1, u3→u2, u1→u2, u2→u3 above the inconclusive directions; all six pairs stay listed because an omitted pair asserts absence.
- Re-ran `check`: affine model rollout change R² 0.027 one-step / 0.128 ten-step; 1-SD/3-SD pushes bounded (max movement 0.15/0.21 data ranges); 12 equation terms and full graph coverage. Graph ranking was revised; second check gave same stable metrics.
- Episode 2 submission #2 validation R² 0.0198, matching the stated VAR(1) reference. No further validation-driven tuning or second submission.
```
