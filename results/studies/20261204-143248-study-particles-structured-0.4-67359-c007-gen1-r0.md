# Study: particles · `20261204-143248-study-particles-structured-0.4-67359-c007-gen1-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0664 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 42% | 0.620 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.621 | 0.620 | 1.000 | 100% / 42% | Training acceleration is well predicted by a controlled polynomial of all positions plus velocities, with large self-position and self-cubic terms and damping; one group HAC test supports at least one off-diagonal positi |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (1 open, 5 supported, 1 refuted), 6 tests, 2 decisions; 190 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Read the supplied CSVs independently by recording; each has 4000 rows per recording, dt exactly 0.05 s, no missing/nonfinite entries. Positions are about [-1.84,1.73], velocities about [-3.08,3.44]. Training/validation lag-1 autocorrelations: positions ~0.9986-0.9989, velocities ~0.9698-0.9748. With | inconclusive |
| D1 | 1 | decision | Coverage ledger for episode 1: investigate position→acceleration direct conditional effects, velocity→acceleration effects (especially cross-velocity damping/coupling), and kinematic velocity→position transitions. Treat marginal lag correlations only as screens. First fit controlled acceleration reg | inconclusive |
| H1 | 1 | hypothesis | At least one off-diagonal x_j → v_i edge is nonzero in the specified controlled polynomial acceleration model. · predicts: The joint heteroskedasticity/autocorrelation-robust Wald test for all 24 off-diagonal position-basis coefficients rejects the zero-effect null at family level. | inconclusive |
| H2 | 1 | hypothesis | At least one off-diagonal v_j → v_i edge is nonzero in the controlled acceleration model. · predicts: The HAC joint Wald test for all 12 off-diagonal velocity coefficients rejects at p<0.01. | inconclusive |
| T1 | 1 | test | tests H2 with `test_controlled_classes.py`: velocity: target_wald_p=[0.558998632076, 0.815018820142, 0.414095241419, 0.134612417572] joint_wald=11.4341468 df=12 p=0.492123487022 statistic=0.507876512978. Thus cross-velocity linear coefficients are not jointly distinguishable from zero under the test | refuted |
| H3 | 1 | hypothesis | At least one off-diagonal position source has a direct conditional effect in the controlled additive polynomial acceleration model. · predicts: The joint HAC Wald tail p-value for the 24 cross-position coefficients is below 0.01. · refines H1 | inconclusive |
| T2 | 1 | test | tests H3 with `test_controlled_classes.py`: position: joint_wald=416.874544 df=24 p=2.5576512676e-73 | supported |
| D2 | 2 | decision | Episode 2 strategy: preserve H3 as a group-only training result; do not infer its individual edges. First test the previously unexamined kinematic driver class v_i→x_i, rather than tune the acceleration predictor. Then use held-out recordings for replication of cross-position effects and/or test a m | inconclusive |
| H4 | 2 | hypothesis | At least one of the four own-velocity terms v_i→x_i has a direct conditional effect in the sampled kinematic equation, conditional on all eight current-state variables; this is an existence claim for the four-term family, not a claim that all four effects are nonzero. · predicts: Regress the within- | inconclusive |
| T3 | 2 | test | tests H4 with `test_kinematic.py`: joint_wald=5030199.40784 df=4 p=0 statistic=0; own_velocity_coefficients=[0.99044697, 0.99017861, 0.98983319, 0.98929352] | supported |
| H5 | 2 | hypothesis | At least one off-diagonal position term in the controlled additive polynomial acceleration model has a conditional association in the two unused validation recordings, replicating H3's group-level claim on independent runs; this does not assert every listed edge. · predicts: On validation only, regr | inconclusive |
| T4 | 2 | test | tests H5 with `test_validation_crosspos.py`: joint_wald=287.467809685 df=24 p=5.53942403426e-47 statistic=5.53942403426e-47; offdiag linear and cubic coefficients printed by script | supported |
| H6 | 2 | hypothesis | The training-screened pair x2→v1 has a nonzero direct conditional effect in the controlled additive polynomial acceleration model on the unused validation recordings, where the edge effect is the joint linear and cubic x2 coefficient in the v1 acceleration equation, controlling for every other posit | inconclusive |
| T5 | 2 | test | tests H6 with `test_pair_x2_v1.py`: joint_wald=71.3339716424 df=2 p=3.23612189429e-16 statistic=3.23612189429e-16; x2_linear=0.61930992211 x2_cubic=-0.201770753532 | supported |
| H7 | 2 | hypothesis | Each of the four own-velocity links v_i→x_i has a nonzero conditional coefficient in its linear sampled position-rate equation on the held-out validation recordings, controlling for all eight state variables. The claim concerns every listed edge, not merely at least one. · predicts: On validation, e | inconclusive |
| T6 | 2 | test | tests H7 with `test_kinematic_individual.py`: coefficients=[0.9881255925, 0.9898043672, 0.9906959341, 0.989929526]; wald_chi2=[729681.7867, 745336.15822, 827310.84104, 755027.51735]; p_values=[0.0,0.0,0.0,0.0]; max_p=0 threshold=0.0025 statistic=0 | supported |

Sessions: [s01](20261204-143248-study-particles-structured-0.4-67359-c007-gen1-r0/s01.md) · [s02](20261204-143248-study-particles-structured-0.4-67359-c007-gen1-r0/s02.md)

## The agent's notes at the end

```
 cross-position edges on unused recordings; test a nonlinear pair-distance/interactions rival and/or kinematic v_i→x_i, with an unexamined driver class before tuning prediction. Carry untested all other pairs forward. Separate group from edge-level claims; do not use the validation score alone as causal evidence.

## Episode 1 closeout
- Submission #1 achieved validation one-step R² = 0.6210, above the stated VAR(1) reference 0.5231. This is predictive validation only, not causal validation.
- Truth-free check: mean change R² 0.640 at one step and 0.851 at 10-step rollout on training, but 3-SD pushes diverged (largest move 12.05 data ranges; 1-SD move 1.52 ranges). Equation behavior under extreme pushes is a known deficiency; do not present as robust beyond the sampled attractor.
- Check listed 64 edges against 56 ordered non-self pairs; graph includes self-pairs. In episode 2, use precisely the 56 non-self ordered pairs unless the schema/check clarifies self-loops are intended.
- H1's recorded-statistic encoding (1-p with p tiny rounded to 1) was not accepted by the harness; refined H3 registered p directly and was recorded supported. Prefer numerically stable registered statistics that print directly.
- Next: confirm specific x_j→v_i links on unused recordings, test pairwise-distance/nonlinear interaction alternatives, and examine kinematic v_i→x_i; maintain caveat that HAC over time samples with only three independent train runs is not fully protected against run-level common causes. If feasible, compare controlled equations with shrinkage/baselines and improve push stability without trading away sampled-range performance.


## Episode 2 closeout
- H4/T3: training-system HAC conditional regression of sampled position rates on all state variables finds very large own-velocity slopes (~0.99), group association. H7/T6 independently confirms every own v_i→x_i term on validation with per-edge Bonferroni control (max p=0 under numerical tail underflow). These are strong sampled kinematic conditional effects; intervention language remains qualified.
- H5/T4 independently replicates the group off-diagonal position→acceleration polynomial association on validation (24-df HAC p=5.54e-47); it still does not decide all cross-position pairs. H6/T5 confirms the train-screened x2→v1 pair on validation in the specified linear+cubic controlled model (joint p=3.24e-16).
- Graph ranks H7/H6 individually supported links highest. Remaining pairs are retained and ordered by prior screening scores; they are untested individually, including most x_j→v_i pairs and off-diagonal v_j→v_i. H2 remains a failure to detect a jointly linear off-diagonal velocity class, not individual absences.
- Final check: sampled training rollout looks credible (1-step mean change R²=.640; 10-step=.851), but 3-SD pushes diverge (12.05 data ranges); do not claim robust extrapolation. 52 equation terms and previous validation one-step R²=.621. No additional fitting was attempted after check.
```
