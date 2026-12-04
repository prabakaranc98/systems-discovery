# Study: ev · `20261204-150035-study-ev-structured-0.4-87368-c009-gen3-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0527 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.979 | – | 0.093 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.097 | 0.093 | 0.979 | – | Telemetry exhibits high persistence. On a held-out set of training drives, current_a at time t conditionally predicts the next change in voltage_v beyond the other measured states (H2); this is predictive evidence only,  |
| 2 | 2 | 0.097 | 0.093 | 0.979 | – | In these recorded drives, current_a(t) has a robust conditional predictive association with the next change in voltage_v after controls for measured contemporaneous states, and this persists when prior measured states ar |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (2 supported, 2 inconclusive), 4 tests, 5 decisions; 169 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Native files absent; CSV numeric fields are complete, so no cleaning was applied. report.py pools only within-recording adjacent pairs; recording boundaries are never crossed. Exact stdout from immediately preceding `python report.py`:
FILE data/train.csv rows 151414 recordings 242 lengths min/media | inconclusive |
| O2 | 1 | observation | Correction to O1 transcription: the report.py console output (verified by immediately preceding run) has these two rows which were mistyped in O1: train soc_pct row is `[-0.026, -0.0146, 0.8188, 1.0, 0.0603, -0.0869, 0.0276]`; validation heater_w row is `[0.0213, -0.093, -0.17, -0.6016, 0.9995, -0.1 | inconclusive |
| D1 | 1 | decision | Episode 1 plan/table: (i) current_a(t) → soc_pct(t+1) conditional predictive association; preregistered physics-motivated confirmation on held-out training recordings; observational, not an intervention claim; unresolved rival: SOC measurement/management or shared battery state. (ii) current_a(t) →  | inconclusive |
| H1 | 1 | hypothesis | In held-out training drives, current_a at t has a conditional predictive association with the next one-second change in soc_pct beyond the other measured state variables at t. This is not an identified intervention effect. · predicts: A model adding current_a will reduce squared prediction error for | inconclusive |
| T1 | 1 | test | Recorded H1 test: training-only held-out recording analysis. Fit 121 drives / 81,439 transitions; confirm separate 121 drives / 69,733 transitions. Incremental held-out R²=0.0003666296; recording-cluster 95% CI [0.0000011145, 0.0007688921]. Registered statistic (lower bound) is 0.0000011145. Directi | inconclusive |
| H2 | 1 | hypothesis | Current_a(t) provides useful conditional prediction of Δvoltage_v(t)=voltage_v(t+1)-voltage_v(t) beyond the remaining measured state variables in held-out training drives; this is predictive association, not an intervention effect. · predicts: Out-of-sample normalized MSE gain exceeds 0.001, with cl | inconclusive |
| T2 | 1 | test | On held-out drives, adding current_a improves prediction of Δvoltage substantially: incremental R² 0.1571662; cluster-bootstrap 95% CI [0.1273517, 0.1909037]. Registered lower-bound statistic 0.1273517 > 0.001, so H2 supported as a conditional predictive association. | supported |
| H3 | 2 | hypothesis | Adding speed_kmh(t) to a linear predictor of Δcurrent_a(t), controlling for current_a, voltage_v, soc_pct, oat_c, heater_w, and ac_w at t, improves held-out prediction by a meaningful amount. · predicts: The recording-cluster bootstrap 95% lower bound for incremental held-out R² exceeds 0.001. | inconclusive |
| T3 | 2 | test | The held-out recording incremental R² was 0.0010739084; cluster-bootstrap 95% CI [0.0006726853, 0.0015085179]. Registered lower-bound statistic 0.0006726853 does not exceed 0.001, so H3 is inconclusive (usefulness at the prespecified bound not established; not evidence of absence). | inconclusive |
| D2 | 2 | decision | H3 is inconclusive: its effect estimate is small and its interval straddles the usefulness cutoff; do not present speed→current as a supported edge or absence. Prioritize the unresolved dynamical-model diagnostic from episode 1. Keep H2 framed strictly as conditional prediction, and provisionally ra | inconclusive |
| D3 | 2 | decision | The training-only candidate check is reassuring: rollout change R² 0.100 at 1 step and 0.124 at 10 steps; 1-SD and 3-SD pushes move at most 0.41 and 0.63 data-range over 10 steps. The largest remaining caveat is interpretability, not instability: 56 linear terms are pooled observational coefficients | supported |
| H4 | 2 | hypothesis | Adding current_a(t) to a linear model controlling for all seven contemporaneous states and all seven states at t-1 improves prediction of Δvoltage_v(t) on confirmation drives. · predicts: The recording-cluster bootstrap 95% lower bound for incremental held-out R² exceeds 0.001. · refines H2 | inconclusive |
| T4 | 2 | test | With 13 baseline predictors (six contemporaneous states excluding current_a(t), plus seven lagged states), adding current_a(t) yields held-out incremental R² 0.03504537; recording-cluster bootstrap CI [0.02955440, 0.04093642]. Lower bound exceeds the registered 0.001 threshold; H4 supported as robus | supported |
| D4 | 2 | decision | Submit the checked pooled linear-increment model without validation-driven tuning. Submission #2 validation one-step R²=0.0971, matching the VAR(1) reference; this is not confirmation of edge causality. Cite only H2 and H4 for the robust predictive current_a–voltage_v claim. Keep speed_kmh→current_a | supported |
| D5 | 2 | decision | Clarify H4's tested estimand: although the hypothesis claim sentence said 'all seven contemporaneous states,' test_h4.py correctly excluded current_a(t) from the baseline because that is the variable being added, while controlling for the other six contemporaneous states and all seven states at t-1. | supported |

Sessions: [s01](20261204-150035-study-ev-structured-0.4-87368-c009-gen3-r0/s01.md) · [s02](20261204-150035-study-ev-structured-0.4-87368-c009-gen3-r0/s02.md)

## The agent's notes at the end

```
her than restart. First investigate an unresolved rival/unexamined class: whether the strong H2 current–voltage prediction is robust to within-drive dependence/lag controls, or explore the untested `speed_kmh → current_a` branch, with recording-held-out confirmation and controls. Distinguish conditional prediction from causality.
2. Reserve selection and confirmation drives before testing; correct for screening/multiplicity. A failed usefulness margin is not absence.
3. Build an early parsimonious candidate and run `check`; inspect rollout and 1/3-SD pushes, then targeted revision/recheck if unstable. Document failures.
4. Audit graph: keep predictive H2 separate from causal edge evidence, retain untested pairs provisionally, and only omit pairs after adequately precise absence testing. Improve beyond persistence/VAR without validation tuning.

# Episode 2 update

## New evidence and decisions
- H3 `speed_kmh(t)` → useful conditional prediction of `Δcurrent_a`: inconclusive. `test_h3.py`, seed-412 recording split, 121 fit / 121 confirm drives, incremental R² 0.001074; cluster bootstrap CI [0.000673, 0.001509]. Lower bound missed 0.001. This does not establish absence and is not causal evidence.
- H4 robustness refinement of H2: adding contemporaneous `current_a(t)` to controls (other six contemporaneous state variables plus all seven variables at t−1) predicts `Δvoltage_v`; `test_h4.py`, incremental R² 0.03505, recording-cluster CI [0.02955, 0.04094]. Supported as a sensitivity result, but reused the H2 split and is not an independent replication. The hypothesis's claim sentence imprecisely said all seven contemporaneous states; the actual tested baseline correctly excludes `current_a(t)` (the added predictor). Do not overstate.
- H2 and H4 jointly support a robust **conditional predictive association** current_a→next voltage change, not an identified causal edge. Unmeasured battery state, temperature/resistance, filtering, and driving context remain rivals.

## Candidate model diagnostic and submission
- Ran `check`: training rollout change R² 0.100 (one step), 0.124 (10 steps); largest 10-step move 0.41 data range for 1-SD pushes and 0.63 range for 3-SD pushes; 56 equation terms; graph covers 42/42 directed pairs. No targeted repair seemed justified. This is not intervention truth.
- Submitted the existing pooled linear-increment model as submission #2: validation one-step R² 0.0971, equal to VAR(1) reference. No validation tuning or causal inference from this score.
- Graph retains all directed pairs (no tested absences), with current_a→voltage_v highest on supported predictive evidence. All other scores are provisional rankings, not causal probabilities. Equations are predictive fitted terms only.
- Episode 2 record order: H3 inconclusive; H4 supported but a control-sensitivity on reused drives; training checks passed numerical stability; final model submitted. No causal edges identified; speed→current and H1 soc prediction remain unresolved.
```
