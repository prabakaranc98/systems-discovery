# Playbook: four-particle system (dt = 0.05)

## Recommended strategy
- Treat each recording as an independent trajectory. Construct every state transition within its recording; never difference across recording boundaries. Use leave-one-recording-out checks, not random row splits.
- Use the compact shared acceleration model
  `a_i = c0 + gamma*v_i + alpha*x_i + beta*x_i^3 + k*sum_{j adjacent}(x_j-x_i)`.
  Fit pooled across particles and training recordings. The repeatedly estimated coefficients are approximately `[-0.024, -0.558, 3.91, -3.917, 0.308]` for `[constant, own velocity, own position, own position cubed, adjacent displacement sum]`.
- Predict one step with `v_next=v+dt*a` and `x_next=x+dt*v+0.4*dt^2*a`. The position correction coefficient 0.4 is supported by prior recording-level fit (about 0.401); it modestly exceeds the 0.5 acceleration correction in held-out checks. Do not overstate the gain: position changes are already almost entirely kinematic.
- Graph: each velocity drives its own position; each velocity damps its own acceleration; own position has linear and cubic restoring-force contributions; only adjacent positions couple into each particle's acceleration. With open-chain boundaries, sum over available neighbors. The equivalent coefficient of own x in the expanded force is alpha-degree(i)*k.

## Evidence / what worked
- The shared pooled model replicated across whole-recording folds. Held-out acceleration R² was roughly 0.268–0.277; predicted position-change R² was about 0.988–0.992. Overall mean one-step change R² across the eight variables was about 0.631 in the latest training-only leave-one-recording-out check.
- Prior submitted model achieved validation mean one-step change R²=0.6225 (VAR(1) reference 0.523). The improvement is largely accurate position kinematics; velocity changes are much noisier.
- Coefficient signs are physically coherent: damping is negative, linear restoring force positive around the origin, cubic force negative at large displacement, and neighbor displacement coupling positive.

## What did not work / cautions
- Tested onsite x², relative-neighbor velocity, cubic neighbor displacement and their combination: none improved the shared model in whole-recording holdouts (candidate means about 0.6310–0.6311 vs baseline 0.63111).
- Per-particle coefficients also failed to improve: all-private coefficients mean 0.63095 and private damping mean 0.63102. Keep coefficients shared unless future independent runs show replicated heterogeneity.
- Earlier unrestricted libraries and acceleration residual autoregression did not generalize. Avoid broad feature searches on just three recordings.
- The thermal component of velocity changes is poorly predictable from current state, so do not expect large acceleration R² or add residual-memory terms absent new evidence.
- Do not tune to validation. Record-level folds are the available protection against temporal leakage and run-specific noise.

## Future experiments
With more independent trajectories, preregister whole-recording tests for a small number of physical alternatives (e.g. discretization correction or reproducible particle-specific force variation). Require consistent held-out gains and stable coefficients before changing this baseline.
