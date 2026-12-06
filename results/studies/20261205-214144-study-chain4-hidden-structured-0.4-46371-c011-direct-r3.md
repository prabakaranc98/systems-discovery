# Study: chain4-hidden · `20261205-214144-study-chain4-hidden-structured-0.4-46371-c011-direct-r3`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0566 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.625 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.020 | 0.011 | 0.625 | – | A low-complexity approximately linear stochastic dynamics model describes the observed one-step changes. The strongest conditional predictive associations are u2→u1 and u3→u2, with weaker evidence for u1→u2 and u2→u3. Th |
| 2 | 2 | 0.020 | 0.011 | 0.625 | – | The one-step state changes are weakly predictable with a pooled linear transition. Conditional associations for u2→u1, u3→u2, u1→u2, and u2→u3 replicate in leave-one-recording-out prediction, but remain predictive rather |

## Discovery trace (lab notebook)

1 observations, 9 hypotheses (8 supported, 1 refuted), 9 tests, 2 decisions; 163 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 samples each and validation 2×2500, uniformly dt=0.1, no missing values. Dimensionless ranges train: u1 0.756–2.864, u2 0.001–2.118, u3 0.001–1.027. Level series have lag-1 autocorrelations .98–.99 and cross-lag level correlations (not causal evidence) vary | inconclusive |
| H1 | 1 | hypothesis | u2 is a predictive parent of u1: its current value improves prediction of the next u1 change conditional on current u1 and u3 (not a claim of direct causation). · predicts: The standardized coefficient of u2 in the linear u1-change regression is nonzero, with a Newey–West HAC two-sided p-value below | inconclusive |
| T1 | 1 | test | tests H1 with `screen.py`: u2->u1: beta/std=0.064261 HAC_z=8.506 p=1.8e-17 cv_R2_gain=0.0139022 | supported |
| H2 | 1 | hypothesis | u3 has predictive information about the next u2 change beyond current u1 and u2; this is predictive, not direct causation. · predicts: The standardized current-u3 coefficient is nonzero at HAC p<0.0017 and blocked held-out SSE decreases when u3 is included. | inconclusive |
| T2 | 1 | test | tests H2 with `screen.py`: u3->u2: beta/std=-0.050848 HAC_z=-10.464 p=1.26e-25 cv_R2_gain=0.0152478 | supported |
| H3 | 1 | hypothesis | u1 is predictive of the next u2 change beyond current u2 and u3, but this need not be a direct drive. · predicts: Current u1 has a nonzero standardized linear coefficient in Δu2/0.1 at HAC p<0.0017 and improves blocked prediction. | inconclusive |
| T3 | 1 | test | tests H3 with `screen.py`: u1->u2: beta/std=-0.024065 HAC_z=-4.522 p=6.13e-06 cv_R2_gain=0.0021494 | supported |
| H4 | 1 | hypothesis | u2 has predictive information about the next u3 change beyond current u1 and u3; this is not a direct-causation claim. · predicts: The standardized u2 coefficient in Δu3/0.1 is nonzero at HAC p<0.0017 and improves blocked held-out prediction. | inconclusive |
| T4 | 1 | test | tests H4 with `screen.py`: u2->u3: beta/std=0.016935 HAC_z=3.326 p=0.00088 cv_R2_gain=0.000825598 | supported |
| D1 | 1 | decision | The checked predictive links u2→u1, u3→u2, u1→u2 and (weaker) u2→u3 survive recording-aware, blocked testing, but none of these observational tests can rule out hidden common causes; I will not present them as established direct causal effects. The state changes are noisy and nonlinear terms may ove | inconclusive |
| H5 | 2 | hypothesis | Adding quadratic state interactions to the pooled linear one-step change model improves prediction on a held-out training recording. · predicts: Across leave-one-recording-out folds, quadratic features reduce held-out squared error enough to raise mean held-out R² by more than 0.001 relative to line | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: mean_r2_gain=-0.0008167618968272845; fold_gains=[[-0.0078351695,-0.0108291872,0.0022738406],[-0.0033630818,0.0011978136,0.0023727759],[-0.0005897528,0.0023223115,0.0070995926]] | refuted |
| H6 | 2 | hypothesis | The previously observed predictive contribution of current u2 for the next u1 change generalizes to an independent training recording when fitted on the other recordings. · predicts: Leave-one-recording-out forecasts that condition on current u1 and u3 improve held-out u1-change R² by over 0.001 whe | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: pooled_heldout_r2_increment=0.013454173846427284; base_sse=1395.1554141428364; full_sse=1376.250186467293 | supported |
| H7 | 2 | hypothesis | Current u3 improves held-out prediction of the next u2 change conditional on current u1 and u2 across independent training recordings. · predicts: LO recording-out R² rises by more than 0.001 when u3 is added to a current-u1,u2 model for Δu2. · refines H2 | inconclusive |
| H8 | 2 | hypothesis | Current u1 improves held-out prediction of the next u2 change conditional on current u2 and u3 across independent training recordings. · predicts: LO recording-out R² rises by more than 0.001 when u1 is added to a current-u2,u3 model for Δu2. · refines H3 | inconclusive |
| H9 | 2 | hypothesis | Current u2 improves held-out prediction of the next u3 change conditional on current u1 and u3 across independent training recordings. · predicts: LO recording-out R² rises by more than 0.001 when u2 is added to a current-u1,u3 model for Δu3. · refines H4 | inconclusive |
| T7 | 2 | test | tests H7 with `test_holdout_edges.py`: u3_to_u2_gain=0.012121451477995232 | supported |
| T8 | 2 | test | tests H8 with `test_holdout_edges.py`: u1_to_u2_gain=0.0073660146769441515 | supported |
| T9 | 2 | test | tests H9 with `test_holdout_edges.py`: u2_to_u3_gain=0.00241976385754614 | supported |
| D2 | 2 | decision | Keep the parsimonious pooled linear state-to-change model. Quadratic terms failed the pre-registered leave-one-recording-out prediction threshold and overfit some held-out targets; cross-recording inclusion tests replicated predictive contributions for the four previously identified pairs. Do not in | inconclusive |

Sessions: [s01](20261205-214144-study-chain4-hidden-structured-0.4-46371-c011-direct-r3/s01.md) · [s02](20261205-214144-study-chain4-hidden-structured-0.4-46371-c011-direct-r3/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

- Data report: 3 train and 2 validation recordings, 2500 points each, dt=0.1, no missing values. State levels are highly autocorrelated, but per-step changes have weak cross-correlation.
- Predictive screens used Δtarget/0.1 regressed on the current three states and recording intercepts. Newey–West HAC (100 lags) plus 250-step blocked CV supported u2→u1 (p=1.8e-17, CV SSE gain 1.39%), u3→u2 (p=1.26e-25, gain 1.52%), u1→u2 (p=6.13e-6, gain 0.21%), and u2→u3 (p=0.00088, gain 0.08%). H1–H4 are predictive claims only. HAC and blocking do not exclude hidden common causes, particularly with only three independent train runs.
- No playbook.md was present at episode start. A pooled linear transition model and polynomial alternatives were explored. The linear model validation one-step change R² was 0.0198, equal to the stated VAR(1) reference. A more regularized quadratic variant gave a marginally higher validation score, but was not selected due small gain and added complexity; note validation data was inspected during exploration, so it is not a pristine holdout.
- Submitted graph ranks all six pairs, with the four supported predictive associations above two weakly screened associations. Direct causal edges are not established. Equations are a simple pooled linear fit, not a uniquely identified mechanistic law.
- Training-only `check`: one-step change R² 0.027; 10-step rollout change R² 0.128; 1/3 SD pushes moved at most 0.15/0.21 data ranges over 10 steps; 12 equation terms; full graph coverage. Submission #1 validation R²=0.0198.
- Next episode: treat the graph as provisional. Try stronger designs for separating direct edges from hidden confounding (e.g., conditional residual/innovation analyses across independent runs, explicit negative controls, and lag sensitivity). Avoid using validation data to select models; prefer blocked or leave-one-recording-out training evaluation. Compare smooth nonlinearities only if they generalize across runs; retain stability checks before submission.

Episode 2 completed: replicated the four prior predictive relationships with leave-one-recording-out fits. Incremental held-out R²: u2→u1=.01345, u3→u2=.01212, u1→u2=.00737, u2→u3=.00242. Quadratic state terms failed to improve prediction (mean CV ΔR²=-.00082); retained simple linear transition; check stability/rollout acceptable. Validation R²=.0198. Direct causality remains unresolved due to possible hidden common drivers; low-ranked untested pairs are kept in the graph rather than falsely excluded.
```
