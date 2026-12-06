## Strategy

- Begin with a standalone report script: per-recording lengths/time steps, units/ranges, missingness, level autocorrelation and lagged correlations. Never difference across recording boundaries.
- For slowly varying noisy state series, inspect both levels and changes. Test predictive edges by forecasting a target's one-step change from current states, condition on the target and other observed states, and compare a source-included model to a source-omitted model.
- Do not trust ordinary iid p-values on time series. Use within-recording HAC or block bootstrap and blocked/leave-recording-out predictive checks. Keep multiple testing in mind and pre-register a family-adjusted criterion.
- Predictive evidence is not direct causation. A model controlling the other measured states still cannot rule out hidden common causes. Label such results predictive and leave direct-edge uncertainty explicit unless the design has a credible way to address hidden confounding.
- Fit low-complexity dynamics first. Compare added polynomial terms on held-out recordings/blocks, and prefer a simpler model when gains are small. Do not tune against validation data; reserve it for final evaluation.
- Convert fitted one-step changes to derivative equations using the actual time step. Ensure `model.py` implements the same transition as `equations.json`.
- Run the training-only checker before submission; inspect multi-step rollout, push stability, equation term count, and graph coverage. A plausible one-step fit can still diverge.

## Findings

- This system was recorded at dt=0.1 with 3 training and 2 validation recordings, 2500 samples each; no missing data. Per-step changes were weakly correlated, despite strong autocorrelation in levels.
- Conditional predictive associations supported in episode 1: u2→u1 (H1, HAC p=1.8e-17, blocked CV SSE gain 1.39%), u3→u2 (H2, p=1.26e-25, gain 1.52%), u1→u2 (H3, p=6.13e-6, gain 0.21%), and u2→u3 (H4, p=0.00088, gain 0.08%). These are not established direct edges; unobserved common causes remain possible.
- A pooled linear change model scored 0.0198 one-step validation R², matching the supplied VAR(1) reference. It was selected for simplicity over marginal polynomial alternatives. Training-only checker reported 10-step rollout change R²=0.128 and stable 1/3 SD pushes (largest 0.15/0.21 data ranges in 10 steps).
- All six ordered pairs were retained in the submitted graph because absence of the two weak candidates was not established. The graph ranks candidates by predictive evidence, not proven direct causality. Submission #1 scored validation one-step R²=0.0198.

## Episode 2 update

- Replicated the four prior conditional predictive associations with leave-one-training-recording-out tests. Held-out R² increments: u2→u1 0.01345; u3→u2 0.01212; u1→u2 0.00737; u2→u3 0.00242. These remain predictive, not direct-causal results; no observational test here can exclude hidden common causes.
- Quadratic current-state features did not improve held-out prediction over linear: mean fold R² gain −0.00082. Retained the pooled linear Δstate fit as the parsimonious transition.
- Training check: rollout R² (change) 0.027 at 1 step, 0.128 at 10 steps; 1/3 SD pushes move at most 0.15/0.21 ranges over ten steps. Validation R² remained 0.0198, the same as episode 1 / linear VAR benchmark.
- Graph ranks four replicated predictive links above the two untested ordered pairs; all pairs are represented because no absences were tested. Do not call any edge directly identified.
