# Study: lorenz3 · `20261204-153338-study-lorenz3-structured-0.4-32488-m001-g2c2-test-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0498 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 23% | 0.995 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.487 |
| SINDy (equations, model) | – | 100% / 12% | 0.996 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.995 | 0.995 | 1.000 | 100% / 23% | The system has Lorenz-like coupled dynamics. A polynomial one-step approximation generalizes extremely well across independent recordings (H1), with strong z1/z2 coupling and a z1*z3 term affecting z2; the z1*z2 term aff |
| 2 | 2 | 0.995 | 0.995 | 1.000 | 100% / 23% | The system has nonlinear, Lorenz-like sampled dynamics. The dense quadratic change model is strongly supported as a predictor (H1 and independently replicated H4), but its coefficients are effective finite-step/noisy slo |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (3 supported, 2 refuted), 5 tests, 2 decisions; 179 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 3 independent recordings × 2500 samples and validation 2 × 2500; every interval is 0.02. All three dimensionless variables are complete (no missing values). Train ranges: z1 [-18.21,18.20], z2 [-24.29,24.46], z3 [5.75,45.49]. Lag-1 autocorrelations are 0.994, 0.990, 0.983. Lagged cross- | inconclusive |
| H1 | 1 | hypothesis | The dynamics are consistent with a three-variable Lorenz-type flow: dz1/dt=a(z2-z1), dz2/dt=b*z1-z2-z1*z3, dz3/dt=z1*z2-c*z3, with positive coefficients. · predicts: A sparse polynomial fit of one-step changes using linear and quadratic terms will attain recording-held-out one-step change R² > 0.8,  | inconclusive |
| T1 | 1 | test | tests H1 with `fit.py`: Polynomial one-step-change model held-out average R² by recording: 0.9947 (folds 0.9950, 0.9946, 0.9944), versus linear model 0.4854. Key interaction coefficients stable: z1*z3 → dz2/dt about -0.88; z1*z2 → dz3/dt about 0.63. | supported |
| H2 | 1 | hypothesis | The active directed dependencies are z2→z1, z1→z2, z3→z2, z1→z3, and z2→z3, with z1 and z2 jointly affecting z3 through an interaction. · predicts: Removing the corresponding source-dependent feature(s) from a polynomial one-step model will reduce held-out recording R² for each asserted edge by more | inconclusive |
| T2 | 1 | test | tests H2 with `edges.py`: Mean held-out R² decrease: z2→z1 0.03459; z1→z2 0.15704; z3→z2 0.07513; z1→z3 0.00281; z2→z3 0.00281. Minimum 0.00281. | refuted |
| H3 | 1 | hypothesis | A sparse Lorenz-shaped vector field is sufficient: dz1/dt uses z1,z2; dz2/dt uses z1,z2,z1*z3; dz3/dt uses z3,z1*z2, with no additional polynomial terms required for the observed one-step dynamics. · predicts: The target-specific sparse model will achieve recording-held-out one-step change R² above  | inconclusive |
| T3 | 1 | test | tests H3 with `sparse.py`: Sparse model fold-averaged R² across variables is 0.98827 (folds: 0.98839, 0.98827, 0.98814). Per-fold target means are approximately z1 0.9858, z2 0.9887, z3 0.9904. Stable coefficients include dz1≈-10.16*z1+9.91*z2; dz2≈31.8*z1-3.00*z2-1.068*z1*z3; dz3≈18.3-3.41*z3+0.989 | refuted |
| D1 | 1 | decision | Use a second-order polynomial one-step-change model rather than insist on the compact sparse vector field: the held-out polynomial is materially better (H1 supported), whereas the sparse sufficiency cutoff was missed (H3 refuted). Preserve the stable Lorenz-shaped interactions in the equation/graph  | inconclusive |
| H4 | 2 | hypothesis | A broad quadratic one-step-change model generalizes across independent recordings: when each of the three training recordings is held out, its mean R² across z1, z2, z3 exceeds 0.99. · predicts: The recording-held-out mean of the three-fold, three-target R² values is greater than 0.99. · refines H1 | inconclusive |
| T4 | 2 | test | tests H4 with `replicate.py`: Fold means for recording 0, 1, 2 were 0.99500708, 0.99464652, and 0.99444133; overall mean recording-held-out R² = 0.994698311255. | supported |
| H5 | 2 | hypothesis | z3 contributes practically useful out-of-recording predictive information for the next change in z1, beyond z1 and z2 and their quadratic/interaction terms; this would be consistent with, but would not by itself establish, a direct z3→z1 edge. · predicts: Across recording-held-out folds, retaining a | inconclusive |
| T5 | 2 | test | tests H5 with `edge_z3_z1.py`: The full-minus-reduced z1 R² increments in held-out recordings 0, 1, and 2 were 0.008799530, 0.007957910, and 0.008474257; mean increment = 0.008410565789. | supported |
| D2 | 2 | decision | Retain the existing full quadratic one-step-change model and coefficient mapping: the prior validation submission achieved R² 0.9947, this episode independently reproduced held-out-recording R² 0.99470, and the truth-free check reports strong rollout/stability diagnostics. Update z3→z1 from a very l | inconclusive |

Sessions: [s01](20261204-153338-study-lorenz3-structured-0.4-32488-m001-g2c2-test-r0/s01.md) · [s02](20261204-153338-study-lorenz3-structured-0.4-32488-m001-g2c2-test-r0/s02.md)

## The agent's notes at the end

```
# Handoff notes

## What worked
- Use per-recording differences only, and hold out entire recordings rather than random rows when evaluating time-series predictors. `replicate.py` reproduced quadratic one-step-change performance at mean grouped R² 0.994698.
- A nested grouped-holdout ablation can screen whether a candidate parent's feature family adds prediction beyond the other state features. The z3-containing terms added 0.00841 mean held-out R² for z1 in this episode.
- Run `check` after edits: it can catch feature-order mistakes and evaluates rollout and push stability, beyond one-step fit. The finalized model passed, with 10-step rollout R² 0.997 and bounded tested pushes.

## Cautions / next steps
- Incremental prediction is not causal identification. Correlated state variables, finite sampling, noise, and omitted dynamics can make a noncausal variable predictive. Keep edge confidence provisional unless strengthened by a suitable causal test.
- Small nested-model gains should not be interpreted as proof of absence when terms act jointly or strongly correlated parents make attribution difficult. Report foldwise results and distinguish an operational prediction threshold from an error-controlled existence test.
- Dense polynomial derivatives can absorb finite-step and measurement-noise effects; compare with a compact mechanistic model and describe the former as an effective sampled-step predictor. Recheck feature/coefficient order in `model.py` and `equations.json`.
- If more data or interventions become available, test edge specificity with independent interventions or conditional methods, then refit and re-run rollout/stability checks. Do not spend a second submission without a concrete improvement; the final submission here scored 0.9947.
```
