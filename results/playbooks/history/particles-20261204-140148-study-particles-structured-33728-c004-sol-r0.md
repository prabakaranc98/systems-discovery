# Playbook: particles

## Strategy
- Read independent runs without mixing their boundaries, compute differences and report range, missingness, units, autocorrelation and lagged correlations before hypothesizing.
- Test nonlinear forces with regressions of one-step velocity changes against current positions, velocities, and low-degree polynomial powers. Use entire recordings held out for selection; strong temporal correlation makes random row splits unreliable.
- Compare nested force bases and restrict candidate cross-variable effects by physical locality. An all-to-all model can overfit weak couplings; inspect out-of-sample improvement of neighbor-only vs nonneighbor additions. Do not equate a weak univariate correlation with zero causal effect.
- Assess kinematic position updates separately: test whether including predicted change in velocity improves prediction; calibrate its coefficient from training, because discretization need not be trapezoidal.
- For validation scoring based on changes, use direct regression of one-step changes and evaluate change-R2, not state-R2. For equations, express fitted per-step force coefficients as derivatives divided by sampling interval, but be aware discrete numerical integration correction is not identical to the derivative equation.
- Keep every recorded test result's numbers exactly matching its script output, including rounding; approximate ranges can fail reproducibility checking. Prefer explicit independent-run tests and compare physical alternative models.

## Findings
- Positions have approximately cubic nonlinear onsite forces: held-out mean velocity-change R2 improves 0.208 vs linear onsite (H1); coefficient of cubic delta-v around -0.19. Onsite linear x term is positive (~0.16-0.19 per step), and velocity damping about -0.028 per step.
- Weak nearest-neighbor position couplings into accelerations: neighbor-only held-out gain 0.00620 in mean velocity-change R2, neighbor coefficients about +0.012 to +0.019 per step; additional nonneighbor positions worsen R2 by 0.00049 (H3). Blanket strong all-to-all coupling rejected: all-position cubic gain only 0.00486 < preregistered 0.02 (H2).
- Position increment approximately .05*v + .020*predicted-dv; adding a half-step velocity-change estimate improved held-out position-change R2 by 0.00242 (H4). The empirically fitted correction is ~.020 instead of .025.
- Higher powers x^5 and v^3 did not noticeably improve a single held-out training recording: gain 0.0000685 (test_higher.py; H5 NOT notebook-tested yet).
- Submitted per-particle cubic-plus-neighbor model scored validation change-R2 0.6224, compared with 0.5231 VAR baseline.

## Episode 2 update
Cubic double-well, viscous damping and linear nearest-neighbor springs strongly dominate the signal. Testing x^5, x^2*v, v^3 and cubic neighbor differences jointly gave mean grouped-run gain only 0.00070, not compelling. Full symmetry pooling helps by ~0.00048 R2 vs separate fits; 70%-pooled/30%-individual coefficient blending achieved validation R2 0.6225. Prefer physically sparse interpretation; small R2 gains are not evidence for additional causal graph edges. When scoring position changes, use observed training dx to regress against current velocity and the *predicted* delta-v, then implement this correction in predict. Avoid treating discrete time-step position correction as a direct cross-particle physical causal edge.
