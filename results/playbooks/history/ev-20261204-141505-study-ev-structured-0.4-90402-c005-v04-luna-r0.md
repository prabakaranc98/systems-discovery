## Strategy

- Start from the inherited notebook/data report; never repeat observation when O1 exists. Preserve recording boundaries for all lag construction, splits, and scoring.
- For high-rate telemetry with long drives, split by recording (never random rows). Fit on one group fold and compare per-drive results on unseen recordings; paired t-tests over drives give a more honest uncertainty estimate than treating seconds as independent.
- Pre-register test statistic, direction, threshold, and a holdout scheme before running tests. In alternatives, distinguish predictive evidence from causal inference; observed-state controls do not eliminate latent confounding.
- For prediction, compare standardized delta-state models against persistence with per-variable normalization/equal variable weighting. Report per-target scores because a good aggregate can mask no signal for some variables. Compare regularized and unregularized models on held-out drive folds; don't infer best settings from validation feedback alone.
- A separate drive fold is useful for replication. Fitting nested models (full versus one predictor removed) on training drives and evaluating heldout per-drive MSE can screen conditional predictive edges; OLS nested models may overfit, so replicate and use caution.
- The `check` tool is worthwhile before submit: one-step fit is not enough; inspect rollout and push stability. Keep equations.json consistent with model.py. Graph should contain every ordered pair (including self-pairs); leave untested pairs neutral and omit none unless absence was tested.
- If the episode has a hard step limit, reserve enough time for build, check, submit, and then notes/playbook. A promising local candidate is not an evaluated submission.

## Findings

- H4: standardized ridge one-step change prediction with persistence on two targets beat persistence on a grouped 49-drive holdout: equal-variable relative MSE gain .0683, p=5.48e-22. Signal was concentrated in speed, current and voltage; other target gains were near zero.
- H1/H6: speed-change inertia predicts the next speed change; on an independent 49-drive fold the previous-change slope was .742 and per-drive MSE reduction was significant (p=4.56e-24). This predictive dependence does not show a structural cause.
- H2/H5: current predicts subsequent voltage change after controlling remaining recorded state levels; independent 49-drive replication gave current coefficient .646 per SD and heldout MSE improvement p=3.83e-8. This remains observational, and current can proxy for latent loads/operating state.
- H3: evidence for current→SOC was inconclusive (p=.108), not evidence of no edge.
- First submitted ridge model validation score was .0547 average one-step change R², below the given VAR reference .0971. Full OLS beat the ridge baseline on an independent training-drive fold (relative normalized MSE gain .0437, p=1.37e-9), but this OLS candidate was only built locally and not checked/submitted. The current graph's only tested high-confidence rankings are speed self-dependence and current→voltage; untested edges should not be labeled absent.
