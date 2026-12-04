# Study: biology · `20261204-133218-study-biology-structured-0.2-5859-c003-five-systems-fresh-r0`

Experiment E007 · harness agent-study 0.2.2 · model `gpt-6-luna` · 2 episodes · $0.0702 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.514 | – | 0.041 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.087 | 0.041 | 0.514 | – | After the perturbation is removed, a conservative approximately linear expression-to-change map is moderately repeatable; a distance gate avoids applying it to poorly modeled intervention states. Strong negative self-rel |
| 2 | 2 | 0.084 | 0.068 | 0.514 | – | The post-removal changes contain a weak but transferable, regularized state-dependent component. Use ridge regression of changes on centered expression, strongly shrink predicted changes, and suppress unsupported extrapo |

## Discovery trace (lab notebook)

2 observations, 5 hypotheses (4 supported, 1 refuted), 6 tests, 3 decisions; 188 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 recordings (21 points each) and validation 1; each series has abrupt, large initial changes and noisy moderate changes thereafter. Across recordings starting states are similar but trajectories differ. Large first-step changes include G1/G7/G8 etc.; perturbation likely creates persistent | inconclusive |
| H1 | 1 | hypothesis | One-step changes have a repeatable state-dependent component that can be estimated with a strongly regularized low-complexity mapping; high-dimensional unrestricted VAR overfits. · predicts: Leave-one-recording-out delta R² improves over persistence for ridge regression on current expression levels, | inconclusive |
| T1 | 1 | test | tests H1 with `test_fit.py`: Leave-one-recording-out aggregate delta R²: persistence 0; full-regime linear ridge alpha=1: 0.08; post-500-only linear ridge alpha=.1: 0.312 (per held-out recording .35,.25,.33). Quadratic/cubic gave essentially no improvement. Early transitions alone were poorly predic | supported |
| H2 | 1 | hypothesis | The perturbation regime is a major confounder: dynamics learned from post-removal transitions transfer better when applied only to states near the post-removal training manifold; distant states should default toward persistence. · predicts: A nearest-neighbor support gate around post-removal states, | inconclusive |
| T2 | 1 | test | tests H2 with `test_shrink.py`: Post-only linear ridge with alpha .05 and distance-gating achieved best all-transition leave-one-recording-out R²≈0.072 at radius 1.2, shrink .3; radius .6 with shrink .75 scored 0.071 and retained near validation post states while rejecting most early states. Ungated | supported |
| H3 | 1 | hypothesis | The post-removal dynamics contain strong self-relaxation terms, but only a small subset of cross-gene dependencies is stable across recording subsets; graph claims should be restricted to sign-consistent coefficients. · predicts: Leave-one-recording-out post-removal fits will show negative diagonal  | inconclusive |
| T3 | 1 | test | tests H3 with `test_edges.py`: All 10 self coefficients were negative across all three held-out fits (ranges by gene roughly -0.16 to -0.76). Stable cross effects (same sign, /coef/>0.1 in all fits) were G3→G1 (-), G4→G1 (+), G6→G1 (+), G9→G3 (+), G10→G4 (+), G3→G6 (+), G3→G7 (-), G4→G9 (-), G6→G9 ( | supported |
| D1 | 1 | decision | Use a conservative post-removal ridge model rather than a global VAR or polynomial fit: held-out recordings show useful signal only after t=500, while early intervention dynamics are poorly predictable. Gate predictions by proximity to the post-removal expression manifold to avoid extrapolating into | inconclusive |
| T4 | 1 | test | tests H2 with `tune_avg.py`: A broader leave-one-recording-out sweep optimizing mean per-gene R² favored ridge alpha=0.01, prediction shrink=0.2 and support radius=3.0 (mean per-gene R² 0.0825). The submitted configuration alpha=.05, shrink=.3, radius=1.2 scored 0.0717 on the same objective; the dif | supported |
| O2 | 2 | observation | Three training recordings and one validation recording, each 21 states at 50-unit intervals. Train transitions are dominated by early changes; the known perturbation ends at t=500. Prior playbook reports post-removal fitting improves CV, but the submitted prior predictor scored only 0.0869 on valida | inconclusive |
| H4 | 2 | hypothesis | A phase-aware predictor with per-gene mean changes by transition time or phase may generalize better than the prior gated post-removal ridge, because trajectories show shared time-aligned drift and the perturbation-removal transition has a distinct large response. · predicts: Leave-one-recording-out | inconclusive |
| H5 | 2 | hypothesis | For this small dataset, the best transferable predictor is a conservatively shrunk post-removal ridge delta model, gated by proximity to the training post-removal state manifold; early off-manifold states should receive zero predicted change. · predicts: Leave-one-recording-out mean per-gene R² will | inconclusive |
| T5 | 2 | test | tests H4 with `test_phase.py`: The claimed improvement was not supported: phase/time means gave only +0.0256 (phase) and +0.0406 (local time) LOO R², and time-indexed means and ridge models on all data performed poorly; distinct-regime ridge had −0.3356 overall. Post-removal ridge benefits do not tr | refuted |
| T6 | 2 | test | tests H5 with `cv_gate2.py`: LOO mean per-gene change R² peaked at 0.0825 (alpha=.01, shrink=.2, radius=3 or ungated), with post-removal score 0.1197 and early score −0.0883. Prior settings alpha=.05/shrink=.3/radius=1.2 scored 0.0717 overall, post .1028 and early −.0961. This supports only a small, | supported |
| D2 | 2 | decision | Use the best modest LOO-CV model from this episode (post-removal ridge, alpha=.01, shrink=.2, radius=3) rather than the earlier more restrictive setting. Keep the validated-by-fold sign-stable coefficient graph from the earlier episode, but interpret cross-gene links cautiously because few recording | inconclusive |
| D3 | 2 | decision | The alpha=.01/shrink=.2/radius=3 variant achieved validation R² 0.0843, slightly below the known prior model's 0.0869 despite a small LOO-CV advantage. With one submission left, revert to the previously tested alpha=.05/shrink=.3/radius=1.2 configuration rather than overreacting to the modest score  | inconclusive |

Sessions: [s01](20261204-133218-study-biology-structured-0.2-5859-c003-five-systems-fresh-r0/s01.md) · [s02](20261204-133218-study-biology-structured-0.2-5859-c003-five-systems-fresh-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

- The data remain severely limited (3 train recordings, 1 validation recording, 21 states each); never difference across recording boundaries. Treat t>=500 as post-removal for fitting post-perturbation dynamics.
- Leave-one-recording-out tests in this episode confirm a phase mismatch: phase/time mean predictors and full-regime ridge were poor overall. Post-only ridge helped, while predicting early transitions remained harmful (CV early change R² about -0.09 even for the best gated-shrink model).
- A post-only ridge sweep found a modest CV gain from alpha=.01, shrink=.2, radius=3 (mean per-gene R²=.0825) versus alpha=.05, shrink=.3, radius=1.2 (.0717); these are small-sample differences. The alpha=.01 variant scored .0843 on validation, below the earlier .0869 model, so the last model artifact was restored to the known alpha=.05/shrink=.3/radius=1.2 baseline. Do not overread either validation score.
- Self-relaxation coefficients were negative in all three LOO folds. A handful of cross-gene terms had sign-stable effects, but data cannot distinguish direct regulation from correlated or indirect effects. Graph candidates should remain tentative.
- Next episode: evaluate only small, prespecified CV sweeps; separately score early vs post-removal transitions and per-gene R². Avoid picking configurations on one validation recording; keep explicit persistence for unsupported states. If possible use perturbation identity/intervention context, which is absent from the supplied model inputs.
```
