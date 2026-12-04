# Study: particles · `20261204-132648-study-particles-structured-70748-c002-five-systems-r1`

Experiment E007 · harness agent-study 0.3.1 · model `gpt-6-luna` · 2 episodes · $0.0372 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 85% | 0.622 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.623 | 0.622 | 1.000 | 100% / 85% | Four damped Duffing-like particles coupled by a weak nearest-neighbor spring chain. Each acceleration is a shared constant plus own-velocity damping, positive linear and negative cubic self-restoring terms, and nearest-n |
| 2 | 2 | 0.623 | 0.622 | 1.000 | 100% / 85% | Four particles follow shared damped nonlinear onsite oscillators with positive nearest-neighbor displacement coupling. Each velocity drives its position and each position/velocity influences its own acceleration; couplin |

## Discovery trace (lab notebook)

2 observations, 5 hypotheses (4 supported, 1 refuted), 5 tests, 2 decisions; 127 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report: train has three independent 4000-row recordings (12,000 rows), validation two independent 4000-row recordings (8,000 rows), all variables present and no missing values; dt is 0.05 s throughout. Position ranges are about [-1.84,1.71] (train) and [-1.83,1.73] (validation); velocity ranges | inconclusive |
| H1 | 1 | hypothesis | Acceleration includes a shared positive nearest-neighbor displacement coupling: each adjacent position x_j drives the acceleration of x_i toward x_j, with no evidence yet for non-neighbor coupling. · predicts: In leave-one-recording-out prediction, adding the sum of adjacent displacements to a share | inconclusive |
| T1 | 1 | test | tests H1 with `test_local.py`: mean_gain=0.006278895385950463; fold_gains=[0.005644948813613437,0.006507513670330978,0.006684223673906975]; full_coefficients=[-0.027759074645714105,-0.562478345076541,3.9009427586335144,-3.911612382776343,0.30660048246168625]; full_accel_r2=0.2706936455915794 | supported |
| H2 | 1 | hypothesis | Each particle has a shared onsite nonlinear restoring acceleration: own position drives own velocity-change through positive linear and negative cubic terms, in addition to velocity damping; the cubic term materially improves generalization. · predicts: A pooled model with own x and x³ predicts held | inconclusive |
| T2 | 1 | test | tests H2 with `test_cubic.py`: mean_gain=0.20468133403919866; fold_gains=[0.20038545090185145,0.20278327821046782,0.21087527300527675]; full_coefficients=[-0.027759074645714105,-0.562478345076541,3.9009427586335144,-3.911612382776343,0.30660048246168625] | supported |
| H3 | 1 | hypothesis | The recorded position increment follows a trapezoid-like correction with Δx≈dt*v+0.4*dt*Δv rather than the conventional 0.5 coefficient, and using 0.4 yields a modest but replicated gain. · predicts: Across whole-recording training holdouts, c=0.4 gives a mean position-change R² greater than c=0.5 b | inconclusive |
| T3 | 1 | test | tests H3 with `test_kin.py`: mean_gain=0.0005266268133852966; fold_gains_and_train_c=[(0.0005336151128220168,0.40065495456090766),(0.0005005941590813245,0.4008925054943975),(0.0005456711682525484,0.4011438988401933)]; full_train_c=0.40089637742947964 | supported |
| H4 | 1 | hypothesis | There is no useful direct non-neighbor position coupling in acceleration once self restoring dynamics and nearest-neighbor coupling are included; retain a chain rather than a dense position graph. · predicts: Adding separate displacement terms from all particles at graph distance at least two will n | inconclusive |
| T4 | 1 | test | tests H4 with `test_distant.py`: mean_gain=-0.00048015213987454935; fold_gains=[-0.0006558498052214867,-0.0001312123622264627,-0.0006533942521756986] | supported |
| D1 | 1 | decision | Use the pooled shared nonlinear oscillator with nearest-neighbor displacement coupling, and a position update coefficient near 0.401. Whole-recording holdouts support the cubic onsite force, modest local coupling, and kinematic correction; adding all non-neighbor terms hurt prediction. Keep the grap | inconclusive |
| O2 | 2 | observation | Episode 2 data report rerun: data/train.csv has three independent 4000-row recordings and data/validation.csv has two independent 4000-row recordings, all 8 state variables with no missing values. Sampling interval is uniformly 0.05 s; x variables are positions and v variables position-units/s. Trai | inconclusive |
| H5 | 2 | hypothesis | The physical coefficients vary by particle enough that allowing particle-specific coefficients improves held-out acceleration prediction beyond the shared pooled model. · predicts: Across leave-one-recording-out folds, the particle-specific form will increase mean held-out acceleration R² by more th | inconclusive |
| T5 | 2 | test | tests H5 with `test_hetero.py`: mean_gain=-0.000333178950471; fold_gains=[-0.000132302063058,-0.000766667174824,-0.000100567613531]. | refuted |
| D2 | 2 | decision | The additional whole-recording test did not support particle-specific coefficients, so retain the existing pooled shared nonlinear oscillator and nearest-neighbor chain rather than add parameters. The current files implement the previously successful forecast (validation one-step change R² reported  | inconclusive |

Sessions: [s01](20261204-132648-study-particles-structured-70748-c002-five-systems-r1/s01.md) · [s02](20261204-132648-study-particles-structured-70748-c002-five-systems-r1/s02.md)

## The agent's notes at the end

```
# Episode 2 notes — four-particle oscillator

## Data and handling
- `data/train.csv`: 3 independent recordings, 4000 samples each; `data/validation.csv`: 2 independent recordings, 4000 samples each. Variables ordered `x1..x4,v1..v4`; dt=0.05 s; no missing values. Treat recordings independently and never create transitions across recording boundaries.
- Positions are about [-1.8,1.7], velocities about [-3.1,3.4], and mean lag-one own-variable autocorrelation is ~0.985. Position/velocity one-step dynamics are therefore strongly persistent, with thermal variability in acceleration.

## Model and evidence
- Shared acceleration structure worked: `a_i = c0 + gamma*v_i + alpha*x_i + beta*x_i^3 + k*sum_adjacent(x_j-x_i)`.
- Supported tests from the prior episode: positive local neighbor displacement coupling (H1), shared onsite nonlinear restoring force (H2), and position increment correction near 0.4 (H3). Distant-position additions hurt held-out prediction (H4).
- Episode 2 preregistered comparison tested particle-specific versus shared coefficients using leave-one-recording-out acceleration R². Per-particle fits lost in all folds; mean gain was -0.00033318 (T5, H5 refuted). Continue using pooled coefficients.
- Final retained model files (`model.py`, `equations.json`, `graph.json`) scored validation one-step change R²=0.6225, compared with VAR(1) reference 0.5231. No further validation tuning is appropriate. One submission was made in this episode; it returned the same reported score of 0.6225.

## Next steps
- If new independent training recordings become available, preregister whole-recording holdout comparisons for physically motivated variants (for example, integration/update scheme or small particle heterogeneity), with meaningful improvement thresholds. Do not pursue extra parameters based on in-sample fit.
- Keep acceleration residual predictability and distant couplings excluded absent replicated held-out evidence. The thermal acceleration noise appears hard to forecast at one lag.
```
