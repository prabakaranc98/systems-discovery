# Study: grid · `20261204-131804-study-grid-structured-0.2-41518-c001-five-systems-r0`

Experiment E007 · harness agent-study 0.2 · model `gpt-6-luna` · 2 episodes · $0.0435 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 93% / 93% | 0.576 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.588 | 0.576 | 1.000 | 93% / 93% | Five-bus damped swing dynamics with relative phases theta1=0 and theta_i=phi_i. Frequency derivatives have bus-specific constant and damping plus reciprocal sine coupling on the sparse undirected bus graph {(1,2),(1,5),( |
| 2 | 2 | 0.588 | 0.576 | 1.000 | 93% / 93% | Each bus frequency follows a biased swing equation with self-damping and reciprocal sinusoidal phase-difference coupling over undirected edges (1-2, 1-5, 2-3, 2-4, 3-4, 4-5); each relative phase evolves as w_i-w1. One-st |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (3 supported, 1 refuted), 4 tests, 2 decisions; 119 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 separate recordings of 4000 rows each; validation has 2 recordings of 4000 each. Variables are five frequencies and four relative phases, sampled at 0.05 s. Prior playbook for this system reports phase derivative dphi_i=w_i-w1, and sparse undirected swing coupling edges 1-2, 1-5, 2-3, 2- | inconclusive |
| H1 | 1 | hypothesis | For i=2..5, the phase angle derivative is w_i-w1 (relative to bus 1), so one-step phase changes should be accurately predicted from endpoint frequencies. · predicts: Grouped finite-difference regression of Δphi_i/0.05 on w_i-w1 will have near-unit slope, near-zero intercept, and high held-out R²; tr | inconclusive |
| H2 | 1 | hypothesis | Frequency dynamics follow a damped swing equation with self-damping and sparse reciprocal sine coupling: dw_i = constant_i - damping_i*w_i + sum_j K_ij sin(theta_j-theta_i), with theta_1=0 and an undirected sparse graph. · predicts: Bus-local sparse fits will identify reciprocal, similarly positive  | inconclusive |
| T1 | 1 | test | tests H1 with `analyze.py`: Grouped transition fit on train gives phase slopes 0.9908–0.9923 and intercepts under 2.8e-4. Validation left-endpoint phase derivative R² per phase = 0.9897, 0.9890, 0.9890, 0.9886; trapezoidal integration raises these to 0.9924, 0.9904, 0.9910, 0.9908. | supported |
| T2 | 1 | test | tests H2 with `analyze.py`: Bus-local fits show reciprocal edge sine coefficients near zero on absent pairs and near 1.82–2.08 on proposed edges. Joint symmetric fit gives edge coefficients [1.959, 2.019, 2.031, 1.911, 1.931, 2.027] in edge order (1-2,1-5,2-3,2-4,3-4,4-5), and self coefficients [-0. | supported |
| D1 | 1 | decision | The data strongly reproduce the playbook's relative-phase and symmetric sparse swing dynamics. Use the six reciprocal edges and fitted shared coefficients, with bus-specific biases/damping. Implement trapezoidal phase integration because it improved held-out phase R². Ignore the lower pooled R² in t | inconclusive |
| O2 | 2 | observation | Current episode data contains 3 independent training recordings and 2 validation recordings, each 4000 samples at 0.05 s. The variables and state ranges match the power-network setup; frequency SDs are about 0.34–0.39 and phase SDs about 0.22–0.27. The workspace carries a prior swing-model fit and p | inconclusive |
| H3 | 2 | hypothesis | The sparse swing model is correct structurally, but one-step frequency-increment predictability may improve by adding empirically estimated discrete-time corrections or past-state information (for example, autocorrelated load disturbances). · predicts: Across leave-one-training-recording-out folds,  | inconclusive |
| T3 | 2 | test | tests H3 with `cv.py`: Leave-one-recording-out mean per-variable change R²: VAR(1) 0.5676–0.5912 (folds 0.5912, 0.5874, 0.5676); adding all pairwise sine terms, quadratic/sine terms, or the previous one-step increment did not improve consistently (best fold means 0.5916, 0.5878, 0.5676; lag-augmente | refuted |
| H4 | 2 | hypothesis | The grid follows swing equations: each frequency derivative is a bus-specific bias and self-damping plus reciprocal sinusoidal flows on a sparse undirected line graph; relative phase rates are w_i-w_1. The six edges reported in the playbook are the true topology. · predicts: Grouped finite-differenc | inconclusive |
| T4 | 2 | test | tests H4 with `analyze.py`: Current data replicate relative-phase slopes 0.9908–0.9923; held-out left-endpoint phase derivative R² 0.9886–0.9897. Bus-local frequency regressions recover reciprocal pair coefficients ~1.85–2.08 on (1-2,1-5,2-3,2-4,3-4,4-5), while absent pairs are near zero. Shared fit | supported |
| D2 | 2 | decision | Retain the parsimonious six-edge swing model and trapezoidal phase update already encoded in the submission files. Current grouped fits independently reproduce reciprocal coupling, near -0.5 damping, bus-specific bias, and near-unit relative phase kinematics. Cross-validation did not support lagged- | inconclusive |

Sessions: [s01](20261204-131804-study-grid-structured-0.2-41518-c001-five-systems-r0/s01.md) · [s02](20261204-131804-study-grid-structured-0.2-41518-c001-five-systems-r0/s02.md)

## The agent's notes at the end

```
# Notes for later episodes

Fresh validation confirmed the grid playbook: grouped transitions, theta1=0, sparse reciprocal sine coupling on edges 1-2, 1-5, 2-3, 2-4, 3-4, 4-5. Refit coefficients from this dataset are in `analyze.py` / submitted files; phase trapezoidal integration is beneficial. Result is 0.5883 mean-per-variable one-step change R².

Important graph format insight: `graph.json` needs edges among available variables (`w*`, `phi*`), not bus names. Coupling is represented by phase-angle variables as parents of the endpoint frequency variables; also include frequency self damping and frequency-to-relative-phase kinematics. Avoid cross-recording differences and don't judge total fit using pooled-scale R²; average R² by variable.

Final revalidation: Grouped leave-one-recording-out tests of VAR, sine-augmented, polynomial/sine, and prior-increment models did not show a robust benefit from lagged/noisy-load corrections. Continue to prefer the sparse shared swing equations and trapezoidal phase integration. Latest submission: validation one-step mean per-variable R² 0.5883 versus 0.5880 VAR; no second submission appeared warranted.
```
