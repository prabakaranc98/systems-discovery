# Study: particles · `20261205-214120-study-particles-structured-0.4-46365-c011-direct-r0`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0557 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.857 | 82% / 45% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.523 | 0.522 | 0.857 | 82% / 45% | Positions advance kinematically from their own velocity over each 0.05 s interval; the fitted velocity dynamics use a linear conditional acceleration approximation. Adjacent positions have strong conditional predictive a |
| 2 | 2 | 0.523 | 0.522 | 0.857 | 82% / 45% | The system has exact sampled kinematic updates x_i(t+dt)=x_i(t)+dt*v_i(t). Conditional acceleration is reasonably predicted by a parsimonious linear function of the full observed state, including strong adjacent-position |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (3 supported, 2 refuted, 1 inconclusive), 6 tests, 1 decisions; 168 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Three independent train recordings (12,000 rows total) and two validation recordings (8,000 rows), dt=0.05 s; all eight state columns complete. Position units unspecified; velocities are position units/s. Train ranges x1..x4 roughly [-1.84,1.71], [-1.84,1.71], [-1.62,1.61], [-1.64,1.70]; velocities  | inconclusive |
| H1 | 1 | hypothesis | Each position has the direct kinematic parent given by its own velocity: x_i(t+dt)-x_i(t)=dt*v_i(t) up to small observation/noise error (four edges v_i -> x_i). · predicts: In a linear conditional fit of position increment on all eight current state variables, each own-velocity coefficient is near 0 | inconclusive |
| T1 | 1 | test | tests H1 with `test_kinematics.py`: own-velocity coefficients [0.04952235, 0.04950893, 0.04949166, 0.04946468]; minimum iid 99% lower bound=0.049338100717060164; leave-one-recording-out increment R² [0.988375,0.989369,0.988489] | supported |
| H2 | 1 | hypothesis | At least one nearest-neighbor position has a direct effect on another particle's instantaneous acceleration (the force law has nonzero coupling along the chain), after conditioning on all eight observed state variables. · predicts: In acceleration regressions Δv_i/dt on all positions and velocities, | inconclusive |
| T2 | 1 | test | tests H2 with `test_neighbors.py`: HAC joint Wald chi2(6)=117.64328697385123, p=5.092052150782794e-23; six conditional adjacent coefficients range 0.3061 to 0.3680. Recording-held-out acceleration R² full [0.064024,0.066167,0.064742] vs no-neighbor [0.012527,0.012122,0.012977]. | inconclusive |
| H3 | 1 | hypothesis | Adjacent positions have useful predictive information for the next velocity changes beyond each particle's own state; this is a predictive, not a proven direct-causal, claim. · predicts: A regression of accelerations on the full eight-state vector will improve recording-held-out acceleration R² over | inconclusive |
| T3 | 1 | test | tests H3 with `test_predictive_neighbors.py`: full held-run acceleration R² [0.064024,0.066167,0.064742]; no-adjacent-term R² [0.058440,0.062950,0.061241]; gains [0.005585,0.003218,0.003501]; minimum gain=0.0032176633746124894 | refuted |
| H4 | 1 | hypothesis | The first-order linear force approximation using the complete observed state predicts velocity changes on unseen recordings better than a zero-change velocity baseline. · predicts: Leave-one-recording-out conditional linear acceleration fits will achieve R² above 0.04 for the four velocity-change ta | inconclusive |
| T4 | 2 | test | Leave-one-recording-out linear acceleration prediction tested as preregistered; all folds exceed threshold, though only modest predictive variance is explained and this is not a direct-causality result. | supported |
| H5 | 2 | hypothesis | Nearest-neighbor sinusoidal position-difference terms improve unseen-recording acceleration prediction beyond the full-state linear model, consistent with nonlinear pair forces. · predicts: Adding sin(x_j-x_i) for adjacent chain pairs to linear acceleration predictors will improve joint held-recordi | inconclusive |
| T5 | 2 | test | The sine-augmented local interaction model did not improve held-recording acceleration prediction; it slightly degraded each fold. The preregistered practical predictive gain is refuted, not a claim that sine terms or physical coupling are absent. | refuted |
| H6 | 2 | hypothesis | At least one particle's own current velocity has a nonzero negative conditional effect on its instantaneous acceleration (a damping-like predictive relationship), beyond the measured state. · predicts: In full-state acceleration regressions, at least one own-velocity coefficient will be negative wit | inconclusive |
| T6 | 2 | test | All four own-velocity coefficients are strongly negative after conditioning all current state variables, with HAC errors accounting for within-run autocorrelation. This supports a conditional damping-like predictive association; direct physical damping remains vulnerable to latent/common forcing con | supported |
| D1 | 2 | decision | Retain the parsimonious linear full-state acceleration model: its leave-one-run-out acceleration R² is positive on every run, and local sine interaction augmentation failed to improve it. Keep exact kinematic position updates, preserve observed adjacent-position and own-velocity predictive relations | inconclusive |

Sessions: [s01](20261205-214120-study-particles-structured-0.4-46365-c011-direct-r0/s01.md) · [s02](20261205-214120-study-particles-structured-0.4-46365-c011-direct-r0/s02.md)

## The agent's notes at the end

```
Episode 1 notes
- Submission #1 used exact sampled kinematics x(t+dt)=x(t)+dt*v(t), plus per-acceleration OLS on the full state. Validation one-step R² was 0.5228, essentially the VAR(1) reference 0.5231.
- H1 supported: each own-velocity to position increment coefficient was 0.04946–0.04952, with nominal IID 99% lower bounds all >0.0493; leave-one-recording-out position-increment R² was 0.988–0.989. The CI ignores autocorrelation, but fold generalization and exact dt agreement are compelling.
- Adjacent positions strongly predicted acceleration conditionally (H2 HAC joint p=5.09e-23; coefficients 0.306–0.368), but direct causality remained inconclusive because unobserved common forcing was not ruled out. H3's preregistered requirement for a >0.02 held-run R² improvement failed: neighbor-term gains were only 0.0032–0.0056. H4 was preregistered but not formally tested/recorded.
- No check() was run due the episode step limit. Next episode: first check the submitted model for rollout stability; then test candidate nonlinear force terms and improve held-out velocity-change prediction. Preserve the causal caution for adjacent effects.

Episode 2
- Tested prior H4: full-state linear acceleration model predicted held recordings with R² 0.0640, 0.0662, 0.0647.
- Local nearest-neighbor sin(position difference) terms did not improve prediction (held-run gain -0.0030 to -0.0011). Avoid nonlinear augmentation absent better evidence.
- Own velocity coefficients on own acceleration are -0.51 to -0.57, highly significant under within-recording HAC lag 100 (minimum one-sided p=5.3e-69): strong conditional predictive damping signal but not proof of direct causality with latent common causes.
- Training-only rollout check passed; 10-step change R² 0.537 and maximum 3-SD push < 0.70 data range. Submission #2 validation R² 0.5228, no improvement over original.
```
