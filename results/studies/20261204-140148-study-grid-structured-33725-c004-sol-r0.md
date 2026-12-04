# Study: grid · `20261204-140148-study-grid-structured-33725-c004-sol-r0`

Experiment E009 · harness agent-study 0.3.2 · model `gpt-6-sol` · 2 episodes · $0.8130 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.994 | 100% / 100% | 0.576 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.587 | 0.575 | 0.994 | 100% / 100% | Relative phases integrate w_i-w1; frequencies follow damping and sine coupling on six undirected physical connections 1-2, 1-5, 2-3, 2-4, 3-4, 4-5, fitted to three train recordings. |
| 2 (chosen) | 2 | 0.588 | 0.576 | 0.994 | 100% / 100% | Six-edge swing-equation network with own-bus frequency damping and restoring sine phase coupling; relative angles follow bus-frequency differences. Use tested midpoint discrete-time phase update to account for accelerati |

## Discovery trace (lab notebook)

2 observations, 5 hypotheses (1 open, 3 supported, 1 refuted), 4 tests, 1 decisions; 123 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train: 3 recordings of 4000 rows; validation: 2 of 4000. Sampling 0.05 s, w rad/s and phi radians. No missing. w ranges roughly -1.6..1.5 and phi -1.36..0.59. Autocorrelation lag 1 w ~0.975 and phi ~0.994. Raw lag correlations show phi_i and w_i-w1 association but are not enough to identify links. | inconclusive |
| H1 | 1 | hypothesis | The relative phase dynamics are primarily determined by the matching bus frequency difference, d(phi_i)/dt = w_i - w1 (with possible numerical integration effects). · predicts: The held-out R2 of a regression of phase increments on only own w_i-w1 exceeds 0.8 averaged over 4 phases. | inconclusive |
| T1 | 1 | test | tests H1 with `phase_test.py`: Heldout phase R2: 0.98920085, 0.98789358, 0.98910487, 0.98703843; mean 0.98830943. Slopes ~0.04951-0.04964. | supported |
| H2 | 1 | hypothesis | Bus frequency accelerations depend on own damping and sparse phase-angle sine differences between physically connected buses; each bus has at most three connections. · predicts: At least five of the ten candidate undirected sine couplings produce heldout squared-error improvement above 0.001 over th | inconclusive |
| O2 | 2 | observation | Across three 4000-state training recordings and two 4000-state validation recordings, all nine series complete. Frequencies range approximately -1.51 to 1.45 rad/s and relative phases -1.30 to 0.58 radians. Frequency lag-1 autocorrelation ~0.975, phases ~0.993-0.996. Phase/frequency cross-lag correl | inconclusive |
| H3 | 2 | hypothesis | The discrete-time update includes second-order integration effects: predicting phase increments using an estimated next frequency instead of only the initial frequency improves heldout phase-change R2. · predicts: A midpoint phase integrator with next frequencies predicted by the sparse network equa | inconclusive |
| T2 | 2 | test | tests H3 with `midpoint_test.py`: euler 0.9882330543139433 mid 0.9902720059029619 improvement 0.0020389515890186782 | supported |
| H4 | 2 | hypothesis | Conditioning on the other observed frequencies and phase angles improves one-step frequency-change prediction beyond the sparse swing-equation model. · predicts: Full VAR(1) produces a held-out improvement in mean frequency-change R2 greater than 0.001 over sparse sine own-frequency swing dynamics. | inconclusive |
| T3 | 2 | test | tests H4 with `compare_test.py`: sparse 0.22973912858171489 VAR 0.22935165990972126 hybrid 0.22935751008039862 fullsine 0.2296753442979523 all 0.2294488649802334 VAR-minus-sparse -0.00038746867199362933 | refuted |
| H5 | 2 | hypothesis | The grid has six bidirectional physical phase couplings: bus pairs 1-2, 1-5, 2-3, 2-4, 3-4, 4-5, while the other four pairs do not couple. · predicts: Six candidate bidirectional pairs have negative-restoring sine coefficients and at least 0.001 held-out R2 ablation gain per direction, and four pair | inconclusive |
| T4 | 2 | test | tests H5 with `coupling_test.py`: bidirectional pair count 6.0 | supported |
| D1 | 2 | decision | Keep the six-sine-coupling network and own-bus frequency damping rather than dense VAR: held-out comparison refutes VAR superiority. Replace Euler phase step with the tested midpoint prediction, which improves phase-change R2 without changing continuous-time physical phase equations. | inconclusive |

Sessions: [s01](20261204-140148-study-grid-structured-33725-c004-sol-r0/s01.md) · [s02](20261204-140148-study-grid-structured-33725-c004-sol-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes
Three training recordings, each 4000 states, 0.05 s intervals. First-order phase kinematics verified: phi_i change fitted slope ~0.0495*(w_i-w1), heldout R2 0.988. Frequency changes: fit intercept, own frequency and all four sine phase differences; conditional heldout regression finds six robust symmetric couplings on pairs (1,2), (1,5), (2,3), (2,4), (3,4), (4,5); other effects near zero. Sparse sine model validation average R2 0.5873, slightly below baseline linear VAR 0.588, likely nonlinear differences tiny at these amplitudes and strong unpredictable load noise. model.py already written, equations.json and graph.json generated. H2 test logging repeatedly failed despite script output '6'; H1 successfully tested. Important graph correction: w1 depends phi2, phi5, no phi1 column. Next try full multivariate VAR and model augmented with sine terms and w cross-effects, test held-out, regularization, nonlinear phase kinematics midpoint integration and different function basis. Graph should distinguish conditional predictive edges from derivative edges. Run own scoring on held-out recording to optimize. Check output protocol tests: numerical result checker rejected coupling_test.py for unknown reason.
Episode 2: final submitted files retain six-bus-pair sparse topology and nonlinear sine equations, but model.py uses trapezoid of current and predicted next frequency differences. Validated R2 0.5882649837300031. H3 and H5 supported; H4 (dense VAR advantage) refuted. Graph has 28 edges with reference-bus relative phase representation.
Next run: assess stronger methods only if more data available; model performance on frequencies is load-noise limited. Score changes per column; validate decisions on disjoint recordings. Preserve physical continuous phase equations while integrating with midpoint in model.py. Exact submitted validation R2 0.588265.
```
