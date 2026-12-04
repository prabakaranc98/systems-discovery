# Study: particles · `20261204-143856-study-particles-structured-0.4-94473-c008-gen2-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0609 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.973 | 82% / 45% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.523 | 0.522 | 0.973 | 82% / 45% | Working account: the data are consistent with damped, approximately linear coupled-particle dynamics. x2→v1 has an individually confirmed nonzero conditional linear association in one independent confirmation recording a |
| 2 | 2 | 0.523 | 0.522 | 0.973 | 82% / 45% | Four-particle dynamics candidate uses x_i changes approximately driven by v_i and acceleration from a full linear state regression fitted on training recordings. The graph lists all 56 distinct ordered pairs as requested |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (2 supported, 1 refuted, 2 inconclusive), 5 tests, 3 decisions; 183 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train: 12000 rows, recordings {'0': 4000, '1': 4000, '2': 4000}; validation: 8000 rows, recordings {'0': 4000, '1': 4000}. Units stated in brief: position units unspecified and velocities per second; dt=0.05 s. Missing values zero for every variable. Train ranges: x1 (-1.71809,1.68792), x2 (-1.83991 | inconclusive |
| H1 | 1 | hypothesis | On discovery recordings 0 and 1, at least one cross-particle position x_j has a nonzero linear conditional association with acceleration dv_i/dt for some i≠j, controlling for all four current positions, all four current velocities, and an intercept. This exploratory screen does not decide individual | inconclusive |
| T1 | 1 | test | tests H1 with `screen.py`: minimum nominal p=1.0246866880831464e-12; Bonferroni adjusted p=1.2296240256997757e-11; best foreign source-target x3→v2. Other low p member estimates include x4→v3 p=4.3380938861413574e-11, x2→v3 p=9.518749312566442e-11, x1→v2 p=5.256242290721117e-10, x2→v1 p=2.5656969832 | supported |
| H2 | 1 | hypothesis | In the reserved train recording 2, x3 has a nonzero linear conditional association with acceleration of v2, controlling for all current positions and velocities and an intercept, under the same linear specification selected in recordings 0 and 1. This is evidence for a conditional effect, not identi | inconclusive |
| H3 | 1 | hypothesis | In reserved train recording 2, x2 has a nonzero linear conditional association with acceleration of v1, controlling for all current positions and velocities and an intercept under the discovery-selected linear model. This is conditional-effect evidence, not identified direct causation. · predicts: T | inconclusive |
| T2 | 1 | test | tests H3 with `confirm.py`: For x2→v1 on recording 2: coefficient 0.4392123453321908, HAC z=3.833013630774449, raw p=0.00012658293659699487, adjusted p=0.0007594976195819692. For transparency x3→v2 from the same six-test confirmation family: coefficient 0.23108457298254434, HAC z=1.7952955485895292, | supported |
| D1 | 1 | decision | H1's discovery screen implicated adjacent cross-position/acceleration associations; H3 individually confirmed x2→v1 conditional association on reserved recording, but this is not an identified direct causal effect. H2 x3→v2 was inconclusive after selection adjustment. Next investigate the distinct k | inconclusive |
| H4 | 1 | hypothesis | Observed one-step position changes in recording 2 are accurately predicted by the same-particle current velocity via Δx_i=0.05 v_i (kinematic predictive relation), for each of the four particles; this does not by itself identify an intervention effect. · predicts: The pooled held-out coefficient of  | inconclusive |
| T3 | 1 | test | tests H4 with `kinematic.py`: Recording 2 has 3999 transitions. Per-position R²: 0.9898529083538081, 0.988204700065711, 0.9854254035817552, 0.9870964431818728. Pooled held-out R²=0.9879173089663839. Maximum absolute increment residual=0.02537399999999993. | refuted |
| T4 | 2 | test | tests H2 with `confirm.py`: p,target,source,coef,z 0.00012658293659699487 0 1 0.4392123453321908 3.833013630774449; p,target,source,coef,z 0.0004542757379707679 1 0 0.41345629682036283 3.5063626990408214; p,target,source,coef,z 0.009445744769644271 2 1 0.2587147726264523 2.59548528427826; p,target,s | inconclusive |
| H5 | 2 | hypothesis | In reserved train recording 2, at least one cross-particle current velocity v_j (j≠i) has a nonzero linear conditional association with acceleration of v_i, controlling for an intercept and all four current positions and velocities. This group claim means at least one of 12 pairs, not every member,  | inconclusive |
| T5 | 2 | test | tests H5 with `velocity_group.py`: p,target,source,coef,z 0.2338927872566543 2 1 -0.1139168799257673 -1.1903909020269308; p,target,source,coef,z 0.37044987698058995 1 3 -0.08498982992677806 -0.8956309932158665; p,target,source,coef,z 0.5178089425717538 2 3 0.06551656398635737 0.6467265409116598; p,t | inconclusive |
| D2 | 2 | decision | Retain the existing full linear state-to-acceleration Euler candidate: the initial training-only check was acceptable (1- and 10-step change R² 0.533 and 0.537; 1/3-SD push moved at most 0.48/0.70 data range), and its 40 derivative terms cover dense, weakly supported regression components. No nonlin | inconclusive |
| D3 | 2 | decision | After graph repair, the second training-only check matched the earlier diagnostics: one- and ten-step change R² 0.533 and 0.537; push movements 0.48× and 0.70× data range for 1- and 3-SD pushes over ten steps; 40 equation terms; graph covers 56/56 ordered distinct pairs (6 distinct scores). Keep thi | inconclusive |

Sessions: [s01](20261204-143856-study-particles-structured-0.4-94473-c008-gen2-r0/s01.md) · [s02](20261204-143856-study-particles-structured-0.4-94473-c008-gen2-r0/s02.md)

## The agent's notes at the end

```
e controls, HAC lag 40, Bonferroni-adjusted minimum p=1.0; **inconclusive**, not evidence of absence. This tests a separate driver class; no individual velocity edges decided.
- `v_i -> x_i`: H4 tested Δx_i=.05v_i predictive usefulness on recording 2; pooled R²=.9879173089663839, below the preregistered >.99 cutoff, hence refuted as a claim of that level of predictive accuracy. Still a strong approximate predictor, not a causal test.
- Other x→x, x→v, v→x and v→v ordered pairs: untested/provisionally ranked; no absence or identified causal status.

## Candidate model and checks
- `model.py` / `equations.json`: Euler one-step candidate: position derivative equals own velocity; acceleration is fitted full linear regression of all current states on within-recording training transitions. Forty terms across eight equations. Terms other than the supported x2→v1 conditional association are fitted model components, not independently verified graph mechanisms.
- Training-only `check` before and after graph repair: change R² mean .533 at one step, .537 at 10 steps; largest movement under 1-SD push .48× data range and 3-SD push .70× data range over 10 steps; 40 equation terms; final graph coverage 56/56 ordered distinct pairs. These checks do not establish causal correctness. No obvious instability at tested horizon; 3-SD response is sizable and longer-horizon/extrapolative behavior remains unknown.
- Graph has exactly 56 distinct non-self ordered pairs (all possible pair statuses retained), scores highest for x2→v1; scores on other pairs are only provisional ranking. No pair is omitted to claim absence.

## Submissions and strategy
- Episode 1 submission #1 validation one-step change R²=.5228; episode 2 submission #2 also .5228, essentially matching VAR(1) reference .523. Do not infer graph validity from this score. One submission unused; no basis to risk tuning on validation.
- Episode 2 strategy carried unresolved H2 and investigated a new cross-velocity driver class H5 rather than tuning the same position predictor. Both remain inconclusive. No nonlinear/spring rival was fit because no unused independent confirmation data remained and prioritizing it would have risked overfitting; this leaves pairwise-distance/nonlinear force and shared thermal-force explanations unresolved.

## Final model/graph audit
- Only individually supported pair edge listed at high confidence is x2→v1, and even that is conditional association, not an intervention-identified direct cause.
- H1 is group-level only; do not promote its six exploratory members to confirmed edges. H2 and H5 are not absences. H4 is a predictive-threshold failure, not evidence that velocity has no relation to position.
- Remaining pairs are ranked provisionally; the fitted full regression terms are not an edge-by-edge causal graph. Candidate has modest rollout performance and tested push stability, but no physical intervention validation. Validation score did not improve over prior submission/reference.
```
