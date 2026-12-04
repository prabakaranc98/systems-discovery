# Study: particles · `20261204-131803-study-particles-structured-41514-c001-five-systems-r0`

Experiment E007 · harness agent-study 0.3 · model `gpt-6-luna` · 2 episodes · $0.0607 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | 100% / 85% | 0.622 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.622 | 0.622 | 1.000 | 100% / 85% | A shared damped cubic oscillator law describes the four particles, with nearest-neighbor position coupling on the chain. Positions evolve kinematically from their velocities; accelerations depend on own velocity, own pos |
| 2 (chosen) | 2 | 0.623 | 0.622 | 1.000 | 100% / 85% | A pooled local damped nonlinear oscillator model describes the four particles: each velocity drives its own position; each particle's velocity is damped and accelerated by its own linear/cubic restoring force plus displa |

## Discovery trace (lab notebook)

2 observations, 6 hypotheses (3 supported, 3 refuted), 6 tests, 3 decisions; 155 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Report of data/train.csv and data/validation.csv: 3 independent training recordings and 2 validation recordings, each 4000 rows at uniform dt=0.05 s over t=0..199.95 s; variables x1..x4 (positions) and v1..v4 (velocities), units as supplied (position and position/s). No missing values. Position rang | inconclusive |
| H1 | 1 | hypothesis | The four particles share a local damped nonlinear oscillator law: a_i=c0+gamma*v_i+alpha*x_i+beta*x_i^3+k*sum_{j adjacent to i}(x_j-x_i), with the adjacent chain 1-2-3-4. The claimed graph edges are v_i→x_i, v_i→v_i, x_i→v_i, and nearest-neighbor x_j→v_i. · predicts: When coefficients are fit on two | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Leave-one-recording-out acceleration R²: 0.267758, 0.273320, 0.276625; mean_R2=0.272567. Coefficients [constant, damping, linear position, cubic position, nearest-neighbor displacement] were respectively [-0.03305,-0.54997,3.92461,-3.93537,0.30419], [-0.01659,-0.57270,3.9 | supported |
| H2 | 1 | hypothesis | Nearest-neighbor position coupling contributes predictive information beyond each particle's own position, velocity, and cubic restoring term. · predicts: Removing the neighbor displacement feature will reduce mean leave-one-recording-out acceleration R² by more than 0.01; the full model's coupling  | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Per-held-out full versus no-coupling acceleration R² differences: 0.005645, 0.006508, 0.006684; mean difference=0.006279. The fitted shared coupling coefficient was positive in all folds: 0.3042, 0.3141, 0.3052. | refuted |
| H3 | 1 | hypothesis | The continuous acceleration equation combined with position kinematics predicts discrete one-step changes well: x_i advances by dt*v_i+0.5*dt²*a_i and v_i by dt*a_i. · predicts: Using coefficients estimated from the other two complete training recordings, mean R² across the eight state-change coordi | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Whole-recording held-out mean one-step change R²=0.6285928, 0.6318292, 0.6327110; overall mean_score=0.6310444. Position coordinate R² values were 0.9876–0.9921; velocity coordinate R² values were 0.2306–0.3093. | supported |
| D1 | 1 | decision | Use the shared local nonlinear acceleration model and second-order position update, since its coefficients repeat across held-out runs and its one-step state-change R² clears the pre-registered threshold. H2 did not meet its practical predictive-gain threshold for neighbor coupling; therefore keep n | inconclusive |
| O2 | 2 | observation | Episode 2 begins with the same files and schema: report.py reads both CSVs, prints row/run counts, dt, per-run ranges/missingness/autocorrelation and lagged correlation matrices. Its train report confirms 3 independent runs of 4000 rows at dt=0.05, no missing values, positions ACF1 about 0.998 and v | inconclusive |
| H4 | 2 | hypothesis | After accounting for the shared local oscillator law, acceleration residuals retain a repeatable one-step temporal signal (for example, thermally correlated forcing) that can improve the next velocity increment beyond the current-state physical model. · predicts: A one-lag residual correction, with  | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: Across the three held-out folds, lag coefficients were 0.00420, 0.00969, 0.00314; pooled baseline residual acceleration R² was -0.0000281, corrected R² -0.0000256, pooled gain 0.00000253 (relative SSE reduction 0.00000253). | refuted |
| H5 | 2 | hypothesis | The particle position update follows a trapezoidal/midpoint kinematic rule: Δx_i is approximately dt*(v_i(t)+v_i(t+dt))/2, and using the observed change in velocity for the half-step correction generalizes across independent runs. · predicts: A coefficient c fitted on two complete training recording | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: Folds 0/1/2 learned c=0.40065/0.40089/0.40114. Fitted-c held-out position-change R² was 0.996672/0.996988/0.996738 (minimum 0.996672); fixed c=0 gave 0.987829/0.988794/0.987917 and c=0.5 gave 0.996139/0.996487/0.996192. | supported |
| H6 | 2 | hypothesis | For the one-step physical forecast, replacing the prior half-acceleration position correction (c=0.5) with the cross-run fitted coefficient c≈0.401 in Δx=dt*v+c*dt*Δv improves total eight-variable change R², while leaving the learned acceleration law unchanged. · predicts: In leave-one-recording-out | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: Training-only c was 0.40065/0.40089/0.40114 in the three folds. Mean eight-variable score improved by only 0.0000751/0.0000726/0.0000490 (mean gain 0.0000656) over c=0.5. | refuted |
| D2 | 2 | decision | Retain the shared local damped cubic oscillator equation and nearest-neighbor coupling established in the prior whole-recording tests (H1/H3); the episode-2 lag-residual correction test found no useful signal (H4). The discrete position equation has a reproducible trained correction c≈0.401 (H5), al | inconclusive |
| D3 | 2 | decision | Keep submission #2 (validation R² 0.6225) as the final model. It modestly exceeds the prior submission's 0.6224; the cross-run position coefficient c≈0.401 produced small, consistently positive held-out gains, while lagged thermal residual correction was null. Do not use the remaining submission for | inconclusive |

Sessions: [s01](20261204-131803-study-particles-structured-41514-c001-five-systems-r0/s01.md) · [s02](20261204-131803-study-particles-structured-41514-c001-five-systems-r0/s02.md)

## The agent's notes at the end

```
Episode 1 follow-up: train-wide shared-fit coefficients were [-0.0241503, -0.558043, 3.910335, -3.916962, 0.307568] for [constant, v, x, x^3, neighbor displacement]. LO-recording-out acceleration R²=0.27257; one-step state-change R²=0.63104. Validation score after submitting model.py: 0.6224. Neighbor ablation lost only 0.00628 R² (positive in all folds, but below preregistered 0.01 meaningful threshold), so retain local chain edges with weaker confidence. No need for second submission.

Episode 2 update (final): Reconfirmed complete train data comprises 3 independent 4000-sample recordings at dt=0.05 s with no missing values; position/velocity ACF1 remain about 0.998/0.97. Tested whether physical-oscillator acceleration residuals had a useful lag-one correction: leave-one-recording-out lag coefficients were only 0.003–0.010, pooled acceleration R² gain 0.0000025 (H4 refuted); do not add residual-memory terms. Tested kinematics Δx=dt*v+c*dt*Δv: training-fold estimates were c=0.40065, 0.40089, 0.40114; fitted coefficient held-out position-change R² 0.99667–0.99699, versus ~0.988 for c=0 and ~0.9962 for c=0.5 (H5 supported). Applied c=0.4 to the physical-model one-step update. Its full eight-variable LO score gain over c=0.5 was consistent but small, 0.0000656, below the preregistered practical 0.001 criterion (H6 refuted). Submission #2 validation R²=0.6225, a slight increase over episode-1 #1 at 0.6224. Final coefficients remain [constant, v, x, x^3, neighbor displacement]=[-0.0241503,-0.558043,3.910335,-3.916962,0.307568]. Keep nearest-neighbor edges lower-confidence; no evidence justifies extra terms. Next: if a truly new replicate system is available, check c and shared physical parameters with more whole-run holdouts; otherwise avoid tuning on the two validation runs or adding unregistered basis terms.
```
