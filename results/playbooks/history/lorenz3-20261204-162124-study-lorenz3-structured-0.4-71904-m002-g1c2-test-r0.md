## Strategy

- Begin with a reproducible report of per-recording lengths, intervals, missingness, ranges, units, autocorrelation, and lagged state/change correlations. Keep recording boundaries intact.
- With several independent runs, use leave-one-recording-out evaluation rather than random row splits; the latter leaks highly autocorrelated neighboring observations and run-specific initial conditions.
- For continuous dynamics sampled at a small interval, fit/test the derivative or state change, and compare polynomial state libraries with the simplest plausible model. Finite-difference derivatives can be noisy; central differences/smoothing can help coefficient interpretation, but always evaluate next-state/change prediction on held-out complete recordings.
- Separate equation identification from numerical integration: compare explicit Euler and RK4 on the same held-out recordings. A fixed, parameter-free model that generalizes is strong evidence, but prediction success alone does not prove every edge.
- For graph claims, pre-register tests with error control for existence; use block/dependence-aware uncertainty or controlled held-out ablations rather than treating each time point as independent. Do not omit an edge unless its absence was tested. Rank untested pairs below tested supported edges.
- Use `check` to inspect rollout, perturbation response, term count, and graph coverage. Make a targeted revision if a consequence fails, then check again. Do not force bounded/stable behavior on a system that may be chaotic; push responses beyond the observed range are not automatically a model defect.
- Submit only scripts that run standalone and report the exact registered statistic; record numbers printed by the script. Reserve one episode step for submission and update notes/playbook at episode end.

## Findings

- This system is the canonical Lorenz flow in the recorded coordinates: z1'=10(z2-z1), z2'=28z1-z1*z3-z2, z3'=z1*z2-(8/3)z3. The fixed equations gave 0.98186 mean leave-one-recording-out change R² with Euler (H2); RK4 improved this to 0.99626 (H3). A degree-2 polynomial regression also generalized across complete recordings, mean R² 0.99468 (H1).
- Submitted model validation one-step R² was 0.9963. Its graph lists all nine ordered pairs; z3→z1 is retained at low confidence since absence was not tested.

## Episode 2 update

- When screening graph edges in sampled continuous dynamics, do not treat forward differences (Δx/dt) as instantaneous derivatives without accounting for finite-step curvature. An indirect path can create a substantial apparent state association over one step. Here forward-difference regression suggested z3 terms explained 59% of z1 derivative residual, while the fixed RK4 Lorenz transition absorbed the indirect finite-step effect; candidate z3 terms explained only 8.91e-5 of total z1-change sum of squares beyond that baseline.
- Use the graph checker’s stated ordered-pair inventory: this task counts six cross-variable pairs, not self-links. Preserve self terms in equations, but do not list them as cross-variable graph edges. After changing coverage, run check again.
- Fixed Lorenz equations with two RK4 half steps retained validation one-step change R² 0.9963. The graph leaves out z3→z1 only after an explicit finite-step-adjusted magnitude screen; do not overstate that screen as a significance-based proof of exact absence.
