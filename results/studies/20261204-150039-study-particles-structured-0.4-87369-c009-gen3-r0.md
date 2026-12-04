# Study: particles · `20261204-150039-study-particles-structured-0.4-87369-c009-gen3-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0582 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.816 | 82% / 69% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.523 | 0.522 | 0.816 | 82% / 69% | The evidence supports conditional one-step prediction, not identified causal interventions: each particle's own velocity predicts its position change (H1), and for particle 4 both v4 and x4 add predictive information for |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (4 supported, 1 refuted), 5 tests, 4 decisions; 173 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | report.py ran immediately before recording. Output summary: train.csv 12,000 rows (3 recordings × 4,000); validation.csv 8,000 (2 × 4,000); columns recording,t,x1..x4,v1..v4. Each recording spans t=0..199.95 at dt=0.05; zero missing/nonfinite values. Ranges across all recordings: x about -1.7..1.7;  | inconclusive |
| D1 | 1 | decision | Evidence table/planned sequence: (a) each v_i(t) -> Δx_i(t), predictive, screen on training recordings 0–1 then confirm on reserved recording 2; (b) cross-position inputs -> Δv_i, broad screen then individual pair confirmations; (c) velocity damping / own-position restoring terms -> Δv_i, separate e | inconclusive |
| H1 | 1 | hypothesis | Every own-velocity input v_i(t) provides a useful conditional one-step prediction of the position change Δx_i beyond the other seven state variables in this system. · predicts: For each i=1..4, adding v_i to an OLS model fit on training recordings 0 and 1 improves held-out-recording-2 R² for Δx_i by | inconclusive |
| T1 | 1 | test | test_h1.py produced these results and was rerun immediately before recording. | supported |
| H2 | 1 | hypothesis | Screening claim: at least one off-diagonal position x_j is a useful conditional predictor of Δv_i beyond the target particle's own x_i and v_i on training recording 0; this is only a candidate-generation screen and will decide no individual graph edge. · predicts: The maximum in-recording-0 incremen | inconclusive |
| T2 | 1 | test | screen_cross.py rerun immediately before record. It screened the 12 off-diagonal x_j -> Δv_i candidates on train recording 0; the about list in H2 is a candidate class, not an individual edge decision. | supported |
| D2 | 1 | decision | H2's screen favors cross-position terms, especially x3→Δv4, x4→Δv3 and x3→Δv2. Because H2 was deliberately a broad in-sample screen and decided no individual edge, I will now confirm the top-ranked pair first using an unused recording and a stronger conditioning set (all seven other current state va | inconclusive |
| H3 | 1 | hypothesis | x3(t) provides useful conditional prediction of Δv4(t) beyond all other seven state variables on unseen runs. · predicts: OLS trained on training recording 1, using all states except x3, improves recording-2 R² for Δv4 by more than 0.001 when x3 is added. · refines H2 | inconclusive |
| T3 | 1 | test | confirm_pair.py rerun immediately before record. | refuted |
| H4 | 2 | hypothesis | v4(t) provides useful conditional one-step prediction of Δv4(t) beyond the other seven current state variables on an unseen training recording. · predicts: OLS fit on training recordings 0 and 1; on recording 2, adding v4 to the seven-coordinate control model increases Δv4 R² by more than 0.001. | inconclusive |
| T4 | 2 | test | test_self_v4.py rerun immediately before recording. | supported |
| H5 | 2 | hypothesis | x4(t) provides useful conditional one-step prediction of Δv4(t) beyond the other seven current state variables on an unseen training recording. · predicts: OLS fit on training recordings 0 and 1; on recording 2, adding x4 to the seven-coordinate control model increases Δv4 R² by more than 0.001. | inconclusive |
| T5 | 2 | test | test_self_x4.py rerun immediately before recording. | supported |
| D3 | 2 | decision | Revised the candidate after episode-1's 72-term diagnostic: refit the same linear derivative model on training transitions, removed coefficients with /c/<0.05, and kept all graph pairs. The candidate now has 30 equation terms. Training-only check changed mean rollout change-R² from 0.534 to 0.533 at | inconclusive |
| D4 | 2 | decision | Submitted pruned linear-Euler candidate (#1); validation one-step change-R²=0.5228 versus VAR(1) reference 0.5231. The ~0.0003 difference is negligible predictive performance and validation score is not used to confirm any edge. Given stable training diagnostics and the priority of claim quality ove | inconclusive |

Sessions: [s01](20261204-150039-study-particles-structured-0.4-87369-c009-gen3-r0/s01.md) · [s02](20261204-150039-study-particles-structured-0.4-87369-c009-gen3-r0/s02.md)

## The agent's notes at the end

```
 (H2) | 12-pair in-sample screen on recording 0 | Screen only; x3→Δv4 selected for confirmation | At-least-one screen, no individual edge decided |
| x3→Δv4 (H3) | Controls all seven other coordinates | Selected recording 0, fit recording 1, confirm recording 2 | Refuted only as R² usefulness >.001 (increment .000730); not absence |
| v4→Δv4 (H4) | Controls other seven coordinates | Fit recordings 0–1, confirm recording 2 | Supported conditional predictive utility, increment .013963 >.001; not causal damping proof |
| x4→Δv4 (H5) | Controls other seven coordinates | Preselected from prior agenda; fit recordings 0–1, confirm recording 2 | Supported conditional predictive utility, increment .044821 >.001; not causal restoring-force proof |

## Candidate and unresolved claims
- `revise_candidate.py` refits linear derivatives and prunes coefficients below .05. `check` now reports 0.533 one-step / 0.537 ten-step mean change-R², push movement up to 0.48 and 0.70 data ranges at 1/3 SD, 30 terms and 56/56 distinct-variable graph pairs. This is only training diagnostics. Compared with prior 72-term model, fit drops by ~.001–.002 and stability remains similar.
- `graph.json` scores verified predictive v_i→x_i relations highest and x4→v4 next, screen-only candidates lower, and H3 x3→v4 very low. The graph encodes predictive priority only; no causal intervention edge is identified. H4 is a self-input not represented among the graph's 56 distinct-variable pairs.
- No validation results were used for claim confirmation. Validation may only be consulted by the submit tool for the forecast score.
- Unresolved: selected but unconfirmed x4→Δv3 and x3→Δv2; other pair directions largely untested; nonlinear terms/interactions and physical causal structure unverified. Small usefulness failures are not absence tests.

## Final episode-2 outcome and next run
- Submission #1 used the pruned 30-term linear-Euler candidate. Validation one-step change-R² was 0.5228, against the supplied VAR(1) reference 0.5231. This tiny score deficit is a forecast comparison only; validation was not used to confirm hypotheses. One submission remains unused because further score tuning would not improve the evidence quality priority.
- Evidence counts: H1, H4, H5 supported as prediction claims; H2 is only an at-least-one screening result; H3 refutes only the stated usefulness threshold. No hypotheses establish intervention causality or absence of small effects.
- On a future run, first inspect the newest evidence and untested classes. If recordings permit, independently confirm cross-position candidates x4→Δv3 and x3→Δv2 using a preregistered recording-level split, and/or use a prespecified meaningful equivalence bound for a genuinely interpretable absence claim. Avoid treating episode-selected results as fresh independent confirmations. Test nonlinear/interacting alternatives with held-out recordings only after baseline decisions, and compare candidate dynamics on rollout/push diagnostics.
```
