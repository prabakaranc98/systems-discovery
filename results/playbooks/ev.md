## Strategy

- For recordings-as-independent-units, report lengths, units/ranges, missingness, autocorrelation and lag correlations first. Form differences only within each recording; never cross recording boundaries.
- Preregister an explicit statistic and decision threshold before testing. Separate prediction tests (OOF R² gain) from existence/causal tests; predictive gains alone do not prove causal direction. For existence, use error-controlled p-values, confidence bounds, or e-values.
- Group folds by recording and keep all rows from a drive in one fold. Nested recording-grouped CV is preferable when tuning. State-level nonlinear models can beat linear VAR on telemetry but should be compared against a strong baseline using equal-weight per-target R² for an equal-weight score.
- Regularization and added polynomial degree are not automatically improvements: evaluate them on identical held-out groups and report per-target scores, as gains in dominant channels can hide losses in weak-signal targets. If selecting model class separately by target, acknowledge selection optimism and verify on untouched validation.
- A high one-step score can mask unstable dynamics. Run multi-step rollout and 1-/3-SD pushes before submission. Strong polynomial models may explode outside observed states; do not submit an unstable candidate without a principled bounded model and matching equations.
- Graph rank every pair: supported evidence highest, tested-but-subthreshold results lower, untested pairs in the middle; omit only pairs whose absence has actually been tested. Don't turn screening prediction into certain causality.
- Keep a stable baseline and use a second validation submission only when the candidate is materially better and passes stability checks. Ensure every test script prints exactly the recorded result values.

## Findings

- System data: electric-car 1-second telemetry; train 151,414 rows in 242 drives, validation 59,448 rows in 81 drives; no missing values (see O1 report).
- H1 supported: speed level/recent change improved grouped OOF Δcurrent R² by 0.01132 beyond current level/recent change. H2 supported: current history improved grouped OOF Δvoltage R² by 0.07380. Both are predictive associations, not intervention-identified causal links.
- H3 supported: quadratic state-only model improved grouped OOF mean per-variable R² by 0.02567 over linear (0.12107 vs 0.09541). Original quadratic submission scored validation R² 0.1186 vs VAR reference 0.097.
- H4 full quadratic ridge model refuted under the preregistered comparison: 0.10971 vs OLS 0.12107, gain −0.01137.
- H5 heater power added only +0.00157 grouped OOF Δcurrent R², below the 0.002 threshold. It does not establish the heater edge.
- H6 all-output cubic model scored 0.11923 vs quadratic 0.12107 (gain −0.00185), with heterogeneous per-target impact.
- H7 target-wise hybrid (cubic for speed/current/voltage; quadratic for other channels) scored 0.12983 vs 0.12107 in grouped OOF (+0.00875), but its rollout check catastrophically diverged (10-step R² −264). It was not submitted; quadratic reference was restored.
- Current evidence only supports prioritizing speed→current and current→voltage. Most ordered pairs remain untested; no complete causal graph has been established.
