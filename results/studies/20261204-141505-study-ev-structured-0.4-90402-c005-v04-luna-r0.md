# Study: ev · `20261204-141505-study-ev-structured-0.4-90402-c005-v04-luna-r0`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0523 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.562 | – | 0.054 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.055 | 0.054 | 0.562 | – | The telemetry supports predictive speed inertia and a replicated current-to-voltage-change association after observed-state controls. A standardized ridge predictor of one-step changes from state levels gives held-out dr |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (6 supported, 1 inconclusive), 7 tests, 1 decisions; 181 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 151,414 rows in 242 separate drives (length 181–4116, median 525 s); validation 59,448 rows, 81 drives (186–2452 s). No missing state values. Training ranges: speed 0–132.08 km/h, current −250.5–113.5 A, voltage 345.5–395.5 V, SOC 9.634–100%, outdoor temp −15.5–36°C, heater 0–4250 W, AC | inconclusive |
| H1 | 1 | hypothesis | Speed has one-step inertial self-dependence: previous speed change positively predicts the next speed change across unseen drives. · predicts: A linear coefficient for prior within-recording speed change is positive, and an AR delta-speed predictor reduces held-out per-drive squared error relative t | inconclusive |
| T1 | 1 | test | tests H1 with `test_speed.py`: beta_intercept=-0.00507, beta_prev_delta=0.74305; heldout recordings=49; mean MSE reduction=3.94913 (km/h)^2; paired t=18.5384, one-sided p=8.0319e-24. | supported |
| H2 | 1 | hypothesis | Battery current directly predicts subsequent terminal-voltage change after controlling for the other observed state variables; a more positive current (less discharge/more charge) increases subsequent voltage. · predicts: On entirely held-out drives, adding current_a(t) to a linear Δvoltage model wi | inconclusive |
| T2 | 1 | test | tests H2 with `test_voltage.py`: current coefficient=+0.65607 V-change per training SD of current; 49 heldout drives; mean MSE improvement=0.35526 (V/s)^2; paired t=6.42829, one-sided p=2.77022e-08. | supported |
| H3 | 1 | hypothesis | Battery current predicts the next SOC change, conditionally on the remaining recorded state; more positive battery current (charging) increases SOC. · predicts: Adding current_a(t) to a linear model of next SOC change using the other six states improves held-out-drive MSE (one-sided paired p<0.01),  | inconclusive |
| T3 | 1 | test | tests H3 with `test_soc.py`: current coefficient=-0.001662 SOC percentage points per SD current; heldout recordings=49; MSE improvement=4.0879e-06 (percentage-points)^2; paired t=1.2546, one-sided p=0.10785. Direction is also opposite prediction. | inconclusive |
| H4 | 1 | hypothesis | A sparse-change linear predictor using only current state levels predicts held-out one-step changes better than persistence when variables are equally weighted; useful signal is expected chiefly for speed, current and voltage. · predicts: A standardized ridge Δ-state model (penalty 1 on standardized | inconclusive |
| T4 | 2 | test | tests H4 with `test_ridge.py`: heldout 49; mean equal-variable relative improvement=0.0682610664822267; t=16.752735292939697; p=5.4813686052404825e-22; R2 by variable [0.28002727, 0.04308278, 0.06490833, 0.00866847, 0, 0.00083612, 0] | supported |
| H5 | 2 | hypothesis | The current→voltage one-step predictive effect reported in H2 replicates on a disjoint set of held-out drives: current adds held-out prediction of voltage change after controlling other recorded state levels. · predicts: In split groups[1::5], adding current to the OLS voltage-change model yields po | inconclusive |
| T5 | 2 | test | tests H5 with `replicate_voltage.py`: current coefficient=0.6457350200278325 per SD; 49 heldout drives; mean MSE improvement=0.3541500826170737; t=6.336732698715779; p=3.827334634546004e-08 | supported |
| H6 | 2 | hypothesis | Speed's positive one-step inertial dependence (previous speed change predicting the next) replicates in a disjoint held-out fold of drives. · predicts: With drives groups[1::5] held out, the previous speed-change coefficient is positive and yields positive per-drive held-out MSE gain over persistenc | inconclusive |
| T6 | 2 | test | tests H6 with `replicate_speed.py`: beta intercept=-0.0046581857153585; previous-change coefficient=0.7421398415893682; 49 heldout drives; mean MSE reduction=3.879910752303867; t=18.788376233291753; p=4.5580954776834096e-24 | supported |
| D1 | 2 | decision | Retain the training-fit standardized ridge change model: H4 showed a statistically reliable 6.8% equal-variable relative MSE gain on held-out drives, and truth-free checks found stable rollouts (10-step change R²=0.066, max 3-SD push only 0.23 data ranges). Keep outdoor temperature and AC at persist | inconclusive |
| H7 | 2 | hypothesis | A full unregularized linear change model including outdoor-temperature and AC changes predicts held-out changes better than H4's ridge-plus-persistence model; the validation result suggests the sparse ridge may underfit. · predicts: On a previously unused every-fifth-drive fold groups[2::5], the ful | inconclusive |
| T7 | 2 | test | tests H7 with `compare_linear.py`: 48 heldout drives; mean equal-variable normalized MSE gain of full OLS over H4 ridge/persistence=0.043735373547461875; t=7.313335037665159; p=1.370692073947241e-09 | supported |

Sessions: [s01](20261204-141505-study-ev-structured-0.4-90402-c005-v04-luna-r0/s01.md) · [s02](20261204-141505-study-ev-structured-0.4-90402-c005-v04-luna-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 closeout

- O1 is the inherited data report; 242 training drives/151,414 rows and 81 validation drives/59,448 rows, complete measurements. Do not redo.
- H4 supported: grouped held-out standardized ridge change model with no-change for outdoor temperature and AC improved equal-variable normalized MSE by 0.0683 over persistence (49 drives; p=5.48e-22). Individual change R²: speed .280, current .043, voltage .065, SOC .009, OAT 0, heater .0008, AC 0.
- Replication: speed previous-change predicts next speed change on a disjoint fold, coefficient .742, p=4.56e-24 (H6). Current predicts subsequent voltage change with other observed state controls, independently replicated; current coefficient .646/SD, p=3.83e-8 (H5). H1/H2 also supported in episode 1. These are observational/predictive results, not proof of direct causal mechanisms.
- H3 (current→SOC) remains inconclusive (p=.108); do not assert absence.
- First submitted ridge model scored validation one-step change R²=.0547 (VAR reference .0971). Training truth-free check was stable (10-step rollout R² .066, 3-SD pushes max .23 data range). Its graph ranked only the two tested edges highest; all 49 ordered pairs including self pairs were listed, untested pairs neutral.
- H7 supported on a separate grouped holdout: full standardized OLS change model outperformed H4 ridge/persistence by .0437 equal-variable normalized MSE (48 drives, p=1.37e-9). Before episode end I rebuilt model.py/equations.json using full OLS, including all outputs; that candidate was NOT checked or submitted because the episode step limit was reached. The first submitted model remains the ridge version. If a future opportunity exists, check and validate the OLS candidate rather than assuming it will improve validation; OLS may be sensitive to outliers.
```
