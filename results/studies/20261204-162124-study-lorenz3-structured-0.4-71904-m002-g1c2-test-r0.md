# Study: lorenz3 · `20261204-162124-study-lorenz3-structured-0.4-71904-m002-g1c2-test-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0540 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 100% | 0.996 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.487 |
| SINDy (equations, model) | – | 100% / 12% | 0.996 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.996 | 0.996 | 1.000 | 100% / 100% | The system is the canonical Lorenz flow in the recorded coordinates: z1'=10(z2-z1), z2'=28z1-z1*z3-z2, z3'=z1*z2-(8/3)z3. Independent-recording tests support the fixed equations; RK4 materially improves discrete-time pre |
| 2 | 2 | 0.996 | 0.996 | 1.000 | 100% / 100% | The system is the canonical Lorenz flow in z1,z2,z3, with the one-step transition evaluated by two RK4 substeps. The cross-variable graph includes z1→z2,z1→z3,z2→z1,z2→z3,z3→z2; z3→z1 is omitted based on a small incremen |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (4 supported, 1 refuted), 5 tests, 2 decisions; 167 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Report for train (3 independent recordings, 2500 samples each) and validation (2, 2500 each): variables z1,z2,z3 dimensionless; dt exactly 0.02, no missing values. Train ranges z1 [-18.21,18.20], z2 [-24.29,24.46], z3 [5.75,45.49]. Lag-1 autocorrelations consistently about [0.994,0.989,0.983]. Lagge | inconclusive |
| H1 | 1 | hypothesis | A degree-2 polynomial state-to-derivative model captures the shared deterministic dynamics well enough to predict unseen training recordings, with mean held-out-recording change R² above 0.95. · predicts: Leave-one-recording-out mean R² across z1,z2,z3 exceeds 0.95. | inconclusive |
| T1 | 1 | test | tests H1 with `test_poly.py`: LOO R² by recording: [[0.994266,0.993533,0.997114],[0.994257,0.992671,0.997000],[0.994018,0.992389,0.996907]], mean=0.994684. | supported |
| H2 | 1 | hypothesis | The shared dynamics are the canonical Lorenz equations in the recorded coordinates: z1'=10(z2-z1), z2'=28z1-z1*z3-z2, z3'=z1*z2-(8/3)z3. · predicts: Without fitting parameters, the canonical equations yield mean one-step change R² above 0.97 on a held-out train recording. · refines H1 | inconclusive |
| T2 | 1 | test | tests H2 with `test_lorenz.py`: Fixed canonical Lorenz Euler model held-out R² per recording: [0.983185,0.979072,0.983363], [0.983822,0.978599,0.983206], [0.983451,0.978739,0.983305]; mean 0.981860. | supported |
| H3 | 1 | hypothesis | Fourth-order Runge–Kutta integration of the fixed Lorenz vector field improves one-step held-out change prediction over explicit Euler at dt=0.02. · predicts: Mean leave-one-recording-out change R² improves by at least 0.0002 over Euler. · refines H2 | inconclusive |
| T3 | 1 | test | tests H3 with `test_rk4.py`: LOO Euler mean change R²=0.981860; RK4 mean=0.996260; improvement=0.014399. Fold RK4 per-variable R² consistently about [0.994,0.997,0.998]. | supported |
| H4 | 2 | hypothesis | There is no practically meaningful direct contribution from z3 to the instantaneous z1 derivative once z1 and z2 dynamics are accounted for; in particular, adding all degree-at-most-two terms involving z3 explains less than 0.01% of the remaining z1-derivative variation. · predicts: The partial R² o | inconclusive |
| T4 | 2 | test | tests H4 with `test_z3_to_z1.py`: partial_r2=0.592280855128 base_sse=197347.029569 augmented_sse=80462.1621389 coefficients=[-0.03768103645838378, -0.08056746562513051, -0.006501218446830016, 0.0006873545175466942] | refuted |
| H5 | 2 | hypothesis | Once the finite-time transition implied by the canonical Lorenz vector field is accounted for, adding z3-containing state terms does not contribute a practically meaningful direct z3-to-z1 transition effect on the observed sampling interval. · predicts: Candidate terms z3, z1*z3, z2*z3, z3^2 will ex | inconclusive |
| T5 | 2 | test | tests H5 with `test_rk4_edge_screen.py`: incremental_over_total=8.9094904915e-05 baseline_residual_sse=32.9798304411 augmented_residual_sse=32.4845871306 total_change_ss=5558.60417575 coefficients=[-0.00046012025888010795, -3.3295015424790348e-06, 3.721000405508485e-05, 8.30697875715903e-06] | supported |
| D1 | 2 | decision | The first edge screen used forward differences as if they were instantaneous derivatives and produced a large z3 association; that is consistent with indirect finite-step curvature, not a direct edge. I therefore conditioned the follow-up magnitude screen on the fixed RK4 Lorenz transition, which su | inconclusive |
| D2 | 2 | decision | The training check's graph coverage reports 8 listed edges for a six-pair cross-variable inventory. Remove the three self-links from graph.json (the equations still retain the self terms); retain all six cross-variable pairs except the tested-negligible z3→z1. The rollout, push, and term-count check | inconclusive |

Sessions: [s01](20261204-162124-study-lorenz3-structured-0.4-71904-m002-g1c2-test-r0/s01.md) · [s02](20261204-162124-study-lorenz3-structured-0.4-71904-m002-g1c2-test-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

This system was identified as the canonical Lorenz flow in the recorded coordinates. Equations: z1'=10(z2-z1), z2'=28z1-z1*z3-z2, z3'=z1*z2-(8/3)z3. Training-only evidence: degree-2 derivative regression held out by complete recording gave mean R² 0.9947 (H1); fixed-parameter Lorenz equations with Euler scored 0.9819 and with RK4 scored 0.9963 in the same recording-wise test (H2/H3). The final validation one-step R² was 0.9963, vs the stated VAR reference 0.4849. Current graph includes all nine ordered pairs; z3→z1 is left in at low confidence because absence was not tested.

For another episode on this system, keep the canonical RK4 model as baseline. If more budget is available, use training-only whole-recording cross-validation for any alternative parameter estimates, explicitly test each graph edge and absence (particularly z3→z1) with dependence-aware inference or controlled ablations, and only then revise graph scores. The 3-SD push check moved 1.31 data ranges; do not “stabilize” a genuinely chaotic field by clipping without evidence. A second RK4 half-step was used as a modest numerical refinement after check; verify it if revising.

Episode 2: confirmed the fixed Lorenz/RK4 model (submission #2 validation R² 0.9963). A forward-difference z3→z1 screen was misleading because finite-step indirect curvature: its candidate terms explained 0.592 partial R² after only the instantaneous z1 base terms. Following the fixed RK4 transition, added z3 terms explained 8.91e-5 of total z1 change variation. Graph excludes this cross-edge, retains the other five cross-edges, and omits self-links from graph inventory while retaining self terms in equations. Check after graph cleanup: rollout R² .996 / .999 at 1/10 steps; pushes 0.94/1.31 data ranges.
```
