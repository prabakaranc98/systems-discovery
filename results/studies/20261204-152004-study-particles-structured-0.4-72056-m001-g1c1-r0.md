# Study: particles · `20261204-152004-study-particles-structured-0.4-72056-m001-g1c1-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0729 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 82% / 45% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.523 | 0.522 | 1.000 | 82% / 45% | The system is consistent with nearly kinematic position updates and damped, coupled approximately linear accelerations. Six position-to-acceleration effects were supported by family-adjusted HAC tests after controlling a |
| 2 | 2 | 0.523 | 0.522 | 1.000 | 82% / 45% | The data support several conditional linear associations: six cross-position x->acceleration effects from episode 1, v1->x1, and all four diagonal velocity-to-acceleration damping effects (H9-H12, independently replicate |
| 3 | 2 | 0.523 | 0.522 | 1.000 | 82% / 45% | The data support six conditional cross-position linear effects on acceleration and v1->x1, alongside independently replicated diagonal velocity damping effects v1->v1 through v4->v4. These are conditional observational e |

## Discovery trace (lab notebook)

1 observations, 18 hypotheses (12 supported, 6 inconclusive), 18 tests, 3 decisions; 267 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Report: train 12,000 rows in 3 independent recordings; validation 8,000 rows in 2. Every series has dt=0.05 s and no missing values; columns x1..x4,v1..v4. Positions range roughly -1.84..1.71 training and -1.83..1.73 validation; velocities roughly -3.08..3.44 and -3.28..3.18. User supplies x units a | inconclusive |
| H1 | 1 | hypothesis | The conditional linear effect of current x1 on next-step acceleration of particle 2 is nonzero after controlling all current positions and velocities. · predicts: In a recording-fixed-effects acceleration regression, the x1 coefficient for v2 has Holm-adjusted HAC p<0.05 among 12 cross-position effe | inconclusive |
| H2 | 1 | hypothesis | The conditional linear effect of current x2 on next-step acceleration of particle 1 is nonzero after controlling all current positions and velocities. · predicts: The x2 coefficient for acceleration v1 has Holm-adjusted HAC p<0.05 among 12 cross-position effects. | inconclusive |
| H3 | 1 | hypothesis | The conditional linear effect of current x2 on next-step acceleration of particle 3 is nonzero after controlling all current positions and velocities. · predicts: The x2 coefficient for acceleration v3 has Holm-adjusted HAC p<0.05 among the 12 cross-position effects. | inconclusive |
| H4 | 1 | hypothesis | The conditional linear effect of current x3 on next-step acceleration of particle 2 is nonzero after controlling all current positions and velocities. · predicts: The x3 coefficient for acceleration v2 has Holm-adjusted HAC p<0.05 among the 12 cross-position effects. | inconclusive |
| H5 | 1 | hypothesis | The conditional linear effect of current x3 on next-step acceleration of particle 4 is nonzero after controlling all current positions and velocities. · predicts: The x3 coefficient for acceleration v4 has Holm-adjusted HAC p<0.05 among the 12 cross-position effects. | inconclusive |
| H6 | 1 | hypothesis | The conditional linear effect of current x4 on next-step acceleration of particle 3 is nonzero after controlling all current positions and velocities. · predicts: The x4 coefficient for acceleration v3 has Holm-adjusted HAC p<0.05 among the 12 cross-position effects. | inconclusive |
| T1 | 1 | test | tests H1 with `cond_effects.py`: x1->v2 conditional coefficient=0.3710181, HAC SE=0.0701820, z=5.2865; raw p=1.247e-7; Holm-adjusted p=1.371e-6 across 12 cross-position tests. | supported |
| T2 | 1 | test | tests H2 with `cond_effects.py`: x2->v1 coefficient=0.4014150, HAC SE=0.0733775, z=5.4705; raw p=4.487e-8; Holm-adjusted p=5.384e-7 across 12 tests. | supported |
| T3 | 1 | test | tests H3 with `cond_effects.py`: x2->v3 coefficient=0.3069266, HAC SE=0.0721655, z=4.2531; raw p=2.108e-5; Holm-adjusted p=0.0002108. | supported |
| T4 | 1 | test | tests H4 with `cond_effects.py`: x3->v2 coefficient=0.3354737, HAC SE=0.0849202, z=3.9505; raw p=7.80e-5; Holm-adjusted p=0.000624. | supported |
| T5 | 1 | test | tests H5 with `cond_effects.py`: x3->v4 coefficient=0.2959751, HAC SE=0.0794430, z=3.7256; raw p=0.0001948; Holm-adjusted p=0.001364. | supported |
| T6 | 1 | test | tests H6 with `cond_effects.py`: x4->v3 coefficient=0.3101333, HAC SE=0.0737004, z=4.2080; raw p=2.576e-5; Holm-adjusted p=0.0002318. | supported |
| H7 | 1 | hypothesis | The x1→v2 conditional linear acceleration effect found in training recurs in independent validation recordings when controlling all current states. · predicts: In validation, Holm-adjusted HAC p<0.05 for the x1 coefficient in the v2 acceleration equation among 12 cross-position coefficients. · refin | inconclusive |
| T7 | 1 | test | tests H7 with `cond_validation.py`: Validation x1->v2 coefficient=0.3354590, HAC SE=0.0938176, z=3.5756, raw p=0.0003494, Holm-adjusted p=0.003843 across 12 cross-position tests. | supported |
| H8 | 1 | hypothesis | Current v1 has a nonzero conditional linear effect on the one-step rate of change of x1, controlling all other current states. · predicts: The v1 coefficient in dx1/dt regression exceeds zero significantly (two-sided) after Holm correction among the four own-particle velocity→position tests. | inconclusive |
| T8 | 1 | test | tests H8 with `kinematic.py`: v1->x1 conditional coefficient=0.99043062 per second, Holm-adjusted HAC p=0 (numerical underflow; effectively <1e-300) across four own kinematic pairs. Same coefficients ≈0.989–0.990 for all four. | supported |
| D1 | 1 | decision | Found six cross-position linear conditional acceleration effects: x1→v2 and x2→v1, x2→v3, x3→v2, x3→v4, x4→v3, with training Holm/HAC support; x1→v2 independently confirmed in validation. A kinematic v1→x1 effect is supported, consistent with all four own velocity-to-position slopes ≈0.99. The untes | inconclusive |
| H9 | 2 | hypothesis | Current v1 has a nonzero conditional linear effect on next-step acceleration of particle 1, controlling all four current positions, all four velocities, and recording intercepts. · predicts: The v1 coefficient in the v1 acceleration regression is nonzero; among all 16 velocity-to-acceleration coeffi | inconclusive |
| H10 | 2 | hypothesis | Current v2 has a nonzero conditional linear effect on next-step acceleration of particle 2, controlling all four current positions, all four velocities, and recording intercepts. · predicts: The v2 coefficient in the v2 acceleration regression is nonzero; among all 16 velocity-to-acceleration coeffi | inconclusive |
| H11 | 2 | hypothesis | Current v3 has a nonzero conditional linear effect on next-step acceleration of particle 3, controlling all four current positions, all four velocities, and recording intercepts. · predicts: The v3 coefficient in the v3 acceleration regression is nonzero; among all 16 velocity-to-acceleration coeffi | inconclusive |
| H12 | 2 | hypothesis | Current v4 has a nonzero conditional linear effect on next-step acceleration of particle 4, controlling all four current positions, all four velocities, and recording intercepts. · predicts: The v4 coefficient in the v4 acceleration regression is nonzero; among all 16 velocity-to-acceleration coeffi | inconclusive |
| T9 | 2 | test | tests H9 with `velocity_effects.py`: Training coefficient -0.51402943, Holm p=1.27435306e-65; validation independent coefficient -0.61638123, Holm p=1.94392535e-38. Family was all 16 conditional velocity-to-acceleration coefficients. | supported |
| T10 | 2 | test | tests H10 with `velocity_effects.py`: Training coefficient -0.52437727, Holm p=5.05340466e-50; validation independent coefficient -0.56470127, Holm p=2.61901754e-41. Family was all 16 conditional velocity-to-acceleration coefficients. | supported |
| T11 | 2 | test | tests H11 with `velocity_effects.py`: Training coefficient -0.57009720, Holm p=3.78326319e-48; validation independent coefficient -0.51251857, Holm p=3.20738599e-31. Family was all 16 conditional velocity-to-acceleration coefficients. | supported |
| T12 | 2 | test | tests H12 with `velocity_effects.py`: Training coefficient -0.55153370, Holm p=2.59036971e-55; validation independent coefficient -0.58402046, Holm p=4.28985083e-34. Family was all 16 conditional velocity-to-acceleration coefficients. | supported |
| H13 | 2 | hypothesis | The conditional linear x1 coefficient in particle 3's acceleration is practically negligible: absolute effect is below 0.1 acceleration units per position unit, controlling all current state variables and recording intercepts. · predicts: On untouched validation recordings, the family-wise 95% Bonfe | inconclusive |
| H14 | 2 | hypothesis | The conditional linear x1 coefficient in particle 4's acceleration is practically negligible: absolute effect is below 0.1 acceleration units per position unit, controlling all current state variables and recording intercepts. · predicts: On untouched validation recordings, the family-wise 95% Bonfe | inconclusive |
| H15 | 2 | hypothesis | The conditional linear x2 coefficient in particle 4's acceleration is practically negligible: absolute effect is below 0.1 acceleration units per position unit, controlling all current state variables and recording intercepts. · predicts: On untouched validation recordings, the family-wise 95% Bonfe | inconclusive |
| H16 | 2 | hypothesis | The conditional linear x3 coefficient in particle 1's acceleration is practically negligible: absolute effect is below 0.1 acceleration units per position unit, controlling all current state variables and recording intercepts. · predicts: On untouched validation recordings, the family-wise 95% Bonfe | inconclusive |
| H17 | 2 | hypothesis | The conditional linear x4 coefficient in particle 1's acceleration is practically negligible: absolute effect is below 0.1 acceleration units per position unit, controlling all current state variables and recording intercepts. · predicts: On untouched validation recordings, the family-wise 95% Bonfe | inconclusive |
| H18 | 2 | hypothesis | The conditional linear x4 coefficient in particle 2's acceleration is practically negligible: absolute effect is below 0.1 acceleration units per position unit, controlling all current state variables and recording intercepts. · predicts: On untouched validation recordings, the family-wise 95% Bonfe | inconclusive |
| T13 | 2 | test | tests H13 with `unresolved_x_effects.py`: Validation coefficient -0.16183217, HAC SE 0.08935923, simultaneous CI [-0.39758480, 0.07392047], max absolute endpoint 0.39758480. | inconclusive |
| T14 | 2 | test | tests H14 with `unresolved_x_effects.py`: Validation coefficient -0.15285898, HAC SE 0.08714106, simultaneous CI [-0.38275950, 0.07704155], max absolute endpoint 0.38275950. | inconclusive |
| T15 | 2 | test | tests H15 with `unresolved_x_effects.py`: Validation coefficient 0.02732852, HAC SE 0.07988476, simultaneous CI [-0.18342803, 0.23808508], max absolute endpoint 0.23808508. | inconclusive |
| T16 | 2 | test | tests H16 with `unresolved_x_effects.py`: Validation coefficient -0.10430234, HAC SE 0.08256084, simultaneous CI [-0.32211908, 0.11351440], max absolute endpoint 0.32211908. | inconclusive |
| T17 | 2 | test | tests H17 with `unresolved_x_effects.py`: Validation coefficient -0.15633315, HAC SE 0.08184926, simultaneous CI [-0.37227257, 0.05960627], max absolute endpoint 0.37227257. | inconclusive |
| T18 | 2 | test | tests H18 with `unresolved_x_effects.py`: Validation coefficient 0.02192141, HAC SE 0.07865412, simultaneous CI [-0.18558840, 0.22943122], max absolute endpoint 0.22943122. | inconclusive |
| D2 | 2 | decision | Episode 2 coverage prioritized the previously untested velocity-driver class: all 16 conditional v->acceleration coefficients were tested with Holm/HAC, and each diagonal damping coefficient was independently confirmed on validation. I then revisited the six training-screened unresolved x->accelerat | supported |
| D3 | 2 | decision | Pre-submission check is acceptable for this modest linear model: training change-R² is .533 at one step and .537 at ten; 1/3-SD push responses are bounded over ten steps (largest move .48/.70 data range); 40 terms; graph lists all 56 non-self pairs. This is credible rollout/stability, not a causal t | supported |

Sessions: [s01](20261204-152004-study-particles-structured-0.4-72056-m001-g1c1-r0/s01.md) · [s02](20261204-152004-study-particles-structured-0.4-72056-m001-g1c1-r0/s02.md)

## The agent's notes at the end

```
Major unexamined driver class: v→acceleration effects (including diagonal damping and cross-velocity influences) are in the fitted equation but were not separately tested. Test this before further one-step predictor tuning.
- Untested/ unresolved x→v pairs from family: x1→v3, x1→v4, x2→v4, x3→v1, x4→v1, x4→v2. Training non-significance is not evidence of absence. Test equivalence bounds or independent replication if making absence claims.
- Possible rival: nonlinear relative-position force (e.g. curved/nonlinear pair effects) could explain residuals and linear coefficients. Use a preregistered conditional nonlinear comparison on held-out recordings, with error control; distinguish predictive improvement from direct conditional existence.
- Re-run data report and build on `lab.jsonl`; first episode had no push experiments beyond truth-free check.

## Episode 2 results / final ledger
- Tested the formerly unexamined velocity-driver class first. `velocity_effects.py` tested all 16 conditional velocity-to-acceleration coefficients with HAC bandwidth 100 and Holm adjustment. Diagonal damping v1→v1, v2→v2, v3→v3, v4→v4 had training adjusted p-values 1.27e-65, 5.05e-50, 3.78e-48, 2.59e-55, respectively; each independently replicated with same sign in validation (adjusted p-values 1.94e-38, 2.62e-41, 3.21e-31, 4.29e-34). H9–H12 supported as conditional linear associations after controlling all current state variables, not intervention-identified effects. Other velocity-source coefficients did not pass tests but remain undecided.
- `unresolved_x_effects.py` tested the six previously unresolved cross-position candidates on validation, after training screening, using simultaneous 95% Bonferroni HAC intervals. None fit within the predeclared ±0.1 coefficient equivalence band: max endpoints ranged .229–.398. H13–H18 are inconclusive, not evidence of absence; validation intervals are wide and some estimates sizable.
- Final graph is corrected to all 56 non-self ordered pairs. The six prior supported cross-position effects and supported v1→x1 get high scores; other edges are ranked by absolute conditional HAC-z screening and are explicitly provisional, not decided. Self-edge effects are not represented in expected graph universe (56 non-self pairs), though damping terms remain in the equations.
- Final check: training rollout change-R² .533 at 1 step/.537 at 10; max push moves .48/.70 data range for 1/3 SD over 10 steps; 40 terms; 56/56 graph pairs. Previous submission validation R² .5228 essentially matches VAR reference .523, so no validated prediction gain. Maintain simple linear update; nonlinearity and intervention responses are unsupported.
- Outstanding questions: the six unresolved x→v pairs lack meaningful-equivalence evidence; cross-velocity effects and off-diagonal v→x links remain unresolved; possible nonlinear relative-position force was not tested. Existing positive linear effects may still reflect unmeasured/common dynamics or measurement issues.
```
