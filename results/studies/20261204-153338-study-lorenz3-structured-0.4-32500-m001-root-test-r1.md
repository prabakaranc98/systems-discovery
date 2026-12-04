# Study: lorenz3 · `20261204-153338-study-lorenz3-structured-0.4-32500-m001-root-test-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0430 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 100% | 0.996 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.487 |
| SINDy (equations, model) | – | 100% / 12% | 0.996 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.996 | 0.996 | 1.000 | 100% / 100% | The system is a Lorenz-type continuous-time flow: dz1/dt=sigma(z2-z1), dz2/dt=rho*z1-z2-z1*z3, dz3/dt=z1*z2-beta*z3. Parameters were fitted to training one-step transitions with RK4 and are sigma=9.97798, rho=28.03739, b |
| 2 | 2 | 0.996 | 0.996 | 1.000 | 100% / 100% | The system is well described by a Lorenz-like continuous-time flow: dz1/dt = sigma(z2-z1), dz2/dt = rho*z1 - z2 - z1*z3, dz3/dt = z1*z2 - beta*z3, with sigma≈9.978, rho≈28.037, beta≈2.657, integrated by RK4 at dt=0.02. T |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (4 supported), 4 tests, 1 decisions; 152 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 samples each (t=0..49.98, dt=.02); validation has 2 of same length. All z values finite, dimensionless. Train ranges roughly z1 [-18.2,18.2], z2 [-24.3,24.5], z3 [5.75,45.49]; each has very high lag-1 autocorrelation (.983-.995). Across runs distributions a | inconclusive |
| H1 | 1 | hypothesis | A sparse Lorenz-like quadratic continuous-time model predicts held-out recording changes better than a linear flow model. · predicts: When fitting each model on two train recordings and predicting one-step changes in the third, the quadratic model's average change R² exceeds the linear model by >0.0 | inconclusive |
| T1 | 1 | test | tests H1 with `test_models.py`: Held-out per-variable change R² linear vs quadratic: rec0 [0.982424,0.459269,-0.001001] vs [0.982424,0.965559,0.980729], rec1 [0.982661,0.457570,0.000113] vs [0.982661,0.965832,0.980598], rec2 [0.982282,0.450555,-0.000548] vs [0.982282,0.965270,0.980788]. Mean fold ga | supported |
| H2 | 1 | hypothesis | The nonlinear interactions z1*z3 in dz2/dt and z1*z2 in dz3/dt are genuine, reproducible drivers (negative and positive coefficients, respectively), not just level correlations. · predicts: Their signed coefficient means across three independently fitted training recordings have one-sided t statisti | inconclusive |
| T2 | 1 | test | tests H2 with `test_interactions.py`: Per-recording oriented coefficients (-z1*z3 in dz2, +z1*z2 in dz3): rec0 0.8842648, 0.9550899; rec1 0.8805060, 0.9541447; rec2 0.8852675, 0.9541069. Across-recording oriented t statistics are 609.5241 and 2968.1709; minimum=609.5241. | supported |
| H3 | 1 | hypothesis | The core linear Lorenz flow links are reproducible: z2 positively drives z1 and z1 positively drives z2, while each variable has a negative self-damping term. · predicts: Across three independent recording-level sparse regression fits, all five oriented coefficients have one-sided t-test p-values be | inconclusive |
| T3 | 1 | test | tests H3 with `test_linear_edges.py`: Oriented coefficient vectors by rec: [9.93165,26.82567,9.88314,.59571,2.57340], [9.94448,26.71957,9.91508,.56019,2.56903], [9.96075,26.86278,9.92276,.60145,2.56211]. One-sided p-values for z2->z1, z1->z2, -z1 self, -z2 self, -z3 self: 3.58e-7, 1.28e-6, 7.50e-7,  | supported |
| H4 | 2 | hypothesis | Conditional on z1 and z2, the direct z3 coefficient in dz1/dt is practically negligible across the observed Lorenz-like trajectories (absolute coefficient below 0.1 per time unit per z3 unit). · predicts: The 95% recording-level t confidence interval for the coefficient of z3 in dz1/dt, fitting an i | inconclusive |
| T4 | 2 | test | tests H4 with `test_z3_to_z1.py`: Per-recording conditional z3 coefficients were 0.0007754444, 0.0042901285, and -0.0103196977; mean -0.00175137495; recording-level 95% t CI [-0.0206945119, 0.0171917620]; maximum absolute endpoint 0.0206945119, less than 0.1, supporting H4's negligible-effect criter | supported |
| D1 | 2 | decision | Retain the prior sparse Lorenz equations and RK4 predictor, and omit only z3→z1 from graph.json after H4's pre-registered equivalence test. The training-only check showed stable short rollouts and submission #2 again scored validation one-step R² 0.9963; further parameter tuning is unlikely to be ju | supported |

Sessions: [s01](20261204-153338-study-lorenz3-structured-0.4-32500-m001-root-test-r1/s01.md) · [s02](20261204-153338-study-lorenz3-structured-0.4-32500-m001-root-test-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

## What happened
- This is a clean three-state continuous-flow dataset (dt=0.02), 3 train and 2 validation runs, 2500 points each, no missing values, highly autocorrelated levels.
- Initial report showed weak z3 level correlations but strong z1/z2; these level correlations alone are confounded by persistence.
- Savitzky-Golay derivative regressions and recording-held-out tests exposed sparse quadratic interactions. A restricted quadratic model beat a linear model by an average 0.497 held-out one-step change R² across all three held-out train-recording folds (H1; linear missed most of dz2/dt and dz3/dt structure).
- Run-level estimates gave stable oriented coefficients for -z1*z3 in dz2 and +z1*z2 in dz3 (H2). Across-recording inference is based on only three independent runs; do not regard thousands of serial samples as independent.
- Core linear cross-links and negative self terms were stable across runs; conservative Bonferroni-adjusted max one-sided p = 0.000242 across five edges (H3).
- Fitting the Lorenz-form continuous dynamics to train one-step transitions using RK4 yielded sigma=9.97798, rho=28.03739, beta=2.65736. RK4 model validation one-step R² was 0.9963, far above VAR(1)'s 0.4849.
- `check` reported training change R² .996 at one step and .999 at 10 steps, 7 equation terms, reasonable push stability; graph includes every ordered pair because no absence claim was formally tested. z3->z1 is ranked low, not omitted.

## Next
- Episode 2 should build on H1-H3 rather than restart. Preserve the fitted sparse Lorenz form and RK4 integration as a strong baseline.
- If an additional submission is available, test parameter/generalization sensitivity and/or explicitly test the z3->z1 absence (with a well-controlled conditional or predictive test), before omitting that graph edge. Consider comparing a discrete one-step fit against fitted continuous ODE integration, without tuning on validation beyond the allowed submission feedback.
- Retain `observe.py`, `test_models.py`, `test_interactions.py`, `test_linear_edges.py`, and `fit_rk.py` as reproducible artifacts.
```
