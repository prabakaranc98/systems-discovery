# Study: particles · `20261205-140929-study-particles-structured-0.5-15593-c010-v05-r3`

Experiment E014 · harness agent-study 0.5.0 · model `gpt-6-luna` · 2 episodes · $0.0470 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | 82% / 82% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.524 | 0.523 | 1.000 | 82% / 50% | Four particles behave as damped, coupled oscillators. Each velocity drives its own position kinematically, each position provides a restoring acceleration, and nearest-neighbor positions exert symmetric coupling. The sub |
| 2 (chosen) | 2 | 0.523 | 0.522 | 1.000 | 82% / 82% | The system is a chain of four damped, linearly coupled oscillators: each position derivative is its own velocity, and each acceleration has a restoring self-position term, positive coupling from adjacent positions, and n |
| 3 | 2 | 0.524 | 0.523 | 1.000 | 82% / 50% | The dynamics follow damped coupled linear motion with exact first-order kinematics; supported effects are negative self-position restoring force, positive nearest-neighbor position coupling, and negative self-velocity da |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (4 supported, 1 refuted), 5 tests, 1 decisions; 750 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training report: 3 separate 4000-step recordings (12000 rows), 0.05-s sampling, eight variables x1..x4 and v1..v4 with no missing values. Positions span roughly [-1.84,1.71] and velocities [-3.08,3.44]; position lag-1 autocorrelations ~0.9986 and velocity ~0.972. Lagged state-to-next-increment corre | inconclusive |
| H1 | 1 | hypothesis | Each particle has a restoring self-position effect on its own velocity derivative: x_i directly drives v_i (negative coefficient), for i=1..4. · predicts: In a simultaneous linear regression of Δv_i/0.05 on all eight current states, each own-position coefficient is negative and has Newey–West HAC p< | inconclusive |
| T1 | 1 | test | tests H1 with `test_self.py`: max_p 3.852283181731864e-51 | supported |
| H2 | 1 | hypothesis | Each velocity directly drives its corresponding position derivative (the kinematic relation v_i → x_i). · predicts: In simultaneous linear regression of Δx_i/0.05 on all current states, each own-velocity coefficient is positive with one-sided HAC p<0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `test_kin.py`: max_p 0 | supported |
| H3 | 1 | hypothesis | Neighboring particles are linearly coupled: each adjacent position drives the other particle's velocity derivative, with positive coefficients (x2→v1, x1→v2, x3→v2, x2→v3, x4→v3, x3→v4). · predicts: In multivariate regressions of each acceleration on the full current state, all six specified cross-p | inconclusive |
| T3 | 1 | test | tests H3 with `test_neighbors.py`: max_p 1.0446041355902177e-05 | supported |
| H4 | 1 | hypothesis | Each particle has linear velocity damping: its own velocity drives its own acceleration negatively. · predicts: With all positions and velocities as covariates, each own-velocity coefficient in the acceleration regression is negative and one-sided HAC p<0.01; statistic is the maximum p over four par | inconclusive |
| T4 | 2 | test | Test H4: full-state acceleration regressions estimate negative diagonal velocity coefficients in all four particles; max one-sided HAC p=9.379864032333853e-50. | supported |
| H5 | 2 | hypothesis | A parsimonious damped nearest-neighbor oscillator (each acceleration depends only on own position, immediate-neighbor positions, and own velocity) predicts held-out recording accelerations better than an unrestricted linear full-state model. · predicts: Leave-one-recording-out acceleration change pr | inconclusive |
| T5 | 2 | test | LOO by training recording: structured acceleration model R²=0.06585465351375464 versus full-state R²=0.06498590178290875, delta=0.0008687517308458848, below registered 0.001 predictive gain threshold. | refuted |
| D1 | 2 | decision | H4 now has strong HAC evidence of negative own-velocity acceleration effects, while the preregistered CV test found no material benefit from pruning to nearest-neighbor terms (gain 0.00087 < 0.001). Retain the conservative linear damped nearest-neighbor physical structure for reported equations/grap | inconclusive |

Sessions: [s01](20261205-140929-study-particles-structured-0.5-15593-c010-v05-r3/s01.md) · [s02](20261205-140929-study-particles-structured-0.5-15593-c010-v05-r3/s02.md)

## The agent's notes at the end

```
# Episode 2 notes — four-particle system

## What I did
- Continued from episode 1's report and findings; did not repeat the initial data report.
- Successfully completed the pre-registered own-velocity damping test H4. Full-state acceleration regression with run-wise lag-50 Newey–West errors gave all four negative own-velocity coefficients; largest one-sided p-value was 9.379864032333853e-50 (supported).
- Tested whether a parsimonious own-position/neighbor-position/own-velocity acceleration model materially beat a full-state linear model. Leave-one-recording-out acceleration R² was 0.06585465 vs 0.06498590, delta 0.00086875; below the preregistered 0.001 criterion, so H5 was refuted as a claim of material predictive gain. This test has only three independent held-out runs and little power to resolve such a small difference.
- The structural model's truth-free check was stable (10-step change R² 0.535; pushes up to 3 SD moved at most 0.71 data ranges). Its validation one-step change R² was 0.5227. Restoring the full-state model from the earlier submission produced 0.5236, so retained the latter for final hand-in. The score gain over the stated VAR(1) reference 0.5231 is small; it does not verify the graph.

## Current scientific account
- Supported existence claims: own-position restoring effects H1 (max p 3.852283181731864e-51), kinematic velocity-to-position effects H2 (p underflowed to 0), neighboring position-to-acceleration effects H3 (max p 1.0446041355902177e-05), and own-velocity damping H4 (max p 9.379864032333853e-50). All use simultaneous full-state regression with within-recording HAC uncertainty, but observational conditional associations are not proof against every omitted/noisy mechanism.
- Physical account: consistent with a damped, linearly coupled chain. Full-model weak cross terms remain in the predictive equations but were not granted independent graph support. Unaddressed pairs remain untested, not absent.
- Current graph ranks the H1–H4 supported edges above all untested pairs. Equations/model were checked for rollout and perturbation stability. Final submission validation R²: 0.5236.

## Next
- Do not redo O1. If another episode were available, test additional edges with pre-registered, multiple-comparison-aware conditional inference and independent recording replication; distinguish non-neighbor position effects from a chain model.
- For prediction, use genuinely recording-level CV, compare full and physically constrained models with uncertainty across held-out recordings, and avoid reading too much into sub-0.001 R² differences with only three training recordings.
- Consider nonlinear force/damping terms only with a specific preregistered test and held-out recordings. Preserve stability checks. Update graph scores so unsupported pairs are neutral and omit edges only after a valid absence test.
```
