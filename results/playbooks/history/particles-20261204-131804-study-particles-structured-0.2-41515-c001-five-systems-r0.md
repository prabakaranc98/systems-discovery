# Playbook: four-particle physical system

## System and validated strategy
There are four positions `x1..x4` and velocities `v1..v4`, sampled at `dt=0.05`. Treat runs as independent; never form a difference across recording boundaries. Fit acceleration using within-recording transitions, pooled over particles and recordings:

`a_i = c0 + gamma*v_i + alpha*x_i + beta*x_i^3 + k*sum_{j: |j-i|=1}(x_j-x_i)`.

Use the endpoint/interior neighbor count naturally (one neighbor at either end, two for the middle particles). The inferred graph is a chain of adjacent positions driving acceleration, each position driving its own acceleration, each velocity damping its own acceleration, and each velocity driving its own position.

Episode 1 all-training coefficients were `c0=-0.02415`, `gamma=-0.55804`, `alpha=3.91034`, `beta=-3.91696`, `k=0.30757`. Under leave-one-recording-out fitting, coefficients were stable: gamma `-0.550..-0.573`, alpha `3.84..3.96`, beta `-3.87..-3.95`, k `0.304..0.314`; acceleration R² was `0.268..0.277`.

For one-step expected prediction, calculate `a` from the current state, then use `v_next=v+dt*a` and `x_next=x+dt*v+0.5*dt^2*a`. Midpoint velocity is strongly supported by position transitions (R² about 0.996 when actual next velocity is available); half-acceleration is the corresponding forecast using only current state. Recording-level held-out mean one-step change R² was `0.631`; validation score was `0.6224`, better than VAR(1) `0.5231`.

## What worked
- Pool all particles and training runs for one compact, shared physical acceleration law.
- Tune/check only by holding out entire recordings. This yielded stable coefficient signs and magnitudes.
- Use the position/velocity state relation and the half-acceleration update for forecasts.
- Include only nearest-neighbor position coupling. Position scores were about 0.99; velocity scores about 0.25–0.29.

## What did not work / cautions
- An expanded acceleration library adding distant positions, other velocities, `x_i^2`, and `x_i*v_i` did not improve any held-out recording; its added coefficients were small/unstable.
- Do not use per-target unconstrained coefficients without clear replicated evidence; pooling is more stable.
- Thermal acceleration variation limits one-step velocity prediction. Avoid overfitting this noise with a large library.
- Do not difference across runs or tune against validation. Validation has already been used for the submitted model.

## Next run
Reproduce the shared fit and recording-level CV first. If seeking gains, inspect training residuals and test a few physically motivated discrete-time or residual-dependence alternatives using whole-recording holdouts. Keep the compact model unless an alternative gives a consistent training holdout gain; preserve validation for final scoring.
