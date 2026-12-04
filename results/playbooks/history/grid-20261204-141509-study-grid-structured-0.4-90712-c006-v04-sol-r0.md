# Power-network discovery playbook

## Strategy

- Inspect recording boundaries, sample interval, missingness, value ranges and lag correlations first (report.py); do not difference across recordings. Raw lag correlations on smooth states are strongly confounded by shared trajectories.
- Test physical kinematics before fitting flexible predictors. Compare changes (not levels), separately on an independent recording; a fixed physics law avoids overfitting.
- Screen dynamics by fitting each target's own state, intercept and four candidate incident sine differences. Verify selected links by independently estimating coefficients on a different recording, controlling for other candidate links. Ordinary t-tests may be anti-conservative with serially correlated noise; independent recordings and very large t values help, but do not establish a physical intervention.
- Use a sparse physical model with held-out recording scoring, and integrate kinematic states by the midpoint/trapezoidal rule using predicted next states; an explicit Euler kinematic update was less accurate. For stochastic frequencies evaluate R² of changes, not apparently excellent R² of smooth levels.
- Check multistep rollout and stability under SD pushes; predicting one step alone is insufficient. Rank untested graph pairs as low-confidence, not absent. Do not treat an insignificant coefficient as proof of no edge.
- Future work: compare second-order integration of dynamic states and calibration of kinematics on a held-out training recording; formally test absent links, especially isolated weak unreciprocated coefficients, with equivalence testing or controls for discretization and shared noise. Test symmetric/shared coupling and common damping if warranted. Do not tune against validation feedback.

## Findings

- Data: 3 training recordings of 4000 samples, time step 0.05 s, no missing values (report.py; O1).
- Relative phase derivatives obey dphi_i/dt=wi-w1 (i=2..5): parameter-free held-out phase-change R² 0.98823 (kin.py; H1/T1).
- Frequency equations fit swing dynamics with constant drive, own damping and restoring sin(phi_i-phi_j), where phi1=0. Six inferred bus links are 1-2, 1-5, 2-3, 2-4, 3-4, 4-5. All 12 incident coefficients are negative on independent recording; maximum one-sided p=4.85e-26 (incident.py, links.py; H2/T2). In whole-training fit, individual coupling coefficients range approximately -1.87 to -2.07; damping is about -0.5; fitted drive is approximately [1.45,-0.47,-0.50,0.99,-1.54] (build.py).
- A sparse swing model with trapezoidal phase update achieved mean R² of changes 0.56775 on held-out training recording (physics.py; H3/T3), validation 0.5883 (submission #1), compared with reference VAR(1) 0.5880. The training-only stability check gave 10-step rollout change R² 0.860 and stable 3-SD pushes.
- Files graph.json, equations.json, model.py submitted. Graph contains all 72 ordered cross-variable pairs, ranked, because formal absence testing was not performed. See lab.jsonl for the testing protocol.

## Episode 2 addendum

- The held-out third recording shows that adding cross-bus frequency predictors to each frequency equation reduces change-R² from .56775374 to .56753569 (H4/T4). This does not prove those edges absent; retain low-confidence ranked entries.
- Calibrating the phase step with relative frequency plus predicted relative frequency increment gives coefficients approximately 0.05 and 0.020–0.021, rather than 0.05 and fixed midpoint 0.025; holdout R² .56781541 (H5/T5). This is a small predictive gain, not a strong mechanistic distinction.
- Evaluating sine coupling at an approximately mid-step phase, phi_i-phi_j + .025(w_i-w_j), gives held-out R² .56782398 with calibrated phase integration (H6/T6); fitted discrete damping adjusts from approximately -.5 to -.4 as expected from midpoint discretization. Keep equations.json as instantaneous continuous equations, model.py as discrete-time approximation.
- Episode 2 submission validation change-R² .5884; training 10-step rollout R² .860 and stable 3-SD pushes. Neither tiny improvement merits claiming new directed bus edges. Prefer conservative interpretation and validate across recording splits before inferring additional mechanisms.
