# Study: particles · `20261204-143856-study-particles-structured-0.4-94468-c008-gen2-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0617 · stop: episodes done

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
| 1 (chosen) | 1 | 0.523 | 0.522 | 1.000 | 82% / 45% | The reliable decided finding is predictive: current velocity predicts its own particle's next position change extremely well under the specified 0.05-s sampling (H2). A linear current-state model predicts held-out accele |
| 2 | 2 | 0.523 | 0.522 | 1.000 | 82% / 45% | Physical dynamics are consistent with near-kinematic position updates (Δx≈0.05v) and modest acceleration prediction from current state. Grouped cubic pairwise relative-position features and the velocity block each improv |

## Discovery trace (lab notebook)

2 observations, 7 hypotheses (5 supported, 2 refuted), 7 tests, 2 decisions; 183 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training data report: 3 independent recordings, each 4000 rows. Variables x1..x4 positions (m assumed) and v1..v4 velocities (m/s assumed), dt=0.05 s. No missing values. Ranges: x1 [-1.71809,1.68792], x2 [-1.83991,1.70642], x3 [-1.62047,1.61136], x4 [-1.63972,1.69768], v1 [-2.87525,2.97853], v2 [-3. | inconclusive |
| H1 | 1 | hypothesis | At least one off-diagonal position is conditionally predictive of a particle's next velocity change, given the full current state, in recordings 0 and 1. · predicts: At least one pairwise nested-regression partial F statistic exceeds 25. | inconclusive |
| H2 | 1 | hypothesis | Current velocities predict next position changes as Δx_i ≈ 0.05 v_i for each particle. · predicts: Minimum across i=1..4 of R-squared for Δx_i regressed on current v_i is greater than 0.9. | inconclusive |
| T1 | 1 | test | Ran the preregistered broad discovery screen and kinematic consistency check. H1's max statistic did not reach its usefulness-screen cutoff; this is not an absence result and does not rule out nonlinear interactions or effects weaker than the chosen cutoff. Most prominent pair was x4->v3 as a screen | refuted |
| T2 | 1 | test | The fixed physical kinematic prediction clears its preregistered criterion for all four particles. This is prediction evidence for Δx≈dt*v, not proof that interventions on v cause x or that the system's full transition law is known. | supported |
| H3 | 1 | hypothesis | The selected pair x4 adds conditional predictive information for next-step v3 change beyond the other current state variables in a new recording. · predicts: Adding x4 to a linear-state acceleration regression trained on recordings 0 and 1 reduces MSE on recording 2 by more than 1%. · refines H1 | inconclusive |
| T3 | 1 | test | The selected pair's increment did not meet the preregistered held-out usefulness cutoff. The relative MSE reduction is only 0.0026766777515838595, below 0.01. This refutes this specified linear-state forecasting claim at the chosen cutoff, not an absence claim and not an effect test; nonlinear/relat | refuted |
| H4 | 1 | hypothesis | A linear current-state model predicts a meaningful fraction of one-step acceleration variation across all four particles in a held-out recording. · predicts: The mean held-out R-squared across v1..v4 acceleration targets exceeds 0.05. | inconclusive |
| T4 | 1 | test | The full-state linear acceleration model clears its held-out predictive criterion: mean R2=0.06421285108247826 (>0.05), but each target's score is modest. This offers evidence that current state has some cross-recording predictive information for acceleration; coefficients are not causal edge decisi | supported |
| D1 | 1 | decision | After the kinematic prediction support (H2), modest full-state acceleration prediction (H4), and failure of the selected x4->v3 linear increment to generalize (H3), build a transparent early Euler model: xdot_i=v_i and vdot_i is pooled OLS on current state. Retain all 56 non-self pairs in graph.json | inconclusive |
| D2 | 2 | decision | Episode 2 carries forward unresolved cross-particle position-to-acceleration and velocity-to-acceleration branches. The previous H1/H3 linear screen cannot decide absence. To avoid retuning that same result, use a prespecified held-out prediction comparison on the two validation recordings, fitting  | inconclusive |
| H5 | 2 | hypothesis | At least one nonlinear pairwise relative-position feature improves prediction of next acceleration beyond full linear state on held-out recordings. · predicts: Pooled validation fractional MSE reduction > 0.01. | inconclusive |
| H6 | 2 | hypothesis | Current velocities jointly improve held-out prediction of next acceleration conditional on current positions. · predicts: Pooled validation fractional SSE reduction from adding v1..v4 to a positions-only regression > 0.01. | inconclusive |
| T5 | 2 | test | Held-out group prediction test H5: the predeclared six relative-coordinate cubic features jointly reduce pooled validation acceleration SSE by 1.6778481212870955%, clearing the >1% usefulness threshold. Each validation recording improves (1.775242900023366% and 1.579644781073966%). This supports onl | supported |
| T6 | 2 | test | H6 held-out group prediction criterion is met: adding the velocity block to all current positions improves pooled validation acceleration SSE by 1.4906381270174294%, greater than 1%. Both validation recordings improve by 1.535354908? and 1.445508908? percent (exact values below). This is joint predi | supported |
| O2 | 2 | observation | Transcription correction to T5/T6 prose: the question-marked recording-level percentages accidentally included there are exactly 0.015353549580268022 (H6 validation recording 0) and 0.014455089199492677 (H6 validation recording 1), as printed in the final rerun. T5 exact per-recording values are 0.0 | inconclusive |
| H7 | 2 | hypothesis | The training-selected cubic relative-position feature for the x1/x4 pair improves prediction of v4 acceleration beyond full linear current state on validation runs. · predicts: Validation fractional MSE reduction for Δv4 > 0.01. · refines H5 | inconclusive |
| T7 | 2 | test | H7 clears its preregistered pair-specific prediction threshold: the training-selected cubic (x1−x4)^3 feature reduces validation v4 acceleration SSE by 2.4573719523880433%; both runs improve. Because validation was used in H5 group evaluation, and selection was over 24 train coefficients without an  | supported |

Sessions: [s01](20261204-143856-study-particles-structured-0.4-94468-c008-gen2-r1/s01.md) · [s02](20261204-143856-study-particles-structured-0.4-94468-c008-gen2-r1/s02.md)

## The agent's notes at the end

```
er state-to-acceleration and cross-particle pairs: **untested/inconclusive** for edge existence. H4 is a full-state prediction result, not an edge-level test.
- All non-self ordered pairs are retained in `graph.json` to satisfy ranking/coverage; scores are provisional, not binary causal decisions. No absence is claimed and no causal effect is identified.

## Results and candidate model
- H2 supported: Δx_i predicted by fixed 0.05v_i, per-particle R² [0.9883953209819114, 0.9885978783028839, 0.9882118108818766, 0.9881211715038501], minimum 0.9881211715038501.
- H1: maximum linear partial F 18.94892241083824, under preregistered 25 screening threshold; strongest screen x4->v3. Strong autocorrelation and multiplicity mean this is not an edge test.
- H3: x4 addition reduced held-out MSE only 0.2677%, below preregistered 1% prediction usefulness cutoff.
- H4 supported: pooled full current-state OLS acceleration model trained records 0,1 and evaluated record 2 gave R² [0.08189470827205891, 0.0653166207990098, 0.05110476584142165, 0.05853530941742269], mean 0.06421285108247826 (>0.05). Modest usefulness only.
- Candidate `model.py`/`equations.json`: explicit Euler with xdot=v and each vdot a pooled linear function of current x,v. `check` on training: mean change R² 0.533 at 1 step and 0.537 at 10 steps; largest displacement under 1 SD and 3 SD pushes was 0.48 and 0.70 data ranges. 40 equation terms; graph lists all 56 non-self pairs. Push behavior only truth-free model check, not a physical intervention validation.
- Submission #1 validation one-step R² = 0.5228, near VAR(1) reference 0.5231. This does not establish correct causal graph, terms or pushed behavior.

## Unresolved rivals / next episode agenda
1. Investigate position-to-acceleration structure by testing relative coordinates (x_j-x_i), especially nearest-neighbor interactions, and possibly nonlinear/potential terms. Test on a genuinely reserved recording; selection must not reuse that recording. Test whether the apparent fit is shared trend/autocorrelation or real incremental out-of-recording prediction.
2. Carry forward pair-status ledger: no individual cross-particle effect or absence is decided. Design individual conditional tests for plausible pairs with explicit controls and multiplicity; use block-aware inference or independent recordings. Do not promote screens or prediction to causal graph edges.
3. Investigate velocity damping / other driver classes against persistence using reserved recording-level prediction. Separate predictor usefulness from effect existence.
4. Recheck the linear model against simpler baselines and alternative sparse relative-position models using rollout/stability/push checks. Stability in current check is useful but pushed response is unvalidated and equations are fitted rather than identified.
5. Preserve independent confirmation data. Training has only three runs; validation has two and should be held for confirmation rather than repeated tuning if possible.
```
