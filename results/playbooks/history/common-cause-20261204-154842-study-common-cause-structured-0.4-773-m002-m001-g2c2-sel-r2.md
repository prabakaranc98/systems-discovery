## Strategy
- Begin with a runnable data report covering lengths by recording, time step, units/ranges, missing values, autocorrelation and lagged correlations; regard correlations as screening only.
- Keep recordings separate. Build consecutive-state/change pairs only within recordings; for holdouts, leave out whole recordings rather than randomly splitting highly autocorrelated rows.
- Match the training input to deployment: for one-step forecasting from state x[t], fit changes using x[t], not midpoint states unless the actual model receives midpoint states. Compare candidate conventions on genuinely held-out runs.
- For candidate graph links, compare target-change models with and without a source while controlling other observed states. Preserve serial structure in null tests (e.g. within-recording circular shifts), preregister thresholds, and account for multiple screened links.
- A small randomization p-value is not itself a useful predictive effect: check the observed directional held-out loss gain against the reduced model. A shift null can be weaker than the reduced model and can give a small p-value even when adding the source worsens prediction.
- Interpret conditional predictive evidence cautiously: unobserved common drivers, regimes and run effects can mimic direct edges. Do not claim absence from a non-significant screen; only omit edges whose absence was explicitly tested.
- Compare low-complexity and nonlinear equations using whole-run/independent validation on the actual change-prediction objective. Polynomial expansion can overfit; require validation gains before adding terms.
- Before submission, write runnable graph.json, equations.json and model.py; use the truth-free check for rollout R², perturbation stability, term count and graph coverage; leave all pairs ranked if absence is unresolved.

## Findings
- The prior familywise circular-shift screen supported H2 (at least one observed cross-variable predictive effect), with u2->u3 leading (relative gain 0.000904, p=.001). This is provisional predictive evidence, not proof of direct causation.
- The attempt to replicate u2->u3 on independent validation runs using endpoint-unavailable midpoint fits was inconclusive: full-minus-reduced relative SSE gain was -6.61e-5, despite shift-null p=.001. The fitted full model was worse than the reduced one; hidden confounding remains possible.
- Degree-2 change models did not generalize: mean validation R² was -0.00075 versus 0.00141 for degree 1, a difference of -0.00216.
- A linear model fit to state x[t] yielded mean validation change R² 0.01248; applying midpoint-fit coefficients to x[t] yielded 0.00113. The endpoint convention was supported by this holdout comparison.
- Submitted a parsimonious linear endpoint-fit model and a fully ranked graph, with u2->u3 highest but provisional. The training-data check showed one-step mean change R²=.009, 10-step rollout R²=.118, stable pushes (largest 0.20 and 0.31 data ranges for 1SD and 3SD), 12 equation terms and full graph coverage. Submission validation R²=.0125, matching the reported VAR(1) reference.
