# Study: particles · `20261204-140148-study-particles-structured-33728-c004-sol-r0`

Experiment E009 · harness agent-study 0.3.2 · model `gpt-6-sol` · 2 episodes · $0.8129 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | 100% / 73% | 0.622 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.622 | 0.621 | 1.000 | 100% / 65% | Four weakly coupled nearest-neighbor Duffing oscillators with cubic onsite restoration, linear damping, kinematic x integration and no appreciable non-neighbor influences. Forecast uses per-particle fitted discrete-time  |
| 2 (chosen) | 2 | 0.623 | 0.622 | 1.000 | 100% / 73% | Four locally coupled noisy double-well oscillators: each velocity has an onsite cubic restoring/nonlinear force, linear damping, and nearest-neighbor displacement coupling. Positions follow their own velocities with a fi |

## Discovery trace (lab notebook)

2 observations, 8 hypotheses (1 open, 4 supported, 3 refuted), 7 tests, 2 decisions; 134 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | 3 independent 4000-sample training and 2 validation runs, dt 0.05 s, no missing values; positions approximately -1.84 to 1.71, velocities approximately -3.08 to 3.44. Diagonal position lag autocorrelation ~.999, velocities ~.97. Raw cross-variable lag correlation weak, but this does not rule out non | inconclusive |
| H1 | 1 | hypothesis | Each particle's acceleration has a nonlinear onsite restoring force, including a cubic term x_i^3, while dx_i/dt is v_i. · predicts: Holding out recording 2, a model with cubic position terms and velocity terms predicts velocity changes better than a linear same-particle model. | inconclusive |
| T1 | 1 | test | tests H1 with `test_onsite.py`: Mean held-out improvement 0.2079604; individual linear R2 [0.077, 0.0606, 0.0505, 0.0561] versus cubic [0.3031, 0.2728, 0.2229, 0.2771]; cubic coefficients in delta-v around -0.19. | supported |
| H2 | 1 | hypothesis | Cross-particle positions directly influence particle accelerations beyond own-position cubic and velocity damping. · predicts: Including other particles' positions and cubic powers increases mean held-out velocity-change R2 by more than 0.02 over onsite cubic models. | inconclusive |
| T2 | 1 | test | tests H2 with `test_coupling.py`: Mean held-out R2 gain 0.00485681, below pre-registered 0.02; baseline R2 [0.3031,0.2728,0.2229,0.2771], all-position cubic R2 [0.3090,0.2802,0.2287,0.2774]. Neighbor linear coefficients ~0.01-0.027; nonneighbor weaker. Other velocities do not improve. | refuted |
| H3 | 1 | hypothesis | Position coupling is restricted to adjacent particles in chain order; x1 influences v2, x2 influences v1/v3, x3 influences v2/v4, x4 influences v3, while nonneighbors have no meaningful force effect. · predicts: Neighbor-only own-cubic-position velocity model improves mean held-out velocity-change R | inconclusive |
| T3 | 1 | test | tests H3 with `test_neighbors.py`: Neighbor-only held-out gain 0.00620378 and nonneighbor additions decrease R2 by 0.00048945. Neighbor coefficients in delta-v range +0.01313 to +0.01939. R2 onsite [0.30308,0.27284,0.22294,0.27709], neighbor [0.30945,0.28143,0.23045,0.27943]. | supported |
| H4 | 1 | hypothesis | Position is advanced by trapezoidal integration dx_i ≈ (v_i(t)+v_i(t+dt))*dt/2, with predictable acceleration included in the one-step x prediction. · predicts: Using predicted velocity changes in position updates improves held-out position-change R2 over dt*v(t). · refines H1 | inconclusive |
| T4 | 1 | test | tests H4 with `test_kinematics.py`: statistic 0.0024168498534751504; i 1 R2 [0.989853 0.992129], oracle half-dv coefficient [-8.07995089e-06 1.99827131e-02]; i 2 R2 [0.988205 0.990682], oracle half-dv coefficient [-2.60004494e-05 2.00763635e-02]; i 3 R2 [0.985425 0.987779], oracle half-dv coefficien | supported |
| H5 | 1 | hypothesis | Higher-order nonlinear forces (x_i^5 and v_i^3) improve predictions over cubic-position and linear damping force. · predicts: Adding x_i^5 and v_i^3 to the neighbor cubic model improves held-out mean velocity-change R2 more than 0.002. · refines H1 | inconclusive |
| O2 | 2 | observation | train n 12000 runs [(0, 4000), (1, 4000), (2, 4000)]; validation n 8000 runs [(0, 4000), (1, 4000)]; missing 0; dt [0.05]; ranges x1 (-1.718,1.688), x2 (-1.84,1.706), x3 (-1.62,1.611), x4 (-1.64,1.698), v1 (-2.875,2.979), v2 (-3.078,3.437), v3 (-2.823,2.901), v4 (-2.741,3.081); autocorr [0.999 0.999 | inconclusive |
| H6 | 2 | hypothesis | Nonlinear coupling and state-dependent damping add genuine predictive information to the cubic onsite force plus linear nearest-neighbor model. · predicts: A model including onsite x^5, x^2*v, v^3 and nearest-neighbor difference-cubic terms improves held-out-run mean velocity-change R2 by >0.002 ver | inconclusive |
| T5 | 2 | test | tests H6 with `test_expanded.py`: particle 1 gains [0.000178 0.001039 0.001557]; particle 2 gains [-0.00038 -0.001207 0.000399]; particle 3 gains [0.00144 0.000488 0.0006]; particle 4 gains [0.000289 0.002189 0.001848]; statistic 0.0007033058193576903 | refuted |
| D1 | 2 | decision | Expanded force basis failed meaningful improvement (<0.002 R2). Focus on statistical pooling across four physically identical particles to reduce coefficient noise; retain cubic onsite plus nearest-neighbor linear coupling. | inconclusive |
| H7 | 2 | hypothesis | All four particles share an onsite cubic and damping law, and neighbor forces depend on displacement differences; pooling particles improves generalization over separate fits. · predicts: Grouped-holdout mean velocity-change R2 gain of a pooled force fit exceeds 0.001. | inconclusive |
| T6 | 2 | test | tests H7 with `test_pool.py`: fold 0 coeff [-0.00165263 0.19623053 -0.1967685 -0.02749871 0.01520972] gain [0.00082 -0.000204 0.000672 0.00038]; fold 1 gain [0.000487 -0.000398 0.001777 0.001712]; fold 2 gain [-2.43e-04 4.87e-04 7.40e-05 2.17e-04]; statistic 0.000481755221238787 | refuted |
| H8 | 2 | hypothesis | Linear nearest-neighbor displacement coupling and common onsite cubic force substantially outperform an uncoupled linear oscillator on held-out runs. · predicts: Pooled cubic-neighbor force improves mean grouped-holdout velocity-change R2 at least 0.08 over an uncoupled linear (position,velocity) mo | inconclusive |
| T7 | 2 | test | tests H8 with `test_linear.py`: fold 0 gains [0.2127 0.20008 0.184395 0.234077]; fold 1 gains [0.217797 0.207705 0.225223 0.189779]; fold 2 gains [0.232259 0.221294 0.180052 0.223587]; statistic 0.2107457644812487 | supported |
| D2 | 2 | decision | H8 supports the pooled cubic physical model versus linear; H7 does not establish a material improvement versus the separate fits. Blend 70% pooled physical coefficients and 30% individual estimates as a shrinkage compromise; keep only directly supported nearest-neighbor graph edges. Estimate positio | inconclusive |

Sessions: [s01](20261204-140148-study-particles-structured-33728-c004-sol-r0/s01.md) · [s02](20261204-140148-study-particles-structured-33728-c004-sol-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes
Submitted graph.json, equations.json, model.py; validation mean change-R2 0.6224 vs linear VAR 0.5231. Training 3 runs of 4000 each, validation 2 of 4000, dt=.05. Data report report.py; tests test_onsite.py (H1), test_coupling.py (H2 refuted), test_neighbors.py (H3), test_kinematics.py (H4). test_higher.py run but H5 NOT formally recorded; x^5 and v^3 marginal on held-out run. Submission produced with build.py, which fits pooled 3-run discrete force and x update. Next episode: consider learning more flexible nonlinear force, e.g. sinusoidal onsite vs cubic, pairwise nonlinear interactions, optimizing regularization and shared-particle coefficients, and diagnose systematic residuals of dv. Record H5 before relying on it; its heldout gain 0.000068485, below preregistered .002. For precise equations separate continuous-time inference from discrete prediction: coefficients in equations.json are delta-v coefficients divided by .05, but forward position integration uses v*~.05 plus dv*~.020. Equations xdot currently correspond only to v, not correction, appropriate continuous-time convention. Remember lab protocol first report each new episode if required.

# Episode 2 final
First data report report.py, observation O2. Grouped-run CV: expanded nonlinear force H6 refuted (gain 0.000703 <0.002); full pooling versus separate H7 refuted for material benefit (gain 0.000482 <0.001); pooled physical cubic+nearest-neighbor model H8 supported versus uncoupled linear (gain 0.21075). Used a 70%-pooled, 30%-per-particle hybrid in build_blend.py. Validation R2 of final submission 0.6225, marginally higher than episode 1 score 0.6224. Files graph.json equations.json model.py correspond to build_blend.py. The underlying pooled force coefficients for delta-v are [-0.00120752, +0.19551677*x_i, -0.19584812*x_i^3, -0.02790215*v_i, +0.01537838*sum_neighbors(x_j-x_i)]. Model position increment approximately .05004*v_i+.0203*predicted delta-v. Equations reflect continuous derivative (force delta-v divided by dt 0.05, xdot=v).
```
