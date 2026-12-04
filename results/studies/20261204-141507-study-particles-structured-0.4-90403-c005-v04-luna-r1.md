# Study: particles · `20261204-141507-study-particles-structured-0.4-90403-c005-v04-luna-r1`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0565 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 82% / 64% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.523 | 0.522 | 1.000 | 82% / 64% | The system is well described by kinematics xdot_i≈v_i and damped, linearly coupled accelerations: each particle has a restoring self-position term, damping, and positive nearest-neighbor position-to-acceleration coupling |
| 2 | 2 | 0.523 | 0.522 | 1.000 | 82% / 64% | Four damped oscillators with near-kinematic position updates and acceleration set primarily by own restoring position, nearest-neighbor positions and own velocity, plus thermal noise. H1 supports Δx≈0.05v; H3 supports po |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (3 supported, 5 refuted), 8 tests, 2 decisions; 191 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 3 independent 4,000-row recordings; validation has 2 independent 4,000-row recordings. All variables complete, dt=0.05 s. Units are positions and velocities but scale units unspecified. Position ranges roughly [-1.84,1.71], velocity ranges [-3.08,3.44]. Lag-1 autocorrelations are .9986- | inconclusive |
| H1 | 1 | hypothesis | Each position's one-step change is primarily its own current velocity times dt (kinematic relation), with a velocity-only predictor generalizing to unseen recordings. · predicts: Leave-one-recording-out pooled R² for predicting Δx_i from v_i on held-out recordings exceeds 0.90 across positions. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Held-out R² [0.989028, 0.988558, 0.987544, 0.987911]; minimum=0.9875443256310006. | supported |
| H2 | 1 | hypothesis | At least one other particle's position directly contributes to a particle's acceleration beyond own position and velocity, consistent with mechanical coupling. · predicts: Adding all cross-particle positions to an own-position/own-velocity acceleration model improves leave-one-recording-out pooled a | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: LOO acceleration R² base [0.067176, 0.063103, 0.056889, 0.057737], augmented [0.069954, 0.069548, 0.063136, 0.058713]; mean per-target gain=0.004111673737603405. | refuted |
| H3 | 1 | hypothesis | The four particles have positive nearest-neighbor position-to-acceleration effects (x2→v1, x1→v2, x3→v2, x2→v3, x4→v3, x3→v4), after controlling for all positions and target's own velocity. · predicts: A moving-block bootstrap yields a simultaneous familywise 95% lower confidence bound above zero fo | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Neighbor acceleration coefficients [0.367823, 0.336535, 0.337815, 0.306774, 0.326026, 0.311683]; Bonferroni simultaneous lower bounds [0.223784, 0.155417, 0.159501, 0.164059, 0.158851, 0.120348]; minimum=0.1203482518168777 (350 bootstrap replicates, block length 100). | supported |
| H4 | 1 | hypothesis | Each particle's own position and velocity have negative conditional coefficients in its acceleration (restoring force and drag), controlling for all positions. · predicts: Simultaneous Bonferroni 95% upper block-bootstrap bounds for all four own-position and four own-velocity coefficients are below  | inconclusive |
| T4 | 1 | test | tests H4 with `test_h4.py`: Self-position and self-velocity acceleration coefficients [-1.255383, -1.285008, -1.268961, -1.121238, -0.514093, -0.526056, -0.564082, -0.549411]; simultaneous upper bounds [-1.097853, -1.079484, -1.098056, -0.960435, -0.441774, -0.453383, -0.478752, -0.479185]; maximum= | supported |
| D1 | 1 | decision | The all-cross-position model did not clear a held-out prediction-gain threshold, but block-bootstrap conditional coefficient tests support a harmonic nearest-neighbor force plus own restoring force and drag. Use a compact linear continuous-time derivative model, with exactly kinematic position updat | inconclusive |
| H5 | 2 | hypothesis | Other particles' current velocities provide useful additional prediction of acceleration beyond all current positions and the target's own velocity. · predicts: In leave-one-recording-out evaluation, adding the other three velocities yields pooled held-out acceleration R² gain greater than 0.002 ove | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: baseline_SSE=770168.1701; augmented_SSE=770505.2289; centered_SST=824056.0526; held-out gain_R2=-0.0004090 | refuted |
| H6 | 2 | hypothesis | A parsimonious nearest-neighbor acceleration model predicts held-out runs better than the all-position linear acceleration model, because weak remote-position coefficients are mostly estimation noise. · predicts: Leave-one-recording-out pooled acceleration R² for nearest-neighbor-only features excee | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: nearest-neighbor SSE=769789.3277; all-position SSE=770168.1701; centered SST=824056.0526; held-out gain_R2=0.00045973 | refuted |
| H7 | 2 | hypothesis | Position one-step changes are predicted better by a state-dependent linear correction to the kinematic rule than by own velocity alone. · predicts: Leave-one-recording-out pooled position-change R² improves by more than 0.001 when current positions and velocities are allowed to add a linear correcti | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: kinematic_SSE=1.13503809; corrected_SSE=1.08077295; centered_SST=96.17587277; held-out gain_R2=0.00056423 | refuted |
| H8 | 2 | hypothesis | Mild ridge shrinkage of the all-position acceleration regression improves held-out prediction relative to ordinary least squares. · predicts: The best prespecified ridge setting from λ∈{0.1,1,10,100}, evaluated leave-one-recording-out, yields pooled acceleration R² gain greater than 0.001 versus OLS | inconclusive |
| T8 | 2 | test | tests H8 with `test_h8.py`: OLS_SSE=770168.1701; ridge gains R² by λ {0.1:0.00000022, 1:0.00000217, 10:0.00002150, 100:0.00019251}; best_gain_R2=0.00019251 | refuted |
| D2 | 2 | decision | Keep the all-position linear acceleration model with exact own-velocity kinematics. Whole-recording CV found neither a useful gain from adding non-target velocities, a practically meaningful advantage for the nearest-neighbor-only model, nor a useful ridge improvement; H3/H4 still support retaining  | inconclusive |

Sessions: [s01](20261204-141507-study-particles-structured-0.4-90403-c005-v04-luna-r1/s01.md) · [s02](20261204-141507-study-particles-structured-0.4-90403-c005-v04-luna-r1/s02.md)

## The agent's notes at the end

```
# Episode 2 summary

## Data and protocol
- Four-particle state order: x1..x4, v1..v4; independent recordings, dt=0.05 s. Prior report O1 remains the observation baseline; do not redo it.
- Episode 1 provided supported H1 (kinematic position changes), H3 (positive conditional nearest-neighbor position-to-acceleration coefficients), and H4 (negative self-position and self-velocity acceleration coefficients). H2 was a prediction screen and did not establish edge absence.
- Episode-2 experiments used leave-one-recording-out folds, never splitting rows across train/test. Scripts: test_h5.py through test_h8.py. These are prediction checks; their failures do not refute existence of causal effects.

## Additional results
- H5: other particles' velocities did not improve held-out acceleration prediction over all positions plus target's own velocity (gain R²=-0.000409; threshold >0.002 not met; refuted as a predictive usefulness claim).
- H6: nearest-neighbor-only model was marginally better than all-position model, but by only 0.000460 pooled acceleration R² (threshold >0.002 not met; refuted as a meaningful prediction gain claim). Keep weak remote effects uncertain rather than claiming they are absent.
- H7: state-dependent linear correction to Δx beyond 0.05v improved pooled position-change R² by 0.000564, below 0.001. This does not weaken the strong kinematic relationship.
- H8: best ridge choice among λ={0.1,1,10,100} improved held-out acceleration R² by 0.000193 over OLS, below 0.001. Grid selection was on the same three folds and subject to optimism.
- Kept the linear Euler model: xdot_i=v_i, linear restoring/coupling/drag acceleration; predictions remain near the VAR reference. Final submission #2 scored validation one-step change R²=0.5228, versus VAR(1) reference 0.5231 and prior submission 0.5228. No measured validation improvement.
- Training-only check: 1-step mean change R²=0.533; 10-step=0.535; push-stability test largest move 0.48 and 0.71 data ranges for 1 and 3 SD pushes. Equations contain 28 terms; graph lists all 56 non-self ordered pairs. Self-dynamics are present in equations; graph convention excludes same-variable self-loops.

## Interpretation and next ideas
- The causal picture remains a damped, locally coupled oscillator chain, but thermal noise limits one-step gains and the validation result is essentially unchanged from VAR.
- For a future run, use more independent runs if possible and test regularization or model selection on held-out recordings, not shuffled rows. Consider testing noise/autocorrelation structure or a second estimator of the already-supported local effects. Do not turn a failed prediction-gain screen into a causal absence claim.
```
