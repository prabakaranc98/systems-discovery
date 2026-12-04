# Study: particles · `20261204-152000-study-particles-structured-0.4-72057-m001-g1c2-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0582 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 82% / 100% | 0.523 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.523 | 0.523 | 1.000 | 82% / 100% | Four coupled oscillatory particles with local restoring positions and viscous damping: train supports conditional own-position effects on acceleration for all particles (H4), a group-level direct off-diagonal position ef |
| 2 | 2 | 0.523 | 0.523 | 1.000 | 82% / 100% | The best-supported structure is approximately kinematic x_i-dot=v_i with damped, linearly coupled accelerations: each particle has a negative own-position restoring coefficient and a negative own-velocity term, while obs |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (1 open, 4 supported, 3 inconclusive), 7 tests, 0 decisions; 247 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Three independent train recordings and two validation recordings, each 4000 rows at 0.05 s; no missing values. Variables x1..x4 positions (physical length units) range roughly [-1.84,1.71] train and v1..v4 velocities (length/s) roughly [-3.08,3.44]. Position lag-1 autocorrelation ~0.9986; velocity ~ | inconclusive |
| H1 | 1 | hypothesis | At least one of the 12 off-diagonal position-to-acceleration links x_j -> v_i (i != j) has a nonzero direct linear conditional effect in the observed operating regime, conditional on all four positions and all four current velocities, with recording intercepts. · predicts: A simultaneous family-wise | inconclusive |
| T1 | 1 | test | tests H1 with `test_adjacent.py`: n=11997, HAC lags=20. Minimum Bonferroni-adjusted p=3.9667058074325803e-08 at x2->v1. Other adjacent coefficients also significant: x1->v2 (7.59e-7), x3->v2 (4.87e-5), x2->v3 (3.50e-5), x4->v3 (2.46e-5), x3->v4 (9.78e-4); remaining six nonadjacent estimates not sign | supported |
| H2 | 1 | hypothesis | Each of the six adjacent-position links x_j -> v_i (j=i±1) has a positive direct linear conditional effect on one-step acceleration, controlling all positions, all velocities and recording intercepts in the independent validation recordings. · predicts: All six separately estimated adjacent-position | inconclusive |
| T2 | 1 | test | tests H2 with `test_adj_confirm.py`: Validation-only fits: six coefficients positive. Raw HAC p-values respectively 1.883e-5, 3.303e-5, 0.02556, 0.02590, 0.0002259, and 0.001721; maximum raw p=0.0258988, above predeclared 0.008333 cutoff. | inconclusive |
| H3 | 1 | hypothesis | At least one particle's own current velocity has a nonzero direct conditional linear effect on its acceleration, controlling all positions and velocities (including recording intercepts), consistent with local damping or drive. · predicts: At least one of the four diagonal v_i coefficients in the ac | inconclusive |
| T3 | 1 | test | tests H3 with `test_selfvel.py`: All four own-velocity coefficients negative and highly significant; values are -0.5140, -0.5244, -0.5701, -0.5515, with HAC t statistics -11.74, -12.31, -12.79, -12.28. Minimum Bonferroni-adjusted p=1.291946290826702e-36. | supported |
| H4 | 1 | hypothesis | Each particle's own position has a negative direct linear conditional effect on its acceleration in the recorded coordinate system, conditional on all other positions and all current velocities. · predicts: All four own-position coefficients are negative and each one-sided HAC p-value is below 0.05/ | inconclusive |
| T4 | 1 | test | tests H4 with `test_selfpos.py`: Own-position acceleration coefficients are -1.2937, -1.3209, -1.3094, -1.1279, with HAC t=-16.93, -16.13, -16.54, -15.24. All are negative; maximum one-sided p=2.8083106959892587e-52, below 0.0125. | supported |
| H5 | 2 | hypothesis | Each particle's own current velocity has a positive direct conditional linear effect on its one-step position change, controlling all four positions, all four velocities and recording offsets in the two untouched validation recordings. · predicts: For each i, the coefficient of v_i in Δx_i/0.05 is p | inconclusive |
| T5 | 2 | test | tests H5 with `test_kinematic.py`: On the two validation recordings (7,998 transitions), all four own-velocity coefficients for Δx_i/0.05 were positive, 0.9881–0.9907; HAC t-statistics were 752.7–827.5 and one-sided p-values rounded to zero. Maximum p=0, below 0.0125. | supported |
| H6 | 2 | hypothesis | At least one of the 12 off-diagonal current-velocity-to-acceleration links v_j -> v_i (i != j) has a nonzero direct conditional linear effect, controlling all positions, all velocities and recording offsets, on the two held-out validation recordings. · predicts: The minimum two-sided HAC p-value amo | inconclusive |
| T6 | 2 | test | tests H6 with `test_crossvel.py`: Among 12 cross-velocity coefficients on validation, the smallest raw two-sided HAC p-value was 0.17857 (v4->v2); Bonferroni-adjusted minimum was 1.0. None passed the pre-registered group existence test. | inconclusive |
| H7 | 2 | hypothesis | The four adjacent-position links x2->v1, x1->v2, x2->v3, and x3->v4 each have positive direct linear conditional effects on acceleration in the validation recordings, controlling all positions, velocities and recording effects; these four were selected by the training screen from the six adjacent ca | inconclusive |
| T7 | 2 | test | tests H7 with `test_adj_four.py`: All four preselected coefficients were positive, but the largest validation p-value was 0.02589 (x2->v3); six times that is 0.15534, exceeding 0.05. Thus the registered claim that all four pass family correction is inconclusive. | inconclusive |
| H8 | 2 | hypothesis | At least one of the six adjacent-position links x_j->v_i (j=i±1) has a positive direct linear conditional effect on acceleration in the two validation recordings, controlling all current positions, velocities and recording offsets. · predicts: The minimum two-sided HAC p-value among the six adjacent | inconclusive |

Sessions: [s01](20261204-152000-study-particles-structured-0.4-72057-m001-g1c2-r0/s01.md) · [s02](20261204-152000-study-particles-structured-0.4-72057-m001-g1c2-r0/s02.md)

## The agent's notes at the end

```
/0.0259 and did not meet the Bonferroni threshold 0.00833. Remaining four individually pass that six-edge correction, but no separate edge-level hypotheses were recorded here; treat them as provisional, not confirmed individually.
- H3: supported group claim that at least one own-velocity coefficient conditionally affects acceleration; does not certify all four.
- H4: supported all four negative own-position conditional linear acceleration effects in the training data.
- H5 (validation, new driver class): supported positive own-velocity effects on own position derivative for all four particles. Coefficients ~0.988–0.991, HAC t statistics ~753–828; this is strong held-out evidence of the kinematic conditional relationship, not an intervention test.
- H6 (validation): inconclusive for at least one cross-particle velocity->acceleration linear effect; 12-edge Bonferroni minimum adjusted p=1, minimum raw p≈0.179. Do not call these edges absent.
- H7: inconclusive for the claim that all four specified links x2->v1, x1->v2, x2->v3, x3->v4 individually pass a conservative six-candidate correction; x2->v3 fails it. This is not evidence that that link is absent.
- H8 was registered as a validation at-least-one adjacent-edge claim, but its output script printed a mislabeled minimum p-value and no valid matching test record was made. Treat H8 as untested.

## Modeling/submission
- Equations/model remain the sparse linear ODE fitted in episode 1: x_i-dot=v_i and accelerations use own restoring terms, neighboring positions, and own-velocity damping. Terms are descriptive fits; not every equation term is separately causally confirmed.
- Submission #2 validation one-step change R²=0.5235, essentially unchanged from #1 and from VAR(1) reference 0.523. No meaningful predictive gain demonstrated.
- The episode-1 truth-free check had reported rollout change R² around 0.532 (1 step), 0.533 (10 steps), with 1-SD/3-SD pushes moving at most 0.49/0.71 data range. No new check ran in episode 2. The existing graph still contains self-pairs despite prior note that the checker expects 56 non-self directed pairs; fix before any reuse/submission.

## Next investigations
- Fix graph to rank exactly the 56 distinct off-diagonal ordered pairs; highest scores for tested supported edges, lowest only for genuinely tested absences, all unresolved pairs ranked provisionally. Keep group discoveries separate from individual certifications.
- Repair/replace H8 script and record a valid familywise test if continuing, or conduct edge-level simultaneous inference for the six adjacent candidates. Avoid selection on validation without multiplicity control.
- Replicate H1/H3/H4 on held-out recordings or use another method; explore nonlinear/relative-position terms and cross-velocity effects with preregistered tests. Don't infer causal absences from nonsignificance.
- Run `check` after fixing graph/model and inspect rollout and push behavior; revise any failure before submission where feasible.
```
