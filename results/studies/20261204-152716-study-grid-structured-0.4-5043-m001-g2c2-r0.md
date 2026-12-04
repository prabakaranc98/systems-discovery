# Study: grid · `20261204-152716-study-grid-structured-0.4-5043-m001-g2c2-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0626 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | 100% / 100% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 2 | 0.587 | 0.575 | 1.000 | 100% / 100% | The system is well described by relative-angle kinematics dphi_i/dt = w_i-w1 and bus frequency dynamics with local damping, bus-specific load offsets, and sparse sinusoidal coupling on edges (1,2), (1,5), (2,3), (2,4), ( |
| 2 (chosen) | 2 | 0.587 | 0.575 | 1.000 | 100% / 100% | Relative-angle kinematics are replicated and the sparse six-edge sinusoidal frequency-coupling structure has predictive support. Final equations use bus-specific offsets and damping with one shared coefficient per undire |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (1 open, 6 supported, 1 refuted), 7 tests, 3 decisions; 220 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 separate recordings of 4,000 samples each (12,000 total); validation has 2 recordings of 4,000 (8,000). No missing values. dt=0.05 s; w units are unspecified frequency-deviation units and phi units radians. Train ranges: w1 [-1.1188,1.2083], w2 [-1.2393,1.3231], w3 [-1.2513,1.4477], w4 [ | inconclusive |
| H1 | 1 | hypothesis | Each relative angle phi_i evolves kinematically as d(phi_i)/dt = w_i - w1 (consistent with both w values being bus frequencies and phi being relative to bus 1). · predicts: Across all training transitions, regressing each phi increment per second on w_i-w1 with a single shared slope and intercept gi | inconclusive |
| T1 | 1 | test | tests H1 with `test_phi.py`: pooled R²=0.9893004808, slope=0.9916441909, intercept=-0.0001986298, RMSE=0.0519638175 | supported |
| D1 | 1 | decision | The relative-angle kinematics are strongly supported, so I will model frequency accelerations separately using swing-equation predictors: local/neighbor frequency terms and sinusoidal angle differences. Because samples are autocorrelated, I will prioritize recording-level out-of-sample prediction an | inconclusive |
| H2 | 1 | hypothesis | Frequency accelerations are driven by pairwise sinusoidal coupling on the candidate undirected topology {(1,2),(1,5),(2,3),(2,4),(3,4),(4,5)}, in addition to local damping and a constant load term. · predicts: In leave-one-recording-out prediction, removing any one of these six edges will increase p | inconclusive |
| T2 | 1 | test | tests H2 with `test_topology.py`: Relative held-out SSE increase on removing edges 1-2: 0.023451; 1-5: 0.022269; 2-3: 0.020871; 2-4: 0.017405; 3-4: 0.018847; 4-5: 0.024883. Full-model SSE=106304.05; minimum relative loss increase=0.0174046. | supported |
| H3 | 1 | hypothesis | The other four undirected pairs, (1,3), (1,4), (2,5), and (3,5), have no material sinusoidal contribution to frequency dynamics beyond the six-edge candidate network. · predicts: Adding any one of those four candidate edges to the six-edge leave-one-recording-out model improves pooled frequency-acce | inconclusive |
| T3 | 1 | test | tests H3 with `test_non_edges.py`: Held-out CV improvement from adding edge 1-3=0.00000377; 1-4=0.00007552; 2-5=-0.00000086; 3-5=0.00003953 of target SST. Maximum=0.00007552. | supported |
| H4 | 1 | hypothesis | The supported bus topology acts through sinusoidal phase-difference terms in frequency dynamics: bus pairs (1,2), (1,5), (2,3), (2,4), (3,4), and (4,5) drive the frequency equations at their endpoints. · predicts: Removing any one pair's phase-difference term increases leave-one-recording-out pooled | inconclusive |
| T4 | 1 | test | tests H4 with `test_topology.py`: Held-out SSE increases upon removing pair terms: 1-2=0.023451; 1-5=0.022269; 2-3=0.020871; 2-4=0.017405; 3-4=0.018847; 4-5=0.024883 of SST. Minimum=0.0174046. | supported |
| D2 | 1 | decision | I will submit a sparse swing-style model: exact relative-frequency kinematics for phase rates and pooled OLS accelerations with local damping, constant load offsets, and the six supported sine-coupled bus pairs. The four additional candidate pairs showed negligible held-out gain, so I omit those pha | inconclusive |
| H5 | 2 | hypothesis | Relative-angle kinematics replicate separately in all three training recordings: each phi_i rate is predicted by w_i-w1 with pooled-per-recording R² above 0.98. · predicts: The minimum R² over the four angles and three recordings exceeds 0.98. · refines H1 | inconclusive |
| H6 | 2 | hypothesis | Relative-angle kinematics replicate separately in all three training recordings: each phi_i rate is predicted by w_i-w1 with pooled-per-recording R² above 0.98. · predicts: The minimum R² over the four angles and three recordings exceeds 0.98. · refines H1 | inconclusive |
| T5 | 2 | test | tests H6 with `replicate.py`: Per-recording angle-rate R² (phi2..phi5): rec0 0.988558774,0.989198702,0.990337361,0.989729420; rec1 0.988126417,0.988283532,0.990974314,0.990807579; rec2 0.989142224,0.987804021,0.989026158,0.986959814. Minimum=0.986959814. | supported |
| H7 | 2 | hypothesis | The phase coupling strengths are approximately reciprocal and shared across the two endpoint frequency equations, as expected for symmetric power transfer. · predicts: After expressing each supported edge's sine regressor with a consistent orientation, maximum difference between endpoint coupling co | inconclusive |
| T6 | 2 | test | tests H7 with `reciprocity.py`: Endpoint coefficients (bus endpoints 1-based): 1-2 2.015498/1.824233 (difference 0.191265); 1-5 1.840542/2.017604 (0.177061); 2-3 2.037593/2.233350 (0.195757); 2-4 1.936606/1.792445 (0.144161); 3-4 1.633016/2.043479 (0.410463); 4-5 2.068212/1.968985 (0.099227). Maximu | refuted |
| D3 | 2 | decision | Retain the six-edge sine-coupled acceleration model and exact relative-frequency angle kinematics. Per-recording checks replicated angle kinematics (H6); a tight reciprocity constraint was not borne out by endpoint OLS estimates (H7), so keep endpoint coefficients independent rather than imposing sy | inconclusive |
| H8 | 2 | hypothesis | Constraining each sinusoidal coupling coefficient to be shared across the two endpoint buses improves recording-held-out frequency-acceleration prediction relative to independent endpoint coefficients. · predicts: Mean across leave-one-recording-out folds of (unconstrained held-out SSE minus shared- | inconclusive |
| T7 | 2 | test | tests H8 with `compare_shared.py`: LOSO gains (SSE independent minus shared)/SST: heldout rec0=0.000179949, rec1=0.000088946, rec2=0.000157973; mean=0.000142290. | supported |

Sessions: [s01](20261204-152716-study-grid-structured-0.4-5043-m001-g2c2-r0/s01.md) · [s02](20261204-152716-study-grid-structured-0.4-5043-m001-g2c2-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

## What was learned
- Existing Episode 1 report and tests were retained; the recorded data report describes three clean 4,000-sample training recordings and two 4,000-sample validation recordings at 0.05 s. No differentiation crossed recording boundaries.
- Replicated relative-angle kinematics by recording (H6): minimum fixed-predictor R² over the 12 recording/angle combinations was 0.98696 (all exceeded the preregistered 0.98 threshold).
- The original six candidate coupling edges and four candidate nonedges remain supported as predictive topology claims (H2-H4). The earlier screening was based on recording-held-out predictive SSE gains. This is observational predictive evidence, not intervention-level causality.
- A tight shared endpoint coefficient criterion was not met (H7): max discrepancy between pooled endpoint OLS coefficients was 0.4105, above the 0.30 limit, driven by pair 3-4. This does not refute edge presence or possible physical symmetry under correlated/noisy regressors.
- A shared-per-edge coefficient model did have a small positive leave-one-recording-out SSE gain versus independent endpoint fits (H8): mean 0.000142 of frequency-acceleration SST. This gain is tiny and only three folds were available.
- Truth-free checks: independent model 1-step change R² 0.580 / 10-step 0.859; shared model 0.579 / 0.859. Both stable under 1/3 SD pushes (largest move 0.61 / 0.77 of data range); 30 equation terms. Graph lists 66/72 pairs, excluding only the six screened absent ordered links.
- Submission #1 (independent endpoint coefficients) validation one-step change R²=0.5873. Submission #2 (shared edge coefficients) scored 0.5874; the small improvement does not establish a substantial difference. Both are approximately tied with VAR(1) reference 0.588.
- Current submitted files are the shared-coefficient variant. Independent variants saved as `equations_independent.json` and `model_independent.py`; `build_shared.py` regenerates the constrained variant. `replicate.py`, `reciprocity.py`, and `compare_shared.py` reproduce tests.

## What to try next
- With another episode, avoid spending validation submissions on tiny changes absent strong recording-held-out improvements; the score difference here is only 0.0001.
- If worthwhile, compare a carefully preregistered small extension to the nonlinear model (e.g. discrete-time/direct increment fit, or modest additional frequency terms) via recording-blocked validation, then check stability and parameter variation. Avoid broad term searches with three training recordings.
- Preserve the distinction between predictive edge evidence and causal claims. A small LOSO effect should be reported with magnitude and limitations; tight physical parameter constraints should be checked rather than assumed.
```
