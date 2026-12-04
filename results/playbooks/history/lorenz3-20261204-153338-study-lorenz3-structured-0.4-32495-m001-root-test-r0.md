## Strategy
- Start with an executable observation script: lengths, per-recording ranges, units, missingness, state/change autocorrelation, and aligned lag correlations. Keep recordings separate at boundaries.
- Strong autocorrelation means raw lagged correlations are not causal evidence. For smooth dynamics with noisy samples, try a short Savitzky-Golay local polynomial (e.g. 9-point cubic) for states and derivatives, and regress a controlled sparse quadratic library.
- For uncertainty with serially dependent data, resample contiguous blocks within recording, preserving feature/derivative alignment. Pre-register signed confidence-bound tests for existence; don't interpret a nonsignificant result as evidence of absence. If graph omissions matter, use equivalence bounds or a robust held-out absence test.
- Test candidate equations on a whole held-out recording, with no parameter fitting on that recording. For ODEs, compare correct-step RK4 predictions against change targets; train R2 alone is inadequate. A compact mechanistic model can generalize better than a full polynomial fit.
- Run `check` before submitting: inspect one- and multi-step rollouts, pushed-state stability, term count, and graph coverage. Chaotic dynamics can make long-horizon trajectories diverge even when one-step accuracy is high. Graph coverage counts directed cross-variable pairs; avoid self-links unless explicitly required.
- Keep an eye on the episode meter: leave enough steps for `check` and `submit`; episode 1 ran out of steps before submission.

## Findings
- The evidence favors Lorenz dynamics: the canonical vector field is dz1/dt=10(z2-z1), dz2/dt=z1(28-z3)-z2, dz3/dt=z1*z2-(8/3)z3. A fixed-parameter RK4 step at dt=.02 scored minimum per-variable change R2 .99389 across training recordings; a quadratic block-bootstrap model gave positive signed 95% coefficient bounds for the core cross-interactions (minimum bound 1.0102).
- Likely directed cross-links are z2→z1, z1→z2, z3→z2, z1→z3, z2→z3. z3→z1 remains unresolved and should be retained at low confidence unless its absence is formally tested.
- `check` on the candidate model reported mean one-step change R2 .996 and 10-step .999; 3-SD pushes produced movement up to 1.31 times a data range.

## Episode 2 update
- A positive held-out predictive contribution from a candidate source is not enough to call a direct causal edge: when variables lie on a constrained attractor, a proxy can improve forecasts even if absent from the vector field. Keep causal confidence below directly supported links unless an identification test distinguishes these explanations.
- Preserve predictions and equations that generalize to validation; the canonical Lorenz RK4 achieved validation one-step change R² .9963 vs VAR(1) .4849. Still report truth-free rollout/push checks and do not infer causal graph correctness from predictive validation score.
