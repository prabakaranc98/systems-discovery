# Study: grid · `20261204-133448-study-grid-structured-5858-c003-five-systems-fresh-r1`

Experiment E007 · harness agent-study 0.3.2 · model `gpt-6-luna` · 2 episodes · $0.0580 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.682 | 60% / 31% | 0.574 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.587 | 0.574 | 0.682 | 60% / 31% | Relative phases evolve by the tested kinematic relation phi_i_dot = w_i - w1. The frequency conditional mean is represented by a pooled linear regression on the current nine-state vector; available held-out tests did not |
| 2 | 2 | 0.587 | 0.574 | 0.682 | 60% / 31% | The relative phase angles obey the kinematic relation d(phi_i)/dt = w_i - w1. Frequency evolution is represented by a pooled linear conditional-mean regression on the current nine-dimensional state, which is a predictive |

## Discovery trace (lab notebook)

2 observations, 5 hypotheses (1 supported, 4 refuted), 5 tests, 3 decisions; 168 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | data/train.csv: recordings=3, lengths=[4000, 4000, 4000], dt=0.05 s
variables=w1,w2,w3,w4,w5,phi2,phi3,phi4,phi5; missing=0
units: w1..w5 frequency deviations (units unspecified); phi2..phi5 radians
ranges: w1..w5 [-1.51,1.45], phi2..phi5 [-1.21,0.58]
lag1 autocorrelation ranges: w=0.973..0.978, phi | inconclusive |
| H1 | 1 | hypothesis | Each relative phase angle phi_i evolves kinematically as d(phi_i)/dt = w_i - w1 (up to small sampling/noise error). · predicts: A predictor 0.05*(w_i-w1) will explain >95% of one-step phase changes on a whole held-out training recording, with near-unit slope. | inconclusive |
| T1 | 1 | test | tests H1 with `test_phase.py`: heldout_phase_change_R2=0.9883435784908405; fitted_slopes=[0.992136, 0.990575, 0.990951, 0.991012] | supported |
| H2 | 1 | hypothesis | The candidate swing-equation library of all pairwise sin(angle differences) terms provides meaningful additional one-step predictability of frequency changes beyond a linear state model. · predicts: Adding ten pairwise sine features will improve mean leave-one-recording-out R² across w1..w5 by more  | inconclusive |
| T2 | 1 | test | tests H2 with `test_sine.py`: mean_w_R2_increment=-0.0004633324881703427; fold_differences=[[0.002959,-0.001621,0.000671,-0.003057,-0.001084],[-0.000468,-0.001649,0.000313,0.000215,0.000704],[-0.000591,-0.000054,-0.001152,-0.001312,-0.000824]] | refuted |
| D1 | 1 | decision | The phase kinematics passed a strict held-out recording test. In contrast, an expanded all-pairs swing-sine library did not improve held-out frequency-change prediction, with the sign of average incremental R² slightly negative; its coefficients were also unstable across recordings. I will avoid ass | inconclusive |
| O2 | 2 | observation | Data report rerun for episode 2: train has 3 recordings of 4000 samples each; validation has 2 of 4000; dt 0.05 s; no missing data. Variables are w1..w5 (frequency deviations, units unspecified) and phi2..phi5 (radians). Train ranges: w -1.51..1.45, phases -1.21..0.58; validation ranges w -1.60..1.5 | inconclusive |
| H3 | 2 | hypothesis | A small standardized ridge penalty on the one-step frequency-change regression improves generalization across whole recordings compared with ordinary least squares. · predicts: Leave-one-recording-out mean R² over the five frequency changes increases by more than 0.002 using ridge penalty λ=0.1 on s | inconclusive |
| T3 | 2 | test | tests H3 with `test_ridge.py`: mean_increment=1.3726165443520936e-07; fold_target_increments=[[-0.0,3e-07,6e-07,8e-07,-0.0],[-1e-07,-6e-07,-4e-07,-3e-07,-0.0],[3e-07,6e-07,4e-07,2e-07,2e-07]] | refuted |
| H4 | 2 | hypothesis | A pooled linear conditional-mean predictor for frequency changes, combined with exact relative-phase kinematics, generalizes across separate recordings. · predicts: The combined one-step predictor will attain mean held-out R² greater than 0.55 averaged equally over all nine state changes in leave-on | inconclusive |
| T4 | 2 | test | tests H4 with `test_pooled.py`: mean_r2=0.453462181533797; fold_r2=[[0.020949,0.0315353,0.0256096,0.032634,0.0223649,0.9885588,0.9891987,0.9903374,0.9897294],[0.0218708,0.0306771,0.0202193,0.03275,0.0221598,0.9881264,0.9882835,0.9909743,0.9908076],[0.0193038,0.0294868,0.0176,0.0299394,0.0174308,0.98 | refuted |
| D2 | 2 | decision | Retain the pooled linear frequency-change conditional-mean fit and the directly tested exact phase kinematics, rather than add an unvalidated nonlinear sine library or shrinkage. The ridge test showed essentially no held-out change, and all-pair sine terms previously failed the cross-recording incre | inconclusive |
| H5 | 2 | hypothesis | A small data-calibrated slope on each exact relative-phase kinematic increment improves prediction of phase changes under recording-level holdout, because the sampled/noisy observations show slight attenuation from the ideal unit slope. · predicts: Fitting a zero-intercept multiplier for each angle' | inconclusive |
| T5 | 2 | test | tests H5 with `test_phase_cal.py`: mean_increment=7.144522204124981e-05; fold_increments=[[8.002e-05,6.299e-05,5.377e-05,3.734e-05],[0.00011206,9.439e-05,4.711e-05,6.525e-05],[5.823e-05,8.913e-05,7.879e-05,7.826e-05]]; fitted_slopes=[[0.9907192,0.99041176,0.99212654,0.9915669],[0.99161513,0.99133047 | refuted |
| D3 | 2 | decision | Keep submission #2 unchanged after the phase-slope calibration test: its mean held-out gain (7.14e-5 R²) was consistently positive but below the pre-registered 1e-4 threshold, so it did not justify replacing the exact unit-slope kinematics. Submission #2 matched submission #1 at validation R² 0.5870 | inconclusive |

Sessions: [s01](20261204-133448-study-grid-structured-5858-c003-five-systems-fresh-r1/s01.md) · [s02](20261204-133448-study-grid-structured-5858-c003-five-systems-fresh-r1/s02.md)

## The agent's notes at the end

```
Episode 1 (five-bus power system)

Data report: train 3 x 4000, validation 2 x 4000, dt 0.05 s, no missing values; frequency units were not specified, phases in radians. Dynamics were highly autocorrelated (w lag-1 around .97-.98, phases around .99-.996), so avoid cross-recording transition artifacts.

Tested H1: fixed phi_i change = 0.05*(w_i-w1) on held-out train recording 2 gave R² .9883436; per phase slopes around .991. Supported.
Tested H2: pairwise sine(angle differences) added to linear state predictors failed to improve held-out mean frequency R² (+.01 criterion); increment -0.0004633. Refuted as a predictive-increment claim, not as a physical-edge absence.

Submission used pooled linear state regression for frequency changes and exact phase kinematics; validation one-step R² .5870, near VAR reference .588. Electrical topology was not confidently resolved from available tests. Next episode: keep careful graph/equation distinction and try smoothing/noise-aware derivative or physically constrained sparse model only if supported by recording-level validation; potential nonlinear terms were too collinear/noisy in this run.

Episode 2 (power network): repeated the report. OLS vs standardized ridge λ=.1 gave essentially zero CV difference (1.37e-7). A calibrated phase slope gave a positive but tiny held-out phase R² gain (7.14e-5), below the 1e-4 criterion, so kept exact slope=1. Strict leave-one-recording-out frequency-change R² was only .02-.03 per w variable, while exact phase changes scored ~.988-.991; mean across all nine changes .453, so pooled forecasting does not imply stable cross-recording physical coupling. Resubmitted pooled linear frequency conditional mean + exact phase kinematics; validation score 0.5870. Topology stays unresolved; avoid claiming absent electrical edges.
```
