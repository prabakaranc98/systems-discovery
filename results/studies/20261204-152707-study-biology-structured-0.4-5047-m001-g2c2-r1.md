# Study: biology · `20261204-152707-study-biology-structured-0.4-5047-m001-g2c2-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0399 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.564 | – | -0.004 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | -0.004 | -0.004 | 0.564 | – | Given only three training perturbation recordings, the fitted fixed-alpha state-only ridge change predictor was nontransportable in leave-one-recording-out testing. The submitted dynamics therefore use persistence (zero  |
| 2 | 2 | -0.004 | -0.004 | 0.564 | – | The observed trajectories are dominated by recording-specific perturbation/transient structure, so a state-only predictor does not transport reliably across recordings. The submitted predictor uses persistence (zero chan |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (1 supported, 3 refuted), 4 tests, 2 decisions; 140 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 recordings × 21 points (t=0..1000 by 50), validation 1 × 21; 10 normalized, unitless expression variables G1–G10, no missing values. Ranges are about 0.04–0.92. Lag-one autocorrelation varies strongly across genes and recordings, often high for levels; lagged level correlations are large | inconclusive |
| H1 | 1 | hypothesis | A regularized state-only linear transition model can predict one-step expression changes better than persistence on unseen recordings, despite intervention transients. · predicts: Leave-one-recording-out predictions from ridge regression of ΔG on current G reduce pooled change MSE relative to ΔG=0 b | inconclusive |
| T1 | 1 | test | tests H1 with `cv_ridge.py`: mse_model=0.0144127, mse_persistence=0.00895779, skill=-0.608959; per-gene skill [-0.171,0.035,0.074,0.004,-0.053,-3.433,-0.992,-1.849,0.104,0.165] | refuted |
| H2 | 1 | hypothesis | For the available recordings, a state-only ridge change predictor is not transportable across recordings, so persistence is a safer forecast baseline than that fitted model. · predicts: The pooled leave-one-recording-out skill of fixed-alpha ridge versus persistence is below −0.05. | inconclusive |
| T2 | 1 | test | tests H2 with `cv_ridge.py`: mse_model=0.0144127, mse_persistence=0.00895779, skill=-0.608959; per-gene skill [-0.171,0.035,0.074,0.004,-0.053,-3.433,-0.992,-1.849,0.104,0.165] | supported |
| D1 | 1 | decision | The grouped predictive test strongly refuted transport of a single state-only ridge delta model. Given only three training perturbations and no stable causal screening evidence, I will submit the persistence predictor rather than force unstable coefficients. The graph will be explicitly provisional: | inconclusive |
| O2 | 1 | observation | Pooled lagged source-level versus next-step target-change screening across all 90 directed non-self pairs. Largest absolute associations are G6→G8 (r=.325), G6→G1 (.297), G5→G1 (.290), G10→G5 (.256), G2→G4 (.229), G10→G6 (.218). Weak exploratory associations only: shared transients and perturbations | inconclusive |
| H3 | 1 | hypothesis | A pooled constant per-gene change (estimated from the other recordings) predicts one-step changes better than zero-change persistence across held-out recordings. · predicts: Leave-one-recording-out constant-mean change predictions yield positive pooled MSE skill over persistence. | inconclusive |
| T3 | 2 | test | Tested H3 using leave-one-recording-out constant per-gene change means against zero-change persistence. Skill is slightly negative, so the constant mean does not improve pooled MSE. | refuted |
| H4 | 2 | hypothesis | A pooled gene-wise state-to-change relationship (each gene's change depends only on its own current level) is more transportable than the multivariate ridge fit and improves held-out recording forecasts. · predicts: Leave-one-recording-out univariate linear ΔGi~1+Gi models yield pooled change-MSE sk | inconclusive |
| T4 | 2 | test | The gene-wise linear change model performs substantially worse than persistence under held-out-recording evaluation. | refuted |
| D2 | 2 | decision | The constant-change and gene-wise state-transition tests both failed to beat persistence on held-out recordings; the gene-wise fit was markedly worse, consistent with strong recording-specific perturbation transients. I will retain a zero-change predictor and label the ranked lagged-association grap | inconclusive |

Sessions: [s01](20261204-152707-study-biology-structured-0.4-5047-m001-g2c2-r1/s01.md) · [s02](20261204-152707-study-biology-structured-0.4-5047-m001-g2c2-r1/s02.md)

## The agent's notes at the end

```
gs
- DREAM4-like 10-gene series has only 3 training recordings and 1 validation recording, each 21 samples at Δt=50. Expression is normalized/unitless; data contain no missing values.
- Changes are noisy and contain large transients at early transitions and around the perturbation removal (approximately t=500→550). Across recordings, these events affect different genes and state-only transition models may not transfer.
- Fixed-alpha ridge regression on state to predict ΔG (alpha=10, standardized inputs) did poorly in leave-one-recording-out CV: pooled MSE 0.01441 vs persistence 0.00896, skill −0.609. Thus this particular estimator is not a reliable general predictor; this does not imply that gene regulation is absent.
- A last-minute, unregistered test of a constant per-gene ΔG estimated on the other two recordings was effectively equal to persistence: MSE 0.0089607 vs 0.0089578; skill −0.000327. It was not entered as a test because the step budget ended.
- Submitted model is persistence, equations set to zero derivative, and graph ranks all 90 non-self directed pairs by pooled lagged source-level/target-change correlation. Largest exploratory correlations: G6→G8 .325, G6→G1 .297, G5→G1 .290, G10→G5 .256, G2→G4 .229. They are not causal evidence. Validation submission score was −0.0041 (linear VAR reference −1.8144).
- Training-only check: persistence 1-step change R² −.001, 10-step −.250. No dynamic instability; error accumulates over rollout. Graph had 90/90 non-self pairs.

## Next steps
- Do not treat pooled correlations as a GRN. If more budget/data allow, stratify transient phases (especially t=0 and post-removal) and assess transfer by held-out recording, without mixing transitions across recording boundaries.
- Compare simple candidates in recording-grouped CV: persistence, constant delta, ridge/shrinkage, sparse linear, and low-complexity nonlinear models. Report per-gene performance as well as pooled skill. Avoid tuning on validation.
- Work toward identifying perturbation effects and regulator edges only if the design gives enough independent variation; 3 recordings are severely underpowered for 90 edges.

## Episode 2 follow-up
- Entered and tested H3 rather than leaving it as an unregistered baseline: constant-change LO-recording-out skill = −0.0003266, refuted under the pre-registered >0 threshold.
- Added H4 for per-gene univariate linear relaxation; LO skill = −0.4126, refuted against >0.02. Large negative gene-level results (especially G6–G8) indicate slope transfer failure.
- Strategy decision: retain persistence; zero derivatives in equations are forecasting placeholders, not biological mechanism. Keep all 90 non-self pair ranks in graph.json; do not claim any causal edge/non-edge from the pooled correlations.
- Episode 2 submission #2 persistence validation R² was −0.0041, same as #1, and preferable to the provided linear VAR result. Training check: 1-step change R² −0.001, 10-step −0.250; stable but rollout error accumulates.
```
