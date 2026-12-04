# Study: chain3 · `20261204-151344-study-chain3-structured-0.4-42353-m001-gen-1-sel-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0568 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 27% | 0.169 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.165 |
| SINDy (equations, model) | – | 100% / 14% | 0.168 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.246 | 0.169 | 1.000 | 100% / 27% | The best-supported account is that current observed states of s2 conditionally associate with changes in s1 and s3, and current s1 and s3 associate with changes in s2, in quadratic response-surface analyses. These are pr |
| 2 | 2 | 0.246 | 0.169 | 1.000 | 100% / 27% | Current-state quadratic response-surface analyses find conditional associations s2→s1, s1→s2, s3→s2, and s2→s3; each replicated in untouched validation recordings under the same observed-state controls (H10). These are c |

## Discovery trace (lab notebook)

1 observations, 10 hypotheses (1 open, 6 supported, 1 refuted, 2 inconclusive), 9 tests, 4 decisions; 197 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train: 3 independent recordings ×2500 samples, validation 2×2500, dt=0.1 time units, s1-s3 dimensionless, all positive in description; no missing values. Train ranges s1 1.06984–3.76316, s2 0.0762755–2.40953, s3 0.658411–2.68492; validation broader, s1 0.0792–5.0334, s2 0.001–3.861, s3 0.001–2.6897. | inconclusive |
| H1 | 1 | hypothesis | At least one ordered cross-variable pair has a nonzero direct conditional association with next-step change after conditioning on the current values of all three variables, within a quadratic response surface. · predicts: The minimum of six driver-block HAC Wald p-values is below 0.00833. | inconclusive |
| H2 | 1 | hypothesis | At least one ordered cross-variable pair has a nonzero direct conditional association with next-step change after conditioning on all three current states, in a full quadratic response surface. · predicts: The minimum of the six raw HAC Wald p-values is below 0.00833. · refines H1 | inconclusive |
| T1 | 1 | test | tests H2 with `quadratic_edges.py`: Minimum raw p=0 (underflow); six p-values: s2→s1 0, s3→s1 0.08484, s1→s2 2.256e-256, s3→s2 1.144e-123, s1→s3 0.05952, s2→s3 2.735e-120. Bonferroni cutoff 0.00833. | supported |
| H3 | 1 | hypothesis | s2 has a nonzero conditional polynomial association with Δs1 given current s1,s2,s3. · predicts: Its 4-df HAC joint p-value is below 0.00833 after six-pair Bonferroni control. · refines H2 | inconclusive |
| H4 | 1 | hypothesis | s1 has a nonzero conditional polynomial association with Δs2 given current s1,s2,s3. · predicts: Its 4-df HAC joint p-value is below 0.00833 after six-pair Bonferroni control. · refines H2 | inconclusive |
| H5 | 1 | hypothesis | s3 has a nonzero conditional polynomial association with Δs2 given current s1,s2,s3. · predicts: Its 4-df HAC joint p-value is below 0.00833 after six-pair Bonferroni control. · refines H2 | inconclusive |
| H6 | 1 | hypothesis | s2 has a nonzero conditional polynomial association with Δs3 given current s1,s2,s3. · predicts: Its 4-df HAC joint p-value is below 0.00833 after six-pair Bonferroni control. · refines H2 | inconclusive |
| T2 | 1 | test | tests H3 with `quadratic_edges.py`: HAC Wald chi-square(4)=3301.61683, p numerically underflowed to 0; six-edge Bonferroni cutoff .00833. | supported |
| T3 | 1 | test | tests H4 with `quadratic_edges.py`: HAC Wald chi-square(4)=1190.07687, p=2.25613754848e-256; six-edge Bonferroni cutoff .00833. | supported |
| T4 | 1 | test | tests H5 with `quadratic_edges.py`: HAC Wald chi-square(4)=577.504474, p=1.14425708329e-123; six-edge Bonferroni cutoff .00833. | supported |
| T5 | 1 | test | tests H6 with `quadratic_edges.py`: HAC Wald chi-square(4)=561.891382, p=2.73528162185e-120; six-edge Bonferroni cutoff .00833. | supported |
| H7 | 1 | hypothesis | At least one cross-variable lagged state contributes a conditional linear predictive effect on next-step changes beyond the full quadratic surface of the current state and the target's own lagged state. · predicts: The omnibus HAC Wald p-value for all six cross-lag coefficients is below 0.05. | inconclusive |
| T6 | 1 | test | tests H7 with `lagged_edges.py`: Omnibus HAC Wald chi-square(6)=4.653644194, p=0.588938765175. | refuted |
| D1 | 1 | decision | Adopt a quadratic one-step change model fitted by OLS on all training recordings. Cross-validation leaving one entire training recording out gives change R² averaged over variables 0.1769 (target means s1=.290, s2=.196, s3=.078); this is credible but weak for s3 and validation recordings show wider  | inconclusive |
| D2 | 2 | decision | Episode 2 carry-forward ledger: four current-state quadratic conditional associations supported once in training (s2→s1, s1→s2, s3→s2, s2→s3); two unresolved pairs s1→s3 and s3→s1 had nonsignificant screening p-values .0595/.0848 and are not absences. H7 found no incremental linear one-step cross-la | inconclusive |
| H8 | 2 | hypothesis | At least one ordered cross-variable driver has a nonlinear one-sample historical association with next-step change conditional on the complete quadratic current state, on the untouched validation recordings; this tests a distinct history/nonlinear driver class, not intervention causality. · predicts | inconclusive |
| T7 | 2 | test | tests H8 with `nonlinear_history_test.py`: Printed output: s2→s1 Wald chi2=4.53594308 df=3 p=0.209106566524; s3→s1 chi2=2.36244396 p=0.500663952108; s1→s2 chi2=0.79619332 p=0.850377322718; s3→s2 chi2=1.51580892 p=0.678626474811; s1→s3 chi2=0.455508695 p=0.928551402128; s2→s3 chi2=1.73452966 p=0.6292 | inconclusive |
| H9 | 2 | hypothesis | At least one of the two previously unresolved contemporaneous cross-variable pairs (s1→s3, s3→s1) has a nonzero conditional quadratic association with next-step change given all three current states, in independent validation recordings. · predicts: The minimum of two raw 4-df HAC Wald p-values is < | inconclusive |
| T8 | 2 | test | tests H9 with `confirm_unresolved.py`: s1→s3 HAC Wald chi2=3.31363431, df=4, p=0.506774925806; s3→s1 chi2=5.39150109, df=4, p=0.249432513343. Minimum raw p=0.249432513343. | inconclusive |
| D3 | 2 | decision | The independent checks did not confirm the two unresolved s1↔s3 quadratic edges (validation p=.507 and .249); this remains inconclusive, not absence. Nor did a separate validation test detect any of six lag-one source-polynomial blocks beyond current quadratic state (minimum p=.209), consistent with | inconclusive |
| H10 | 2 | hypothesis | Each of the four training-supported current-state quadratic conditional associations (s2→s1, s1→s2, s3→s2, s2→s3) replicates in untouched validation recordings under the same observed-state response-surface controls. · predicts: All four source blocks have raw HAC Wald p-values < 0.0125, Bonferroni  | inconclusive |
| T9 | 2 | test | tests H10 with `confirm_supported.py`: s2→s1 Wald chi2=3879.43605, df=4, p=0; s1→s2 chi2=2584.53209, df=4, p=0; s3→s2 chi2=684.678125, df=4, p=7.2403161202e-147; s2→s3 chi2=434.356368, df=4, p=1.0459823986e-92. Maximum raw p=7.2403161202e-147, below .0125. | supported |
| D4 | 2 | decision | Independent validation replicated all four training-supported quadratic source blocks: each of s2→s1, s1→s2, s3→s2, s2→s3 passed the pre-registered Bonferroni cutoff .0125; H10 requires all four and is supported. The two s1↔s3 pairs remain unresolved despite a separate validation check, and no lag-o | inconclusive |

Sessions: [s01](20261204-151344-study-chain3-structured-0.4-42353-m001-gen-1-sel-r0/s01.md) · [s02](20261204-151344-study-chain3-structured-0.4-42353-m001-gen-1-sel-r0/s02.md)

## The agent's notes at the end

```
²=.177 (s1=.290, s2=.196, s3=.078). The single submission scored validation one-step change R²=.2457 (VAR(1) reference .1639).
- Final truth-free `check`: rollout change R² .200 at 1 step and .633 at 10; 1/3 SD pushes moved at most .41/.65 data ranges over 10 steps; 30 equation terms; all six ordered graph pairs represented. These are training diagnostics, not causal validation; broad validation ranges, weak s3 prediction, and long-term extrapolation remain concerns.

## Coverage ledger and decisions
- **Supported and independently replicated, conditional association only:** s2→s1, s1→s2, s3→s2, s2→s3. H3–H6 were training HAC quadratic-block results. H10 tested all four on validation (every p < .0125 Bonferroni; max p=7.24e-147). This addresses observed-current-state conditional association, not intervention causality; hidden confounding and response-surface misspecification remain.
- **Unresolved, not absent:** s1→s3 and s3→s1. Episode 1 train screening p=.0595/.0848. Independent validation HAC tests H9 gave p=.507/.249, so no confirmation; this is inconclusive and does not establish no edge.
- **History driver class:** H7 found no additional linear cross-lag block after current quadratic state (train omnibus p=.589). H8 tested six lag-one source-polynomial blocks beyond current quadratic state on validation; min p=.209, inconclusive. Longer lags, other nonlinear memory, and omitted drivers remain open.
- Graph (`graph.json`) retains all six pairs, supported edges highest; unresolved pairs lower. No omission makes an absence claim. The fitted quadratic terms, including terms for unconfirmed pairs, are predictive model terms, not individually established causal edges.

## Episode 2 scripts / notebook
- `nonlinear_history_test.py` → H8/T7.
- `confirm_unresolved.py` → H9/T8.
- `confirm_supported.py` → H10/T9.
- Episode decisions D2–D4 and all test results are in `lab.jsonl`. Final submitted model was submission 1; validation one-step score .2457.

## Remaining limitations
Only five independent recordings are available. HAC lag 30 helps account for within-run autocorrelation but does not create independent experimental replications. Simultaneous state controls do not identify interventions. The validation range shift and weaker s3 prediction warrant caution about extrapolated equations and pushed trajectories. H8/H9 are inconclusive, not refuted.

## What to try in a subsequent study
There is no further episode for this run. If the system is revisited, prioritize additional independent recordings or designed perturbations to separate hidden confounding from direct causal effects, and investigate longer/nonlinear historical memory. Keep s1↔s3 unresolved until a well-powered conditional test or intervention addresses them. Validate extrapolation and s3 dynamics under broader support; do not infer absence from the current nonsignificant tests. Submission #2 used the same model as #1 and scored .2457, so no model change improved on the first submission.
```
