# Playbook: four-particle oscillator (x1..x4, v1..v4)

## Data handling
- The system is sampled at dt=0.05 s. Training has three independent 4000-row recordings; validation has two. Columns are `recording,t,x1,x2,x3,x4,v1,v2,v3,v4`.
- Check ranges/missing values and sampling interval first. No missing values were observed. Build all transitions within a recording; never form a difference across a recording boundary.
- There is high lag-one persistence (~0.985), so raw correlations alone are not causal evidence. Prefer acceleration targets and whole-recording holdouts.

## What worked
- Fit a pooled physical acceleration model across particles and recordings:
  `a_i = c0 + gamma*v_i + alpha*x_i + beta*x_i^3 + k*sum_{j adjacent to i}(x_j-x_i)`.
  The replicated full-train coefficients are approximately `[-0.0242, -0.5580, 3.9103, -3.9170, 0.3076]` for `[c0,gamma,alpha,beta,k]`. Coefficients are shared; edge particles have one neighbor and interior particles two.
- The graph is a nearest-neighbor chain in positions: each `x_i` drives its own `v_i` via linear and cubic onsite terms; adjacent `x_j` drive `v_i` through displacement coupling. Each `v_i` drives its own `x_i` and damps its own acceleration. Do not include non-neighbor couplings without stronger evidence.
- For one-step forecasting, use `v_next = v + dt*a`. For position use the empirically supported increment `x_next = x + dt*v + c*dt*(v_next-v)`, with `c` near 0.4 (the earlier submitted implementation used ~0.4009). This differs from conventional 0.5 acceleration integration but modestly helped recording holdouts.
- A successful submitted model scored validation one-step change R²=0.6225, above the VAR(1) reference 0.5231. Retain its physical structure and coefficients as a strong baseline.
- Evidence trail: H1 positive nearest-neighbor coupling, H2 onsite nonlinear restoring force, H3 position correction near 0.4, and H4 no useful distant coupling were supported in whole-recording tests. In episode 2, particle-specific coefficients were tested and refuted: their mean held-out acceleration R² gain was -0.00033318, negative in every fold (T5/H5).

## What did not work / cautions
- Broad unrestricted polynomial/sine/cross-term libraries produced unstable, collinear coefficients and did not improve held-out prediction.
- Distant position terms reduced whole-recording held-out fit; weak hidden effects cannot be ruled out, but they are not useful predictive edges on the available data.
- Particle-specific coefficients are more flexible but did worse in each of three held-out recordings. Stay pooled unless more independent runs show replicable heterogeneity.
- A lagged residual/thermal-noise correction gave essentially no held-out gain. Do not try to predict noise by adding autoregressive residual terms without new evidence.
- Acceleration is noisy and substantially less predictable than positions. Position predictions are easy from smooth kinematics; avoid over-interpreting their excellent score as strong evidence for acceleration details.
- Keep validation reserved for final scoring. Select terms and schemes with leave-one-recording-out validation on training recordings; with only three runs, report the limited independent-run uncertainty.

## Recommended next experiments
- Only with additional independent training recordings, preregister whole-recording comparisons of simple physical alternatives (integration rule or modest particle heterogeneity) with a practical improvement threshold.
- For any proposed graph edge, use conditional ablation/held-out gain and consider indirect effects through neighboring positions. Do not infer causality from lag correlation alone.
