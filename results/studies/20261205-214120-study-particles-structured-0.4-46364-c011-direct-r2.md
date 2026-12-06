# Study: particles · `20261205-214120-study-particles-structured-0.4-46364-c011-direct-r2`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0553 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | 82% / 25% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 2 | 0.523 | 0.522 | 1.000 | 82% / 45% | The dynamics are well-described by ẋ_i=v_i and a damped, approximately linear acceleration field: each particle has a restoring own-position term and velocity damping, with positive nearest-neighbor position couplings.  |
| 2 (chosen) | 2 | 0.523 | 0.522 | 1.000 | 82% / 25% | The most predictive model is the pooled full-state VAR(1) fitted to within-recording transitions, expressed as a one-step map and equivalently as the derivative terms in equations.json. The causal account remains damped  |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (4 supported, 2 refuted), 6 tests, 1 decisions; 167 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 4000-row recordings; validation has 2×4000. 8 variables in stated order, 0.05 s sampling; units are positions m, velocities m/s, time s. No missing values. Train ranges x about [-1.84,1.71] m and v [-3.08,3.44] m/s. Lag-1 autocorrelations x≈0.999 and v≈0.972–0.975. Lag-1 cros | inconclusive |
| H1 | 1 | hypothesis | For each i, v_i directly determines the first-order position increment with coefficient 0.05 s. · predicts: On contiguous within-recording transitions, the pooled slope of Δx_i on v_i is between 0.049 and 0.051 s for each i, with R² above 0.99. | inconclusive |
| T1 | 1 | test | tests H1 with `test_kin.py`: Conditional slopes [0.0495223, 0.0495089, 0.0494917, 0.0494647] s; conditional R² [0.98959, 0.98910, 0.98806, 0.98837]; minimum=0.988057. | refuted |
| H2 | 1 | hypothesis | For each particle, adding its immediate neighbor position(s) to a baseline predictor of its velocity increment (all four velocities plus its own position) improves leave-one-recording-out acceleration MSE by at least 5% on average. · predicts: The pooled relative reduction in held-out squared error  | inconclusive |
| H3 | 1 | hypothesis | The direct kinematic coefficients from v_i(t) to Δx_i(t) are within 0.001 s of the 0.05 s sample interval for every particle. · predicts: Maximum absolute deviation of the four conditional full-state regression slopes from 0.05 is <0.001 s. · refines H1 | inconclusive |
| T2 | 1 | test | tests H3 with `test_kin.py`: Conditional own-velocity slopes are 0.0495223, 0.0495089, 0.0494917, and 0.0494647 s; the maximum absolute deviation from 0.05 is 0.000535324 s. | supported |
| T3 | 1 | test | tests H2 with `test_adj.py`: Leave-one-recording-out pooled acceleration SSE falls from 773876.87 to 770111.64 when adjacent positions are added, a relative reduction of 0.00486542 (about 0.49%). Reductions are inconsistent by target/recording and several are negative. | refuted |
| H4 | 1 | hypothesis | Conditional linear acceleration coefficients for each particle's own position and velocity are negative; pooled estimates are below -0.8 s^-2 and -0.3 s^-1, respectively. · predicts: The largest (least negative) pooled self-position coefficient is < -0.8 and the largest own-velocity coefficient is < | inconclusive |
| T4 | 1 | test | tests H4 with `test_force.py`: Pooled self-position coefficients for a1..a4 are [-1.2560,-1.2832,-1.2681,-1.1208]; own-velocity coefficients are [-0.5135,-0.5251,-0.5692,-0.5513]. Maximum across these eight coefficients = -0.513503. | supported |
| H5 | 1 | hypothesis | In the pooled linear acceleration model, every immediate-neighbor position coefficient is positive and greater than 0.2 s^-2. · predicts: The minimum of the six estimated directed nearest-neighbor coefficients exceeds 0.2 s^-2. · refines H2 | inconclusive |
| T5 | 2 | test | tests H5 with `test_adjcoef.py`: adjacent_coefficients [0.3680, 0.3383, 0.3383, 0.3061, 0.3061, 0.3247]; minimum_adjacent_coefficient 0.3061 | supported |
| H6 | 2 | hypothesis | Each immediate-neighbor position directly increases the target particle's acceleration (the six directed adjacent x→v edges). · predicts: In a pooled full-state linear acceleration model, all six immediate-neighbor position coefficients are positive with Newey–West HAC two-sided p-values below 0.001 | inconclusive |
| T6 | 2 | test | tests H6 with `test_adj_hac.py`: six adjacent coefficients [0.368002,0.338335,0.338321,0.306069,0.324724,0.311749]; HAC p-values [4.315e-08,2.977e-07,3.446e-06,2.473e-06,1.463e-06,1.584e-05]; all positive in each of three recordings (record-level values printed by script). Maximum p=1.584e-05. | supported |
| D1 | 2 | decision | Retain the full-state linear acceleration model and exact kinematic position update: the training-only check is stable over 10-step rollout and 3-SD pushes, and improves one-step change R² beyond the stated linear VAR benchmark on training. Expand graph.json to score all 56 non-self ordered pairs in | inconclusive |

Sessions: [s01](20261205-214120-study-particles-structured-0.4-46364-c011-direct-r2/s01.md) · [s02](20261205-214120-study-particles-structured-0.4-46364-c011-direct-r2/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

## Learned
- Preserve the Episode 1 notebook (O1, H1–H5); H5 was completed in this episode.
- H6 tested the six directed nearest-neighbor position→velocity/acceleration effects in a pooled full-state acceleration regression. Newey–West lag-40 two-sided p-values were 4.315e-08, 2.977e-07, 3.446e-06, 2.473e-06, 1.463e-06, and 1.584e-05; all coefficient signs replicated across the three training recordings. This is direct-effect evidence conditional on all observed state variables, but hidden shared forces remain a caveat.
- The original force-structured model scored validation one-step change R² 0.5228. A pooled full-state VAR(1) scored 0.5231, matching the stated VAR reference. The second submission used that VAR, represented as derivative equations. Training checks showed stable 10-step rollout and 1-/3-SD pushes; graph covered all 56 distinct ordered pairs.
- Do not infer absence from H1/H2's failed prediction thresholds: H3 established the kinematic slope magnitude, and H6 supported conditional neighbor effects despite H2's weak held-out predictive improvement.

## Next
- Review all notebook claims and distinguish magnitude/prediction from existence; test important missing edges and absence claims with error-controlled methods.
- If another data split is available, compare a physically structured model and a full VAR on held-out recordings, while avoiding tuning to validation submissions. Use HAC/block methods for autocorrelation and preserve recording boundaries.
```
