# Study: lorenz3 · `20261204-153338-study-lorenz3-structured-0.4-32485-m001-g2c2-test-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0351 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1993858, Requested 13737. Please try again in 228ms. Visit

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
| 1 (chosen) | 1 | 0.995 | 0.995 | 1.000 | 100% / 23% | The system follows a smooth, strongly coupled three-variable nonlinear flow. Current z2 predicts positive change in z1 (H1); the z1*z3 interaction is present in dz2 (H2); and z1*z2 is present in dz3 (H3). Equations are a |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (4 supported, 1 refuted), 5 tests, 2 decisions; 143 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings and validation 2, each 2500 samples at dt=0.02; dimensionless z1-z3, no missing values. Ranges train consistently z1≈[-18,18], z2≈[-24,24], z3≈[6,45]. Lag-1 autocorrelations are ~0.994, 0.989, 0.983. Across runs and splits, lagged state-to-next-change correlations  | inconclusive |
| H1 | 1 | hypothesis | z2 directly drives z1 dynamics with a positive effect on the next change of z1, conditional on current z1. · predicts: In the pooled training recordings, the coefficient on z2 in a regression of Δz1/dt on an intercept, z1 and z2 is positive and its Newey–West HAC p-value is below 0.01. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: OLS coefficient z2=9.9111; Newey–West SE=0.01238 (lag 100), z=800.28, two-sided p underflowed to 0.0. | supported |
| H2 | 1 | hypothesis | z3 directly affects z2 dynamics, with the effect modulated by z1 (a nonzero z1·z3 term in dz2/dt). · predicts: The z1*z3 coefficient in pooled dz2/dt OLS controlling for intercept, all linear terms, and other pairwise products is nonzero with Newey–West HAC p<0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: z1*z3 coefficient=-0.87944, HAC SE=0.008465, z=-103.89, p underflowed to 0.0; other coefficients were printed by the script. | supported |
| H3 | 1 | hypothesis | The z1·z2 interaction drives z3 dynamics; dz3/dt contains a nonzero z1*z2 term. · predicts: In pooled dz3/dt regression with linear terms and all pairwise products, the z1*z2 coefficient is nonzero with Newey–West HAC p<0.01. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: z1*z2 coefficient=0.98885, HAC SE=0.0009648, z=1024.96, p underflowed to 0.0; full coefficients [18.3241, 0.2375, -0.0713, -3.4062, 0.98885, -0.00604, -0.00015]. | supported |
| D1 | 1 | decision | Use a pooled quadratic polynomial vector field fitted by least squares to within-recording finite-difference rates, and implement its Euler one-step map at dt=0.02. Core cross-variable interactions are stable across the three training recordings and supported by H1–H3; the empirical fit is preferred | inconclusive |
| H4 | 2 | hypothesis | Adding z3-dependent terms (z3, z1*z3, z2*z3, z3^2) to a z1,z2 quadratic model does not materially improve prediction of dz1/dt on an independent training recording; this is a predictive screen for a direct z3→z1 contribution, not proof of causal absence. · predicts: Leave-one-recording-out pooled va | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: Leave-one-recording-out relative held-out MSE reduction from adding z3-dependent terms was 0.6060, 0.5811, and 0.5862 in the three folds; aggregate reduction=0.5915306583424323 (base SSE=197633.15, augmented SSE=80727.08). | refuted |
| H5 | 2 | hypothesis | The z1*z3 interaction contributes negatively to dz1/dt after controlling the full quadratic state basis, and this interaction replicates in each independent training recording. · predicts: For each recording, the z1*z3 coefficient will be negative with a two-sided lag-100 Newey-West p-value below 0. | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: Per-run z1*z3 coefficients, HAC SEs, and p-values were: run 0 -0.0829052 (0.0030953), p=4.89231e-158; run 1 -0.0768973 (0.0032911), p=9.65317e-121; run 2 -0.0820884 (0.0031069), p=7.76883e-154. Maximum p-value=9.653169086295018e-121. | supported |
| D2 | 2 | decision | The unresolved z3→z1 direction is now retained as a supported, lower-to-moderate-confidence edge: adding z3-dependent terms yielded a large held-out improvement in all three leave-one-recording-out folds, and the conditional z1*z3 coefficient in dz1/dt was negative and HAC-significant in each run. K | inconclusive |

Sessions: [s01](20261204-153338-study-lorenz3-structured-0.4-32485-m001-g2c2-test-r1/s01.md) · [s02](20261204-153338-study-lorenz3-structured-0.4-32485-m001-g2c2-test-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 handoff

The system was studied from three independent 2500-point training runs and two validation runs (dt=0.02). The submitted quadratic finite-difference vector-field fit, used as an Euler step, achieved validation one-step change R²=0.9947 (VAR(1) reference=0.4849). Training-only check reported R²=0.995 at 1 step and 0.997 at 10 steps.

Supported notebook hypotheses: H1 z2→z1 positive conditional association (estimate 9.911; HAC lag-100 SE 0.01238); H2 z1*z3 is a nonzero term in dz2 (estimate -0.8794, SE 0.00846), supporting z1→z2 and z3→z2; H3 z1*z2 is nonzero in dz3 (estimate 0.9888, SE 0.000965), supporting z1→z3 and z2→z3. All HAC p-values underflowed to 0. These tests support associations/interactions, not definitive causal isolation, and differenced measurement noise may bias coefficients.

Unresolved: z3→z1 is a low-score candidate in graph.json, not tested for absence. Equations contain a quadratic least-squares fit; do not assume every small coefficient reflects mechanism.

Next: inspect the lab and current workspace before replacing anything. If another episode permits further work, screen/test z3→z1 with an appropriate conditional or held-out method, probe noise/parameter stability, and maintain the already strong validation result. Use the independent data report and training-only `check`; do not fit on validation. Submission #1 used; episode 1 ends now.
```
