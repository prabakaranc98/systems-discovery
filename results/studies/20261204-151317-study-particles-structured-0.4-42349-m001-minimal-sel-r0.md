# Study: particles · `20261204-151317-study-particles-structured-0.4-42349-m001-minimal-sel-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0539 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 100% | 0.620 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.621 | 0.620 | 1.000 | 100% / 100% | Positions advance approximately kinematically from their own velocities. Accelerations follow a nonlinear Duffing-like own-position force with damping and locally coupled adjacent positions; whole-recording validation su |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (5 supported), 5 tests, 2 decisions; 163 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 4000-row recordings; validation 2×4000. All 8 states present, no missing, dt=0.05 s. Positions range roughly −1.8 to 1.7 (distance); velocities about −3.3 to 3.4 (distance/s). Position lag-1 autocorrelation ~0.998–0.999 and velocity ~0.97. For changes, each own velocity corre | inconclusive |
| H1 | 1 | hypothesis | Each particle's velocity directly drives its own position increment, with coefficient near the 0.05 s sampling interval. · predicts: Conditional regression of Δxi on all eight contemporaneous states gives own-vi coefficient near 0.05 for all four particles. | inconclusive |
| T1 | 1 | test | tests H1 with `test_kin.py`: own-velocity coefficients [0.04952235, 0.04950893, 0.04949166, 0.04946468]; approximate pooled SEs [4.65e-5, 4.752e-5, 4.983e-5, 4.913e-5]; minimum /t/=993.226. | supported |
| H2 | 1 | hypothesis | The acceleration dynamics have a substantial nonlinear self-position restoring component: adding each particle's own cubic position to a linear model improves prediction on unseen recordings. · predicts: A per-target acceleration regression using self x, all linear states and own x³ will improve lea | inconclusive |
| T2 | 1 | test | tests H2 with `test_cubic.py`: Mean leave-one-recording-out R² improvement was 0.206032. Linear R² values were 0.0458–0.0819; cubic model values 0.2273–0.3091. Estimated own-cubic coefficients stayed between −3.74 and −4.05 across held-out splits/targets. | supported |
| H3 | 1 | hypothesis | Other particles' positions directly affect particle acceleration, beyond each particle's own Duffing-like position and velocity dynamics (with stronger coupling between neighboring indices). · predicts: Adding other particles' positions to a model containing own x, own x³ and all velocities yields p | inconclusive |
| T3 | 1 | test | tests H3 with `test_cross.py`: Mean LOO R² improvement from other-position terms = 0.005577494518434534. Pooled cross coefficient target1 x2=0.35393,x3=−0.05359,x4=0.03724; target2 x1=0.26929,x3=0.36017,x4=0.02516; target3 x1=0.01485,x2=0.24387,x4=0.36510; target4 x1=−0.02421,x2=0.03816,x3=0.27274. | supported |
| H4 | 2 | hypothesis | Nearest-neighbor position coupling contributes reproducibly to acceleration beyond each particle's own position, cubic restoring force, and velocity damping; the effect is local rather than dependent on distant positions. · predicts: The mean leave-one-recording-out R² gain from adding only adjacent | inconclusive |
| T4 | 2 | test | tests H4 with `test_local.py`: Mean LOO R² improvement = 0.005839642569204227; held-out recording mean gains: 0.0047698, 0.0065796, 0.0061696; all three positive. | supported |
| H5 | 2 | hypothesis | Distant (non-neighbor) positions add negligible out-of-recording predictive value to acceleration once local neighbor positions and own Duffing-like terms are included. · predicts: The mean leave-one-recording-out R² improvement from adding all non-neighbor x positions after the immediate-neighbor m | inconclusive |
| T5 | 2 | test | tests H5 with `test_far.py`: Mean LOO R² improvement from adding distant positions = -0.00026214805076968275; held-out recording means: -0.00028537, 0.00005054, -0.00055162. | supported |
| D1 | 2 | decision | Retain the compact Duffing-like acceleration model and neighbor coupling: whole-recording tests replicated a positive local-neighbor gain, while distant-position terms slightly hurt held-out prediction. I will rank untested graph pairs as uncertain rather than claiming them absent, update the graph  | inconclusive |
| D2 | 2 | decision | Submit the checked model as the final candidate. Validation one-step change R² is 0.6212, materially above the 0.5231 VAR(1) reference. I will not spend the second submission on blind tuning: the remaining likely adjustment (using the fitted ~0.0495 rather than 0.05 position coefficient) is small an | inconclusive |

Sessions: [s01](20261204-151317-study-particles-structured-0.4-42349-m001-minimal-sel-r0/s01.md) · [s02](20261204-151317-study-particles-structured-0.4-42349-m001-minimal-sel-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

## Learned
- Data are 3 separate 4000-sample training runs and 2 validation runs, dt=0.05; never difference across recording boundaries. There are no missing states. Position and velocity changes are highly persistent/low-noise in positions but velocity changes carry substantial thermal noise.
- The position update is kinematic: regression on all current states gave each own-velocity coefficient 0.04946–0.04952, close to dt (H1 supported; test_kin.py).
- Acceleration is strongly nonlinear in own position. Adding own x^3 improved leave-one-recording-out R² by 0.206 on average, with coefficient close to −4 across particles and splits (H2 supported; test_cubic.py).
- Additional position terms give modest but repeatable out-of-recording improvement; pooled coefficients suggest neighboring-index positions matter more than distant ones (H3 supported in aggregate; test_cross.py). Interpret individual long-range edges cautiously; H3 was not a clean test of each individual cross-edge.
- Current model files contain a simple Duffing-like oscillator model with nearest-neighbor linear position coupling. No submission or validation feedback was obtained this episode.

## Next episode agenda
1. Check the current model with `check` before submission; inspect rollout and stability. Improve if unstable or if model does not match data.
2. Test whether the neighbor coefficients are stable across recordings and whether distant position terms actually matter; do not infer that every cross edge exists from the aggregate H3 test.
3. Try force forms such as nearest-neighbor position differences and compare out-of-recording prediction against the current additive model. Consider how thermal noise and Euler discretization affect acceleration labels.
4. Submit a plausible model, use validation R² only as predictive feedback, and spend the second submission only after inspecting that feedback and the truth-free check.
```
