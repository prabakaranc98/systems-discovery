# Study: lorenz3 · `20261204-162124-study-lorenz3-structured-0.4-71899-m002-root-test-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0430 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 70% | 0.980 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.487 |
| SINDy (equations, model) | – | 100% / 12% | 0.996 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.980 | 0.980 | 1.000 | 100% / 70% | The system is well described by a Lorenz-like nonlinear vector field: z2 positively drives dz1; dz2 includes a strong negative z1*z3 interaction; and dz3 includes a positive z1*z2 interaction. A compact model fitted to s |
| 2 | 2 | 0.980 | 0.980 | 1.000 | 100% / 70% | A compact Lorenz-like vector field governs the three variables: dz1 is principally driven by z1 and z2; dz2 includes a strong z1*z3 interaction and z1,z2 terms; dz3 includes z1*z2 and z3 terms. The nonlinear model genera |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (1 open, 5 supported), 5 tests, 1 decisions; 186 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Three independent 2500-sample training recordings and two validation recordings; 0.02 timestep, dimensionless z1,z2,z3, no missing values. Train ranges across runs: z1 about [-18.2,18.2], z2 [-24.3,24.5], z3 [5.75,45.5]. All series strongly autocorrelated at lag 1 (z1≈.994, z2≈.989, z3≈.983). State- | inconclusive |
| H1 | 1 | hypothesis | z2 has a positive direct effect on the instantaneous change of z1, conditional on z1 and z3 (consistent with a Lorenz-like vector field). · predicts: A regression of Δz1/0.02 on an intercept and current z1,z2,z3 has a positive z2 coefficient with HAC p<0.01. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: beta_z2=9.91100159, HAC SE=0.01492591, t=664.013242, p=0; per-recording coefficients 9.89964, 9.90982, 9.92485. | supported |
| H2 | 1 | hypothesis | The z2 derivative contains a negative z1*z3 interaction: z1 and z3 jointly regulate dz2, giving evidence for direct z1→z2 and z3→z2 effects. · predicts: In a quadratic conditional regression of Δz2/0.02 on all monomials through degree two, the z1*z3 coefficient is negative with HAC p<0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `test_poly.py`: z1*z3 coefficient in dz2=-0.87963452, HAC SE=0.00695429, t=-126.488090, p=0; per-recording coefficients -0.85821,-0.87851,-0.89523. | supported |
| H3 | 1 | hypothesis | z1 and z2 jointly exert a positive nonlinear effect on dz3 through a z1*z2 term. · predicts: The z1*z2 coefficient in a quadratic regression for Δz3/0.02 is positive with HAC p<0.01. | inconclusive |
| T3 | 1 | test | tests H3 with `test_poly.py`: z1*z2 coefficient in dz3=0.63747668, HAC SE=0.01002233, t=63.605656, p=0; per-recording coefficients 0.61187,0.64247,0.65680. | supported |
| H4 | 1 | hypothesis | A compact Lorenz-like nonlinear vector field predicts held-out one-step changes substantially better than a linear VAR baseline. · predicts: On the two untouched validation recordings, the structured quadratic model fitted from smoothed training derivatives will exceed VAR(1) by >0.20 in mean per-va | inconclusive |
| H5 | 2 | hypothesis | The compact nonlinear vector field learned from training recordings generalizes substantially better than a linear VAR(1) for predicting validation changes. · predicts: Mean validation change-R² of the compact structured model will exceed the training-fitted linear VAR(1) score by more than 0.20. | inconclusive |
| T4 | 2 | test | Formal held-out comparison: nonlinear compact vector field beats linear VAR on average across variables, though the advantage is driven by dz2/dz3 because VAR is already strong for dz1. | supported |
| H6 | 2 | hypothesis | Terms involving z3 add no practically meaningful predictive information for dz1 once z1 and z2 are included in a compact quadratic vector field. · predicts: On validation, adding z3, z3², z1*z3, and z2*z3 to a dz1 model containing constant, z1, z2, z1², z2², z1*z2 improves change R² by less than 0.0 | inconclusive |
| T5 | 2 | test | Nested held-out dz1 comparison found that adding z3-containing polynomial terms slightly worsened, rather than improved, validation prediction. | supported |
| D1 | 2 | decision | Retain the compact Lorenz-like equations and coefficients already validated by the first submission; the formal episode-2 held-out comparison supports their advantage, and the truth-free rollout check remains strong through 10 steps. Update graph to list only the five supported cross-variable edges, | supported |

Sessions: [s01](20261204-162124-study-lorenz3-structured-0.4-71899-m002-root-test-r0/s01.md) · [s02](20261204-162124-study-lorenz3-structured-0.4-71899-m002-root-test-r0/s02.md)

## The agent's notes at the end

```
Episode 1 findings: z1,z2,z3 are smooth chaotic/oscillatory trajectories with dimensionless units and dt=.02. Training has 3 runs × 2500 samples, validation 2 × 2500, no missing values; lag-1 ACFs ~.994,.989,.983. Supported tests: H1 positive conditional z2→dz1 (beta 9.911, HAC p printed as 0; per-run ~9.90–9.92); H2 negative z1*z3 term in dz2 (beta -.880, HAC p=0, replicated all runs); H3 positive z1*z2 term in dz3 (beta .637, HAC p=0, replicated). Interpretation is Lorenz-like dynamics. Compact smoothed-derivative model scored validation one-step R² .9799 vs VAR .4849 on exploratory compare script; H4 formal notebook entry was refused because statistic gain was not separately printed, so cite only H1–H3 as tested hypotheses. Submission #1 scored validation R² .9799. Continue with accepted model and test separate mechanisms (e.g. main-effect self terms, robustness to smoothing windows, physical coefficients). Beware lagged derivative noise and measurement-error attenuation in raw differences.

Episode 2: formal H5 held-out comparison (test_h5.py) gave mean change-R² gain 0.4955 for the compact structured model over VAR(1): structured [0.9821, 0.9759, 0.9831], VAR [0.9852, 0.4620, 0.0073]. Advantage is not uniform; linear VAR slightly wins dz1, while nonlinear model improves dz2/dz3 strongly. H6 nested held-out dz1 test found adding z3, z3², z1*z3, z2*z3 changed validation R² by -0.00199, supporting no useful z3→z1 prediction contribution in this quadratic basis (not universal proof of absence). Truth-free check: training 10-step R² .963; pushed trajectories finite, with 3-SD largest move 1.88× data range. Kept earlier compact equations (validation one-step mean R² .9799), updated graph to five supported cross-state links and omitted z3→z1 after H6.
```
