# Playbook: particles

## What worked
- Treat recordings as independent: build all differences/transitions within a recording; never cross a recording boundary.
- For four positions and velocities at dt=0.05, estimate acceleration from `Δv/dt` and fit a shared physical form across particles and recordings:
  `a_i = c0 + gamma*v_i + alpha*x_i + beta*x_i^3 + k*sum_near(x_j-x_i)`.
- Use leave-one-recording-out checks for both coefficients and predictive performance. In this run the shared coefficients were stable near `[-0.02, -0.56, 3.9, -3.9, 0.31]`. Acceleration validation/held-out R² was around 0.27.
- For the discrete one-step forecast use `v_next=v+dt*a` and `x_next=x+dt*v+0.5*dt^2*a`. The half-acceleration position update slightly beat Euler; validation mean one-step R² was 0.6224, versus the provided VAR(1) reference 0.523.
- Graph: each velocity drives its own position; each velocity damps its own acceleration; each position has an onsite cubic restoring force; positions couple only along the nearest-neighbor chain.

## What did not work / cautions
- A broad unrestricted library (many linear, cubic, sine, and cross terms) gives collinearity and unstable/nonphysical individual coefficients without improving held-out scores.
- Adding distant-position or cross-velocity terms did not help; do not include them absent replicated evidence.
- Per-target free coefficients are less stable than pooled shared physics; boundaries naturally have one neighbor and interior particles two.
- Position forecasts are easy (R² ~0.99), but velocity forecast R² is only ~0.23–0.29 because thermal acceleration variation is noisy. Avoid overfitting it.
- Do not difference across runs or choose terms by validation performance. Tune/model-check with held-out recordings; reserve validation for final scoring.

See episode-2 lab entries H3/T3/T4 for evidence and `notes.md` for the fitted coefficients and next-step suggestion.
