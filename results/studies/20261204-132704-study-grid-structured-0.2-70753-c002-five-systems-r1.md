# Study: grid · `20261204-132704-study-grid-structured-0.2-70753-c002-five-systems-r1`

Experiment E007 · harness agent-study 0.2.1 · model `gpt-6-luna` · 2 episodes · $0.0473 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 100% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.588 | 0.575 | 1.000 | 100% / 100% | Five-bus swing-style dynamics with a sparse undirected line set {1–2, 1–5, 2–3, 2–4, 3–4, 4–5}, bus-specific power bias, approximately 0.5 self damping, and symmetric coupling near 2 in sine of phase differences; phases  |
| 2 | 2 | 0.588 | 0.575 | 1.000 | 100% / 100% | Relative phases obey dphi_i/dt≈w_i−w1; frequency derivatives follow biased, damped swing dynamics with reciprocal sine coupling on edges (1,2), (1,5), (2,3), (2,4), (3,4), and (4,5). For the scored one-step prediction, a |

## Discovery trace (lab notebook)

2 observations, 5 hypotheses (2 open, 3 supported), 6 tests, 3 decisions; 123 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 recordings (12,000 rows total) and validation has 2 (8,000 rows), sampled at 0.05 s. Nine variables are five frequencies and four relative phases. Frequencies are centered near zero with SD ~0.35; phases have substantial variation. Prior playbook for this grid system reports phase kinema | inconclusive |
| H1 | 1 | hypothesis | Phase variables obey relative-frequency kinematics: d(phi_i)/dt = w_i - w1 for i=2..5. · predicts: Regressing observed within-recording phase derivatives on a constant, w1, and wi will produce coefficients approximately (0,-1,+1) and validation derivative R² near 0.99. | inconclusive |
| T1 | 1 | test | tests H1 with `analyze.py`: Validation derivative R² for phases 2–5 was [0.9898, 0.9890, 0.9891, 0.9886]. Train fits yielded intercepts near zero, w1 coefficients [-0.9902,-0.9920,-0.9924,-0.9923], and wi coefficients [0.9914,0.9899,0.9922,0.9923]. | supported |
| H2 | 1 | hypothesis | Frequency derivatives follow swing-like equations: bus-specific constant and self-damping plus reciprocal sine coupling over the sparse undirected edges {1–2, 1–5, 2–3, 2–4, 3–4, 4–5}; no other pair is connected. · predicts: Local regressions of each frequency derivative against its own frequency an | inconclusive |
| T2 | 1 | test | tests H2 with `analyze.py`: Local reciprocal coefficients on 1–2, 1–5, 2–3, 2–4, 3–4, 4–5 were respectively ~[1.85,1.99], [1.86,2.05], [2.08,1.96], [1.89,1.89], [1.82,1.96], [2.01,1.96]. Other-pair estimates were mostly within /0.10/; the only notable exception was a one-sided 1–4 estimate 0.27, wit | supported |
| D1 | 1 | decision | The proposed physical graph and swing equations are strongly supported, but the task's score rewards one-step change prediction. Train-fitted unrestricted VAR is marginally stronger on held-out changes (0.58796 vs 0.58735), especially for phase increments, so use a linear discrete predictor in model | inconclusive |
| H3 | 1 | hypothesis | An ordinary least-squares one-step affine predictor from the current nine-dimensional state is a slightly better practical submission predictor than the constrained physical Euler equations, because the score is based on one-step changes and the empirical phases show small discretization effects. ·  | inconclusive |
| T3 | 1 | test | tests H3 with `make_submission.py`: Train-affine delta predictor validation R² by variable [w1..w5,phi2..phi5] = [0.20017,0.35073,0.24655,0.31902,0.21012,0.99255,0.99050,0.99110,0.99090], mean 0.587959. This reproduces the predictor in model.py; it slightly exceeds the constrained physical fit mean  | supported |
| O2 | 2 | observation | The dataset has 3 training and 2 validation recordings, each 4,000 samples at 0.05 s, with 5 frequency deviations and 4 phase angles. The workspace playbook reports that the previous episode identified edges 1-2, 1-5, 2-3, 2-4, 3-4, 4-5, phase kinematics dphi_i/dt=w_i-w1, damping near -0.5, and shar | inconclusive |
| H4 | 2 | hypothesis | The system follows relative phase kinematics d(phi_i)/dt = w_i - w1 and swing-like frequency derivatives: bus-specific bias and damping plus reciprocal sine coupling over the six-line topology 1-2, 1-5, 2-3, 2-4, 3-4, 4-5. · predicts: Held-out phase derivative regressions on (w_i-w1) will have slope | inconclusive |
| T4 | 2 | test | tests H1 with `test_physics.py`: Validation phase derivative slopes on (wi,-w1) are 0.9899–0.9924 with intercepts between -0.00026 and -0.00009; phase derivative validation R² is [0.989809, 0.989036, 0.989124, 0.988633]. Local frequency sine coefficients for proposed edges are 1.85–2.08, while repre | supported |
| H5 | 2 | hypothesis | For one-step state-change prediction, a pooled affine VAR trained only on within-recording transitions is at least as robust as a constrained physics derivative predictor; any nonlinear or lagged feature enhancement must improve leave-one-recording-out prediction consistently to warrant use. · predi | inconclusive |
| T5 | 2 | test | tests H2 with `test_predictors.py`: Leave-one-recording-out mean-per-variable change R²: affine VAR 0.582414, full pairwise-sine frequency regression 0.581487, and constrained swing model 0.582091. Affine per-variable CV R² [0.2115,0.3120,0.2164,0.3248,0.2114,0.9915,0.9902,0.9923,0.9916]. On the off | supported |
| D2 | 2 | decision | Retain the six reciprocal sine-coupled lines and swing equations for the interpretable causal/equation submission, while using the train-fitted affine discrete predictor in model.py because it scores best or ties under the tested one-step metric. Remove duplicate graph entries: the prior graph write | inconclusive |
| T6 | 2 | test | tests H1 with `build_graph.py`: The inferred causal edge construction yields 27 unique directed dependencies: five frequency self-damping edges; 14 unique phase-to-frequency dependencies for the six-line network; and eight frequency-to-relative-phase dependencies. Duplicate entries from the earlier  | supported |
| D3 | 2 | decision | Submitted the deduplicated physical causal graph and swing equations, alongside the pooled affine VAR predictor. The validation score is 0.5880, matching the reference VAR(1); this confirms the physical topology is useful for identification but does not improve this noisy one-step prediction metric. | supported |

Sessions: [s01](20261204-132704-study-grid-structured-0.2-70753-c002-five-systems-r1/s01.md) · [s02](20261204-132704-study-grid-structured-0.2-70753-c002-five-systems-r1/s02.md)

## The agent's notes at the end

```
Episode 2/2 reconfirmed the grid system results. Preserve six-edge topology (12, 15, 23, 24, 34, 45), relative-phase kinematics, damping near -0.5, and reciprocal couplings near 2. The best prediction is a train-fitted affine VAR: validation R² 0.5880, same as reference; LORO mean 0.5824 vs 0.5821 for physics and 0.5815 for pairwise-sine. Deduplicate causal dependencies (27 unique graph edges). Physics is for interpretability, VAR for this one-step score.
```
