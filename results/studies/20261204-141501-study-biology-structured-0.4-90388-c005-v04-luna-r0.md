# Study: biology · `20261204-141501-study-biology-structured-0.4-90388-c005-v04-luna-r0`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0501 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.548 | – | -0.039 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | -0.043 | -0.022 | 0.548 | – | A compact nonlinear state-to-increment kernel gives only a marginal out-of-recording predictive gain (pooled R² 0.0065 versus persistence) on the three training perturbations. Linear and quadratic alternatives did not ge |
| 2 (chosen) | 2 | 0.023 | -0.039 | 0.548 | – | The short, perturbed trajectories support only a cautious predictive account: a broad, regularized smooth state-to-increment model showed modest positive leave-one-recording-out skill over persistence; this does not iden |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (2 supported, 3 refuted), 5 tests, 3 decisions; 155 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | The script reports train lengths [21,21,21], t 0..1000 step 50, normalized-expression units, zero missing; mins [0.065,0.0,0.194,0.349,0.091,0.233,0.079,0.088,0.548,0.572], maxs [0.829,0.189,0.571,0.796,0.735,0.696,0.679,0.862,0.841,0.922], lag1 autocorrelations [0.865,0.591,0.343,0.768,0.894,0.735, | supported |
| H1 | 1 | hypothesis | A regularized first-order state-based model of expression changes generalizes across perturbation recordings better than persistence; contemporaneous gene levels contain useful predictive signal. · predicts: Leave-one-recording-out mean pooled R² for next-step changes, using ridge regression from cu | supported |
| T1 | 1 | test | tests H1 with `test_h1.py`: pooled_r2_vs_persistence=-0.608959255; pooled model SSE 8.6476305767 vs zero-change SSE 5.3746734416; folds [(1.55850,1.57279),(2.45786,1.51388),(4.63127,2.28800)] | refuted |
| H2 | 1 | hypothesis | A smooth nonlinear state-to-increment map captures regulation that the failed linear ridge model misses, and generalizes across distinct training perturbation recordings. · predicts: A Gaussian-kernel ridge model with standardized states (RBF lengthscale 1, ridge 0.1) has positive pooled leave-one-r | supported |
| T2 | 1 | test | tests H2 with `test_h2.py`: pooled_r2_vs_persistence=0.006485283; pooled SSE=5.33981716 vs persistence SSE=5.37467344; folds [(1.59401,1.57279),(1.49845,1.51388),(2.24736,2.28800)] | supported |
| H3 | 1 | hypothesis | Quadratic pairwise expression terms add useful cross-gene predictive structure to next-step increments beyond persistence, and generalize across recordings. · predicts: Pooled leave-one-recording-out persistence-relative R² is greater than zero for ridge regression on standardized gene levels and al | supported |
| T3 | 1 | test | tests H3 with `test_h3.py`: pooled_r2_vs_persistence=-12.777723094; pooled model SSE=74.0507624 vs zero-change SSE=5.37467344; fold SSEs [(2.85489,1.57279),(11.87356,1.51388),(59.32231,2.28800)] | refuted |
| D1 | 1 | decision | The one-step equation is poorly identified: a linear ridge model did worse than persistence in whole-recording CV, quadratic terms catastrophically overfit, while a fixed Gaussian-kernel model only barely improved. I will prioritize the only supported forecast signal (the kernel model), use conserva | supported |
| H4 | 2 | hypothesis | A strongly regularized own-gene linear mean-reversion map from expression level to next-step increment predicts held-out perturbation trajectories better than persistence. · predicts: Pooled leave-one-recording-out R² versus zero-change predictions is greater than 0. · refines H2 | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: pooled_r2_vs_persistence=-0.189513775619; pooled_sse=6.393248098256; zero_sse=5.374673441618; folds=[(1.3073341,1.5727908),(1.8061374,1.5138787),(3.2797766,2.2880039)] | refuted |
| H5 | 2 | hypothesis | A broader, more strongly regularized RBF state-to-increment model retains positive whole-recording predictive skill, providing a robustness replication of the weak smooth-kernel result. · predicts: Pooled leave-one-recording-out R² versus persistence exceeds 0 using lengthscale 2 and kernel ridge al | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: pooled_r2_vs_persistence=0.028839169191; pooled_sse=5.219672324888; zero_sse=5.374673441618; folds=[(1.6284118,1.5727908),(1.4423402,1.5138787),(2.1489204,2.2880039)] | supported |
| D2 | 2 | decision | I will replace the first submission's narrow-bandwidth kernel with a fixed broader RBF model: episode-2 leave-one-recording-out performance is positive in all three folds and modestly exceeds the earlier kernel CV score, whereas the own-gene linear model fails. I will keep the graph explicitly explo | supported |
| D3 | 2 | decision | Submission #2 uses the broader RBF model, with all 60 training transitions as centers. check() showed good training rollout fit (10-step change R² 0.623) and bounded but nontrivial 3-SD pushes (largest move 1.46 times data range). The submitted model scored validation one-step change R² 0.0227, a mo | supported |

Sessions: [s01](20261204-141501-study-biology-structured-0.4-90388-c005-v04-luna-r0/s01.md) · [s02](20261204-141501-study-biology-structured-0.4-90388-c005-v04-luna-r0/s02.md)

## The agent's notes at the end

```
sistence. H3 quadratic ridge was strongly refuted (-12.78), evidently overfit/unstable.
- Applied kernel model to submission #1. Training truth-free check showed one-step mean change R² .988 and 10-step .556; 1/3 SD pushes remained bounded. Validation one-step R² was -0.0433, only slightly below persistence but much better than the stated VAR reference (-1.8144). So cross-recording CV barely forecasted the held-out perturbation.
- The trajectories turn around after the perturbation is removed at t=500. The validation recording has a very different response pattern from training, so a state-only model (predict(X), no time or perturbation identity) is structurally limited. Do not infer direct edges from raw lagged correlations; these are strongly confounded by perturbation and smooth trajectories.
- Submitted equations are weak linear-screening approximations and the complete 90-edge graph is coefficient-ranked, not a causally validated graph. No graph edges have passed an error-controlled causal existence test.

## Episode 2 priorities
1. Compare robust/simple one-step alternatives in leave-one-recording-out folds: persistence, per-gene shrinkage/mean reversion, state-only ridge with much stronger shrinkage, kernel models with controlled bandwidth/alpha. Avoid choosing a complex model just by in-sample fit.
2. Separate intervals before/after t=500 for analysis and explicitly account for intervention removal during training; at test time the required API accepts only X, so only use state-inferable dynamics and be candid about the missing input.
3. Inspect per-target and per-fold errors; a pooled mean can hide failures. Test model stability with check() before submission. Validation R² was negative, so submit #2 should be changed only if grouped training evidence justifies it.
4. Keep graph claims provisional; use regularized conditional effects with recording-aware error control before asserting edges. The available short, perturbed recordings cannot support a dense confident causal graph.

## Episode 2 results
- H4 (own-gene-only linear mean reversion, leave-one-recording-out): refuted; pooled R² -0.1895, all three held-out folds worse than persistence.
- H5 (broader RBF, lengthscale 2, alpha .5): supported as a modest prediction result; pooled grouped-CV R² +0.02884 and each fold individually beat persistence. This is a fixed alternative, not proof of causal structure.
- Replaced the first model with the broad RBF trained on all 60 transitions. Training check: 1-step change R² .721; 10-step .623; 3-SD pushes had max move 1.46× training range. The final validation change R² was +0.0227 vs first submission -0.0433. Evidence is weak but directions align with the CV result.
- Final graph lists 90 non-self pairs, all ranked by absolute coefficients in a weak ridge screen. No absent edges are claimed and no causal edges passed a valid causal/error-controlled test. equations.json is a linear approximation; model.py is the actual nonlinear RBF predictor.
```
