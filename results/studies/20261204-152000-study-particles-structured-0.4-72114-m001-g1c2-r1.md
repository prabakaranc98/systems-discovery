# Study: particles · `20261204-152000-study-particles-structured-0.4-72114-m001-g1c2-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0643 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | 82% / 28% | 0.524 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.523 | 0.522 | 1.000 | 82% / 82% | The best-supported dynamics are near-kinematic position updates (Δx_i/Δt approximately v_i) and cross-position effects on acceleration, with evidence for at least one effect in an adjacent-particle chain: a training cond |
| 2 (chosen) | 2 | 0.528 | 0.524 | 1.000 | 82% / 28% | Observational physical dynamics show a robust matched-velocity to position-increment relation (H1 with independent validation replication H6), and cross-position position-to-acceleration conditional associations with gro |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (5 supported, 1 inconclusive), 6 tests, 4 decisions; 272 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 4000-row recordings; validation has 2 independent 4000-row recordings. dt is 0.05 s with no missing values. x variables are positions (length unit unspecified), v variables velocities (length/s). Positions range about -1.84 to 1.71 train, velocities -3.08 to 3.44. Lag-1 autoc | inconclusive |
| H1 | 1 | hypothesis | At least one velocity has a direct conditional effect on its matching position's instantaneous update: in Δx_i/Δt regressed on the full current state (all x and v), the four matching v_i coefficients are not all zero. This is a grouped existence claim, not evidence for each edge individually. · pred | inconclusive |
| T1 | 1 | test | tests H1 with `test_kinematics.py`: joint Wald chi2=5030199.407840313, df=4, p=0.0; matching coefficients [0.99044697, 0.99017861, 0.98983319, 0.98929352] | supported |
| H2 | 1 | hypothesis | At least one off-diagonal current position has a direct linear conditional effect on a particle's velocity update, controlling all four positions and all four velocities at the current time. This is a group existence claim for 12 directed position-to-acceleration coefficients. · predicts: At least o | inconclusive |
| T2 | 1 | test | tests H2 with `test_cross_linear.py`: minimum raw p=4.3150215425717626e-08; Bonferroni p=5.178025851086115e-07; largest evidence x2->v1 beta=0.3680 (z=5.4774). Several adjacent-particle coefficients have low p-values; six other coefficients do not. | supported |
| H3 | 1 | hypothesis | On the two unused validation recordings, at least one of the six adjacent-position-to-neighbor-velocity links selected in training (x1↔v2, x2↔v3, x3↔v4) has a nonzero direct linear conditional effect given the full current state. · predicts: The minimum two-sided HAC p-value for these six coefficien | inconclusive |
| T3 | 1 | test | tests H3 with `test_confirm_neighbors.py`: minimum raw p=2.7442532157279393e-05; six-test Bonferroni p=0.0003293103858873527. Four of six individual p-values <.01; adjacent coefficient estimates all positive (about 0.175–0.333). | supported |
| H4 | 1 | hypothesis | At least one particle's current velocity has a direct off-diagonal linear conditional effect on another particle's acceleration, beyond all positions, all velocities (including self velocity), and self damping. · predicts: A family-wise Bonferroni-adjusted p-value below 0.01 occurs among the 12 off- | inconclusive |
| T4 | 1 | test | tests H4 with `test_cross_velocity.py`: minimum raw p=0.1265 (v3->v2); Bonferroni p=1.0. No off-diagonal velocity coefficient is individually significant at .01; estimates are small. | inconclusive |
| D1 | 1 | decision | Coverage ledger: position→matching position update/velocity effects (H1 group supported; very strong near-unit coefficients for all four but individual edges not separately decided); cross-position→acceleration linear effects (H2 group supported in train, and H3 independently confirms at least one a | inconclusive |
| D2 | 2 | decision | Episode 2 coverage ledger carried forward from O1/H1–H4: kinematic matched v→x update is group-supported but not yet replicated; cross-position x→acceleration has train group support and independent validation group support among six selected neighbor links, but no specific link is established indiv | inconclusive |
| H5 | 2 | hypothesis | At least one nonlinear relative-position term has a direct conditional effect on an acceleration: augment each Δv_i/Δt regression with the full current state (all x and v) and all six pairwise sin(x_j−x_i) terms; the 24 added coefficients (six per target) are not all zero. This group claim is at lea | inconclusive |
| T5 | 2 | test | tests H5 with `test_nonlinear_relative.py`: Validation full-state regressions with 24 pairwise-sine terms: HAC joint Wald chi-square=221.530818157, df=24, p=6.721076147238501e-34, 7,998 transitions. | supported |
| H6 | 2 | hypothesis | The H1 matching-velocity effect replicates on unused recordings: among full-state regressions of each Δx_i/Δt on all eight current variables, the four matched v_i coefficients are not all zero. This is a group replication, not an assertion that this test separately decides every matched edge. · pred | inconclusive |
| T6 | 2 | test | tests H6 with `test_kinematics_confirm.py`: Validation joint HAC Wald chi-square=3209099.9566176347, df=4, printed p=0.0 (underflow), matched coefficients=[0.9881255925, 0.9898043672, 0.9906959341, 0.9899295260], 7,998 transitions. | supported |
| D3 | 2 | decision | H5 supports a group-level conditional association for pairwise nonlinear position terms on validation, while H6 independently replicates the matched kinematic group. H5 does not identify individual nonlinear links or prove causal forces; H2/H3 remain group/selected-link evidence and H4 remains incon | inconclusive |
| D4 | 2 | decision | Final episode-2 model choice: replaced the prior 22-term chain model with a full-state plus six signed pairwise-sine feature model for each acceleration. Training-only check improved 1-step change R² from 0.533 to 0.538 and 10-step from 0.535 to 0.546; push largest move increased from 0.48/0.71 to 0 | inconclusive |

Sessions: [s01](20261204-152000-study-particles-structured-0.4-72114-m001-g1c2-r1/s01.md) · [s02](20261204-152000-study-particles-structured-0.4-72114-m001-g1c2-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 carry-forward notes

## Coverage ledger
- Position update ↔ matching velocity: H1 grouped existence supported (four matching coefficients near 0.99; HAC joint Wald p printed as 0). Group test alone does not decide each edge separately, though coefficients were individually estimated.
- Off-diagonal position → acceleration: H2 training grouped conditional linear effect supported (12-edge Bonferroni p=5.18e-7). H3 on the two unused validation recordings independently confirms at least one of six preselected adjacent links (six-edge corrected p=3.29e-4). This does not prove every adjacent link.
- Off-diagonal velocity → acceleration: H4 inconclusive; no individual result after HAC and multiple-test adjustment. Do not call these absent.
- Untested: nonlinear response forms, direct status of each specific cross-position edge, possible longer-range links and unmodeled driver classes.

## Model and performance
- Built a linear chain approximation: xdot_i=v_i; acceleration depends on own position, adjacent positions, own velocity. Fitted coefficients are in equations.json/model.py; they are predictive terms, not all separately verified causes.
- `check`: training change R² 0.533 (1-step), 0.535 (10-step); push largest movement 0.48× range (1 SD), 0.71× (3 SD); 22 terms. Stable enough for this check, but not an independent intervention test.
- Submission 1 validation one-step R²=0.5227, essentially the stated VAR(1) 0.5231. Thus little/no aggregate one-step gain demonstrated.
- graph.json currently has 64 entries because it includes self-pairs; check expected 56 non-self ordered pairs. Fix in episode 2: remove diagonal entries and ensure exactly the 56 distinct ordered non-self pairs are ranked. Do not omit untested pairs.

## Next episode agenda
1. Inspect prior scripts/results and repair graph.json self-pairs first.
2. Carry forward unresolved cross-position and off-diagonal velocity branches. Explicitly test a nonlinear relative-position force rival (e.g. sin(x_j-x_i) or cubic difference) with controls for the complete current state, and/or test whether adjacent links are each present using multiplicity control and recording-level confirmation. Do not treat H3 group support as all six links.
3. Examine validation-confirmed individual coefficient consistency and longer-range alternatives with a pre-registered confirmation strategy. Distinguish predictor association from direct conditional effect.
4. Compare chain/linear dynamics with a modest nonlinear model; check multi-step and push behavior before any second submission. Do not tune only one-step validation R².
```
