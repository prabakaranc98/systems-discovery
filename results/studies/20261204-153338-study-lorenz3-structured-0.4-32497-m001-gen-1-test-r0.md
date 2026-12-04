# Study: lorenz3 · `20261204-153338-study-lorenz3-structured-0.4-32497-m001-gen-1-test-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0656 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 54% | 0.977 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.487 |
| SINDy (equations, model) | – | 100% / 12% | 0.996 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.977 | 0.977 | 1.000 | 100% / 54% | The data are consistent with a Lorenz-like three-variable flow: z1 changes with z2 and itself; z2 has a z1 effect modulated by z3; z3 has a z1*z2 dependence and self-decay. Supported conditional effects are z2→z1 (H1), z |
| 2 | 2 | 0.977 | 0.977 | 1.000 | 100% / 54% | A bilinear Lorenz-like discrete-time update fitted from centered finite-difference derivatives predicts one-step changes well and rolls out credibly for ten training steps. The tested conditional observational edges are  |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (6 supported, 2 inconclusive), 8 tests, 2 decisions; 194 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Three train and two validation recordings, each 2500 samples spanning t=0..49.98 at dt=0.02; z1,z2,z3 dimensionless, no missing values. Training ranges roughly z1[-18.21,18.20], z2[-24.29,24.46], z3[5.75,45.49]; validation similar with z3 down to 3.10. Lag-1 autocorrelations are very high (~.994,.98 | inconclusive |
| H1 | 1 | hypothesis | z2 has a positive direct conditional effect on the instantaneous change in z1, controlling z1 (linear local effect), in the observed state range. · predicts: The z2 coefficient in a centered-difference regression dz1/dt ~ z1 + z2 will have a positive familywise-adjusted block-bootstrap lower confide | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Recording coefficients 9.6205, 9.6303, 9.6446; respective 99.17% block-bootstrap lower bounds 9.5917, 9.5837, 9.6083. Registered minimum lower bound = 9.583714980687253. | supported |
| H2 | 1 | hypothesis | At z2=0, z1 has a negative local direct conditional effect on dz3/dt, controlling z2, z3 and the interaction z1*z2; the effect is the coefficient of z1 in this specified bilinear model. · predicts: The z1 coefficient is negative in both independent validation recordings and its recording-wise 99.17% | inconclusive |
| H3 | 1 | hypothesis | z3 has a negative conditional effect on dz2/dt when z1=1, through the specified z1*z3 interaction; controls are z1, z2, and z1*z3's other model terms. · predicts: The coefficient of z1*z3 in dz2/dt is negative, with a 99.17% block-bootstrap upper confidence bound below zero in both validation record | inconclusive |
| T2 | 1 | test | tests H3 with `test_h3.py`: Validation recording coefficients -0.90249 and -0.90311; 99.17% upper bounds -0.89907 and -0.89582; maximum = -0.8958221289506136. | supported |
| H4 | 1 | hypothesis | At z3=15 (within observed support), z1 has a positive direct conditional effect on dz2/dt in the bilinear local model, controlling z2 and z3; the effect is β_z1 + 15·β_(z1*z3). · predicts: This conditional-effect contrast is positive with a 99.17% block-bootstrap lower bound above zero in both valid | inconclusive |
| T3 | 1 | test | tests H4 with `test_h4.py`: Validation recording conditional effects at z3=15 were 10.8352 and 10.8801; 99.17% lower bounds 10.7139 and 10.6783; minimum = 10.678297289667602. | supported |
| H5 | 1 | hypothesis | At z1=1, z2 has a positive direct conditional effect on dz3/dt in a bilinear model, controlling z1 and z3; effect is β_z2 + β_(z1*z2). · predicts: The contrast is positive with adjusted 99.17% block-bootstrap lower bounds above zero in both validation runs. | inconclusive |
| D1 | 2 | decision | Episode 2 begins by preserving the existing evidence rather than resetting it. Data report O1 already exists and was reproduced in episode 1. Carry H2 (z1→z3 effect only at z2=0, open), H5 (z2→z3 at z1=1, open), and untested z3→z1 explicitly. The training-only check shows good 10-step rollout R²=.95 | inconclusive |
| H6 | 2 | hypothesis | At z1=0, z3 has a negative additive local conditional effect on dz1/dt, controlling z1 and z2, as estimated by a centered finite-difference linear regression with intercept, z1, z2, and z3, on the observed support. · predicts: In each of the two unused validation recordings, the 99.17% block-bootstr | inconclusive |
| T4 | 2 | test | tests H2 with `test_h2.py`: Validation recording 0 coefficient 0.0227476, 99.17% upper 0.111964; recording 1 coefficient 0.0433899, upper 0.101449. Maximum upper endpoint = 0.111964. | inconclusive |
| T5 | 2 | test | tests H6 with `test_h6.py`: Validation recording 0 z3 coefficient estimate 0.0029593, 99.17% upper 0.0163728; recording 1 estimate 0.00311295, upper 0.0223134. Maximum upper endpoint = 0.0223134. | inconclusive |
| T6 | 2 | test | tests H5 with `test_h5.py`: Validation recording 0 z2 contrast at z1=1 = 0.933843, 99.17% lower 0.864537; recording 1 contrast = 0.917815, lower 0.863541. Minimum lower endpoint = 0.863541. | supported |
| H7 | 2 | hypothesis | In both validation recordings, z2 has a positive additive conditional effect on dz1/dt controlling z1 (the same local linear contrast as H1), independently confirming the observational effect on unused recordings. · predicts: The minimum of the two recording-specific 99.17% block-bootstrap lower bou | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: Validation recording 0 coefficient 9.65469, 99.17% lower endpoint 9.61830; recording 1 coefficient 9.62095, lower endpoint 9.60031. Minimum lower endpoint = 9.600312. | supported |
| H8 | 2 | hypothesis | At z2=15, z1 has a positive local conditional effect on dz3/dt in a bilinear model, controlling z1,z2,z3 and z1*z2; this is a state-specific refinement of the unresolved zero-z2 contrast H2. · predicts: Both validation recordings have a positive 99.17% block-bootstrap lower bound for beta_z1 + 15*be | inconclusive |
| T8 | 2 | test | tests H8 with `test_h8.py`: At z2=15, validation recording 0 conditional z1 effect = 14.3093, 99.17% lower endpoint 14.1999; recording 1 = 14.3169, lower endpoint 14.2418. Minimum lower endpoint = 14.199929. | supported |
| D2 | 2 | decision | Resolve the apparent H2/H8 tension narrowly: H2's coefficient/contrast at z2=0 remains inconclusive (upper endpoint 0.112 > 0), while its prespecified refinement H8 found a strongly positive conditional z1 effect at z2=15 (lower endpoint 14.20 in both validation runs). These are different state-cond | inconclusive |

Sessions: [s01](20261204-153338-study-lorenz3-structured-0.4-32497-m001-gen-1-test-r0/s01.md) · [s02](20261204-153338-study-lorenz3-structured-0.4-32497-m001-gen-1-test-r0/s02.md)

## The agent's notes at the end

```
: 10-step rollout R²=.959, push maxima 1.26x/1.91x range at 1/3 SD, 13 equation terms, and six of six graph pairs listed. High fit does not verify every causal edge or unrestricted long-run behavior.

## Episode 2 agenda
1. Inspect returned study state, then run `check` early; diagnose multistep drift and push stability. Compare with persistence/VAR and simplify or revise if needed.
2. Carry unresolved H5 and H2 forward explicitly; test the unexamined z1*z2→z3 interaction on unused recordings and/or assess z2→z3 at z1=1 with blockwise, recording-held-out confirmation. Distinguish H2's zero-state contrast from a broad edge claim.
3. Investigate the z3→z1 branch using an adequately powered conditional test; if claiming absence, use equivalence bounds rather than nonsignificance. Record hypotheses before tests and adjust for all six screened pairs.
4. Seek a second method or intervention-style push checks for causal direction. Treat finite-difference OLS as conditional association unless direct-effect assumptions are justified.
5. Revise model if warranted, run `check`, record deficiencies, and submit with only supported hypotheses cited. Use a second submission only after a meaningful fix.

## Episode 2 final ledger and submission decision
- H2 was tested on held-out validation runs with the original contrast at z2=0. Estimate coefficients were .0227 and .0434; maximum 99.17% upper endpoint=.112. Inconclusive; this is not evidence of absence.
- H5 supported on both validation runs: at z1=1, z2's conditional effect on dz3/dt was .934 and .918; minimum 99.17% lower endpoint=.864.
- H6 investigated previously untested z3→z1. Additive coefficient at z1=0 was .0030 and .0031; maximum upper endpoint=.0223. Inconclusive; do not claim absence or an effect.
- H7 replicated H1 on independent validation recordings: z2 effect on dz1/dt given z1 was ~9.65, 9.62; minimum adjusted lower endpoint 9.600. Supports same narrow conditional observational effect.
- H8 refined H2 at z2=15: z1 effect on dz3/dt in bilinear model was ~14.31 in both validation recordings; minimum adjusted lower endpoint=14.200. Supported only at that state. This is not in tension with H2, which was the contrast at z2=0.
- Previous supported results retained: H1, H3, H4. H3/H4 are state-specific conditional effects in dz2/dt; they are not broad intervention proofs.
- Training-only `check`: 1-step change R²=.976, 10-step rollout R²=.959; 1-SD and 3-SD push max displacement 1.26x and 1.91x data range over 10 steps; 13 terms; graph coverage 6/6. Existing episode-1 submission gave validation one-step R²=.977, well above persistence 0 and VAR .485. No validation-based coefficient tuning was performed in episode 2.
- Final graph ranks H1/H3/H4/H5/H7/H8-supported pairs high. z3→z1 remains a low-ranked unresolved candidate (H6 inconclusive), not omitted. Equations retain the fitted bilinear predictive structure but individual terms beyond tested contrasts are not all separately established as causal.
```
