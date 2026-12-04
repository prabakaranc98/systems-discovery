## Strategy

- Never form differences or lagged rows across recording boundaries. Make a standalone data report first, including missingness, ranges/units, autocorrelation and lagged correlations.
- Broad correlation is screening, not an edge existence test. Register individual pair hypotheses before testing; explicitly label group claims as at-least-one vs every-member.
- Prefer held-out recordings and within-recording controls. For observational time series use conditional models and recording-cluster uncertainty where feasible; account for multiplicity across all screened/tested pairs. Report conditional associations, not identified causal effects, unless there is a defensible intervention/identification design.
- Nonsignificance is not evidence of absence. Omit graph pairs only after adequate pre-registered absence tests; otherwise include and rank them provisionally.
- For model work, predict changes and compare against persistence/VAR. Build an early simple candidate and use rollout plus 1/3 SD push checks before tuning. A one-step score or fitted term does not validate causal edges. Recheck after material revisions.
- Keep explicit pair-status ledger, selection/confirmation boundaries, alternatives and model-check failures in notes. If mandatory summaries expose validation data before candidate selection, disclose the leakage and weaken claims of blind confirmation.

## Findings

- EV telemetry has 242 training recordings and 81 validation recordings; preserve recording boundaries. At 1 Hz, all variables are strongly autocorrelated.
- Conditional one-step change tests used all seven states, recording fixed effects and recording-cluster SE, with six-pair Bonferroni threshold p<.00833. current_a -> voltage_v met the criterion (validation coefficient .02953158732; SE .001727021466; t=17.099722; p=1.920020234e-28). It is conditional predictive-effect evidence, **not identified causal evidence**. Validation raw correlations were already inspected before preregistration, so confirmation was not fully blind.
- Five other tested directions remain inconclusive, not absent: current_a -> soc_pct (p=.01267760552), speed_kmh -> current_a (.0550271886), oat_c -> heater_w (.1578543878), heater_w -> current_a (.2697983398), ac_w -> current_a (.6337496518). No absence-supported pairs and no identified causal effects.
- The other 36 non-self pairs were not individually tested. Strong raw correlations include voltage_v<->soc_pct (~.819 train lagged each way) and oat_c<->heater_w (~-.580); these remain unresolved associations.
- Pooled linear OLS change-on-state candidate had training mean one-step R² .09625. Check: training rollout change R² .100 at one step/.124 at ten, 1/3 SD 10-step push largest moves .41/.63 data ranges, 56 equation terms, 42/42 graph pair coverage. This is predictive/stability evidence only. Submission #1 scored validation R²=.0971, equal to VAR reference .0971.
- Next episode: inspect/test unresolved voltage/SOC competing directions and an HVAC branch before model tuning; validation is already descriptively exposed. Keep full pair ledger and avoid interpreting fitted coefficients as causal mechanisms.

## Strategy
- Preserve the data report as the starting point when carrying a study forward; never recreate transitions across recording IDs. Make scripts deterministic, standalone, and print all reported values immediately before recording tests.
- Separate three things in language and in graph status: prediction, conditional association under stated controls, and identified causation. Fixed effects, measured covariate adjustment, and cluster-robust inference are useful but do not rule out latent common causes, feedback, measurement coupling, serial dependence or model misspecification.
- Broad lag correlations are screening only. Register specific edges before testing; declare group claims as at-least-one or every-member. Control multiplicity across the full pair family. A p-value failure to cross threshold is inconclusive, never an absence test unless an adequately powered equivalence design and margin were preregistered.
- Reserve entire recordings before confirmation where possible. If a candidate is motivated by inspected correlations, describe the selection boundary honestly; a drive-level split within training can validate within-study stability but is not independent replication. For a rival direction, test the corresponding target equations separately and avoid claiming causal orientation from association asymmetry.
- For cluster time series, recording fixed effects and recording-cluster sandwich uncertainty can address between-recording heterogeneity and within-recording dependence partly. They do not necessarily account for residual serial dependence or latent dynamics. Report cluster count as well as transition count.
- After each test, reconcile ledger and graph: retain all unresolved pairs, elevate only tested support appropriately, and do not let screening scores look like verified causal edges. Keep edge statuses and equation-component status distinct.
- Build an early candidate, run the truth-free consequence check, compare multi-step rollout and push stability to baselines, and simplify if unstable. A one-step R² tie is not validation of dynamics. Do not silently skip checks after model revisions; if budget prevents a check, explicitly label consequences unverified. Leave a final action for updating notes/playbook before episode close.

## Findings
- No system-specific findings in this section; record those only in notes.md so the strategy can be reused without carrying over this system's graph.
