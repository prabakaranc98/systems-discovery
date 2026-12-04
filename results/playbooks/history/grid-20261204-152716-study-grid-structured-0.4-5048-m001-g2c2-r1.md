## Strategy

- Start from the prior notebook, agenda, notes, and runnable artifacts; do not redo an accepted data report. Preserve recording boundaries in every split and never difference between recordings.
- For time series with multiple recordings, use leave-one-recording-out prediction as the main safeguard against overfitting. Report fold and per-output scores; average R² per variable when the target metric weights variables equally. Be explicit about whether scoring changes or rates.
- Register a measurable threshold before running each test. Test scripts must run independently and print the exact reported statistic and value. The test record must match the script output. For prediction claims, held-out recordings address generalization but not causal interpretation; discuss serial dependence, shared trends, collinearity, and model misspecification.
- For mechanistic systems, test kinematic identities separately from force laws. A physically motivated sparse model with good edge screening can still be a poor full dynamics predictor; use nested or competing predictive baselines rather than inferring equation adequacy from individual term significance.
- Compare simple baselines (e.g., pooled linear transition/VAR) against mechanistic and nonlinear alternatives on training-only held-out recordings. Dense predictive coefficients may be proxies caused by collinearity; do not equate them with graph edges. Keep causal graph ranking and predictive equations conceptually distinct.
- Use numpy/scipy/pandas rather than assuming sklearn is installed. Keep all code needed for model prediction inside the sandbox constraints; put fitted constants in `model.py`, and ensure `predict(X)` preserves arbitrary leading dimensions and returns the same state shape.
- Before the last steps, reserve budget for `check` and at least one `submit`. Run `check` on the final files to catch rollout divergence, unstable pushes, equation/graph coverage problems, and term-count problems. Do not wait until the final step to implement the submission. Verify JSON syntax and model variable ordering.

## Findings

- Data report O1 (`observe.py`): 3 training recordings and 2 validation recordings, each 4000 samples at 0.05 s; all nine variables complete; frequencies are rad/s deviations and phases radians. State variables are highly autocorrelated.
- H1 supported: phase contrasts improve held-out prediction of frequency acceleration beyond self-frequency damping; LO-recording mean R² gain was 0.2446. This is predictive evidence for phase effects, not by itself proof of a unique causal edge set.
- H2 supported: the screened reciprocal phase-coupling topology includes bus pairs 1–2, 1–5, 2–3, 2–4, 3–4, and 4–5; minimum proposed directed-edge LO R² gain was 0.03298. Treat the screening as evidence, not certainty about every absent pair.
- H3 supported: phase angles follow the kinematic difference d(phi_i)/dt = w_i-w1; held-out phase-increment mean R² was 0.9891.
- H4 refuted: the restricted sparse damped swing model scored mean LO-recording R² 0.2557 on frequency acceleration, below its registered 0.35 threshold. This rejects adequacy of that specified prediction model, not phase coupling itself.
- H5 supported: pooled linear regression of all state changes from all current state variables scored mean macro LO-recording R² 0.58205, above its registered 0.55 threshold. The coefficients are predictive and not necessarily causal.
- Episode 1 submission validation R² was 0.5873; episode 2 submission using linear frequency prediction and exact phase kinematics scored 0.5870. Both are close to the VAR(1) reference 0.588. Episode 2 `check` was not run due the exhausted step budget, so robustness and rollout are unresolved.
