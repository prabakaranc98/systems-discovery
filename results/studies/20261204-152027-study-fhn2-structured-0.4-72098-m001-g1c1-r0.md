# Study: fhn2 · `20261204-152027-study-fhn2-structured-0.4-72098-m001-g1c1-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0641 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 100% | 0.559 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.312 |
| SINDy (equations, model) | – | 69% / 17% | 0.546 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.563 | 0.559 | 1.000 | 100% / 100% | The trajectories are well described by two approximately symmetric coupled nonlinear oscillators: each a variable has a cubic self-limitation, is affected by its own b variable and by the other a variable; each b respond |
| 2 | 2 | 0.563 | 0.559 | 1.000 | 100% / 100% | The data are consistent with two coupled oscillator-like pairs. Six source-target pairs have supported, familywise-corrected conditional instantaneous differential-response evidence under the additive-cubic specification |

## Discovery trace (lab notebook)

1 observations, 14 hypotheses (5 open, 7 supported, 1 refuted, 1 inconclusive), 9 tests, 2 decisions; 220 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 3000 rows and validation 2 of 3000; all four dimensionless variables complete. Values span roughly a1/a2 [-2.06,2.0], b1/b2 [-0.49,1.61]. Lag-1 autocorrelations are ~0.9995, while cross-variable lagged correlations are large, especially a1↔a2 (~0.98) and b1↔b2 ( | inconclusive |
| H1 | 1 | hypothesis | a1 has a nonzero conditional instantaneous differential-response effect on b1, beyond b1 and the additive cubic terms of a2 and b2. · predicts: The driver a1 block (linear, quadratic, cubic standardized state terms) has a nonzero HAC Wald effect in the b1 derivative regression, Holm-adjusted over al | inconclusive |
| H2 | 1 | hypothesis | b1 has a nonzero conditional instantaneous differential-response effect on a1, beyond the other three state variables' additive cubic terms. · predicts: The b1 block has a nonzero HAC Wald effect in the a1 derivative regression, Holm-adjusted across 12 directed pairs at familywise .05. | inconclusive |
| H3 | 1 | hypothesis | a2 has a nonzero conditional instantaneous differential-response effect on a1, beyond the other three state variables' additive cubic terms. · predicts: The a2 block has a nonzero HAC Wald effect in the a1 derivative regression, Holm-adjusted across 12 directed pairs at familywise .05. | inconclusive |
| H4 | 1 | hypothesis | a1 has a nonzero conditional instantaneous differential-response effect on a2, beyond the other three state variables' additive cubic terms. · predicts: The a1 block has a nonzero HAC Wald effect in the a2 derivative regression, Holm-adjusted across 12 directed pairs at familywise .05. | inconclusive |
| H5 | 1 | hypothesis | a2 has a nonzero conditional instantaneous differential-response effect on b2, beyond the other three state variables' additive cubic terms. · predicts: The a2 block has a nonzero HAC Wald effect in the b2 derivative regression, Holm-adjusted across 12 directed pairs at familywise .05. | inconclusive |
| H6 | 1 | hypothesis | b2 has a nonzero conditional instantaneous differential-response effect on a2, beyond the other three state variables' additive cubic terms. · predicts: The b2 block has a nonzero HAC Wald effect in the a2 derivative regression, Holm-adjusted across 12 directed pairs at familywise .05. | inconclusive |
| T1 | 1 | test | tests H1 with `edge_hac_val.py`: Validation independent recordings: a1->b1 block Wald W=88.382839 (3 df), Holm-adjusted p=3.4116575e-18 across 12 directed pairs. Training screening/test had Holm p=6.8943076e-19. | supported |
| T2 | 1 | test | tests H2 with `edge_hac_val.py`: Validation b1->a1 block Wald W=3232.8033 (3 df), Holm-adjusted p underflows to 0. Training Holm p=0. | supported |
| T3 | 1 | test | tests H3 with `edge_hac_val.py`: Validation a2->a1 block Wald W=994.07738 (3 df), Holm-adjusted p=3.120106e-214. Training Holm p=0. | supported |
| T4 | 1 | test | tests H4 with `edge_hac_val.py`: Validation a1->a2 block Wald W=1423.8475 (3 df), Holm-adjusted p=1.9697478e-307. Training Holm p=0. | supported |
| T5 | 1 | test | tests H5 with `edge_hac_val.py`: Validation a2->b2 block Wald W=112.44343 (3 df), Holm-adjusted p=2.6153411e-23. Training Holm p=5.4147073e-28. | supported |
| T6 | 1 | test | tests H6 with `edge_hac_val.py`: Validation b2->a2 block Wald W=3092.5885 (3 df), Holm-adjusted p=0. Training Holm p=0. | supported |
| H7 | 1 | hypothesis | A symmetric shared cubic oscillator equation fitted on training recordings predicts unseen one-step changes better than persistence and VAR(1). · predicts: The one-step change R² on the two validation recordings exceeds 0.60 and the pooled train-fitted VAR(1) validation change R². | inconclusive |
| T7 | 1 | test | tests H7 with `fit_shared.py`: Shared cubic model validation change R²=0.7421243405194857; pooled train-fitted VAR(1) validation change R²=0.3361612723692703; persistence=0. | supported |
| D1 | 1 | decision | The coverage ledger is: six driver–target links have familywise-corrected, validation-replicated conditional additive-cubic differential-response evidence (a1→b1, b1→a1, a2→a1, a1→a2, a2→b2, b2→a2). Six remaining intervariable pairs were included in the 12-pair screen but were not formally pre-regis | inconclusive |
| D2 | 2 | decision | Episode 2 carries forward the six individually supported conditional response links from H1–H6, but their inference remains conditional on the additive-cubic model. The six unaddressed ordered pairs (a1→b2, b1→a2, b1→b2, a2→b1, b2→a1, b2→b1) remain unresolved, not absent; H7 is predictive evidence o | inconclusive |
| H8 | 2 | hypothesis | At least one contemporaneous cross-variable pairwise interaction contributes a nonzero conditional differential-response association to at least one state derivative, beyond the additive cubic state terms in the 4-equation system. · predicts: A single omnibus HAC Wald test of the 24 interaction coef | inconclusive |
| T8 | 2 | test | tests H8 with `interaction_test.py`: omnibus_W=32.810015862 df=24 p=0.108145994526; target-block p-values: a1 0.384179449, b1 0.091742253, a2 0.746012801, b2 0.060354227. | inconclusive |
| H9 | 2 | hypothesis | Adding one-step-lagged state values to an additive-cubic current-state model improves prediction of validation-recording derivatives by a practically meaningful amount. · predicts: The train-fitted pooled model with lagged values will improve total validation change R² over the otherwise identical c | inconclusive |
| T9 | 2 | test | tests H9 with `lagged_prediction.py`: validation_current_only_change_R2=0.741888097208; validation_with_lag_change_R2=0.741789124724; validation_R2_gain=-9.89724835539e-05. | refuted |
| H10 | 2 | hypothesis | a1 has a nonzero conditional instantaneous differential-response effect on b2 beyond additive cubic terms of all four current states. · predicts: The individual directed-pair Wald test for a1→b2 has Holm-adjusted p < 0.05 across the 12 directed pairs. | inconclusive |
| H11 | 2 | hypothesis | b1 has a nonzero conditional instantaneous differential-response effect on a2 beyond additive cubic terms of all four current states. · predicts: The individual directed-pair Wald test for b1→a2 has Holm-adjusted p < 0.05 across the 12 directed pairs. | inconclusive |
| H12 | 2 | hypothesis | b1 has a nonzero conditional instantaneous differential-response effect on b2 beyond additive cubic terms of all four current states. · predicts: The individual directed-pair Wald test for b1→b2 has Holm-adjusted p < 0.05 across the 12 directed pairs. | inconclusive |
| H13 | 2 | hypothesis | a2 has a nonzero conditional instantaneous differential-response effect on b1 beyond additive cubic terms of all four current states. · predicts: The individual directed-pair Wald test for a2→b1 has Holm-adjusted p < 0.05 across the 12 directed pairs. | inconclusive |
| H14 | 2 | hypothesis | b2 has a nonzero conditional instantaneous differential-response effect on a1 beyond additive cubic terms of all four current states. · predicts: The individual directed-pair Wald test for b2→a1 has Holm-adjusted p < 0.05 across the 12 directed pairs. | inconclusive |

Sessions: [s01](20261204-152027-study-fhn2-structured-0.4-72098-m001-g1c1-r0/s01.md) · [s02](20261204-152027-study-fhn2-structured-0.4-72098-m001-g1c1-r0/s02.md)

## The agent's notes at the end

```
tion-recording replicated: a1→b1 (H1), b1→a1 (H2), a2→a1 (H3), a1→a2 (H4), a2→b2 (H5), b2→a2 (H6). These support conditional response links, not assumption-free intervention causality.
- H7 supported the registered predictive claim: shared cubic model validation change R² 0.7421 versus VAR 0.3362 and persistence 0 (internal evaluation). Actual submission feedback remained validation R² 0.5633, same as submission #1; don't conflate scoring definitions or claim submission improvement.
- Episode 2 investigated interaction rival H8: omnibus 24-coefficient HAC test W=32.8100, df=24, p=0.10815 on training. Inconclusive; does not establish no interactions. Per-target block p: a1 .3842, b1 .0917, a2 .7460, b2 .0604.
- H9 tested lag-memory predictive value. Train-fitted additive cubic plus previous state produced validation change R² 0.741789 versus .741888 current-only; gain −0.000099. Refutes only the registered >.01 predictive-gain claim for this particular lagged linear feature set, not lagged causal effects generally.
- Six remaining directed intervariable pairs stay unresolved, not absent: a1→b2, b1→a2, b1→b2, a2→b1, b2→a1, b2→b1. `edge_hac_val.py` rerun for the prior all-12 screen reported Holm p-values respectively 1, .6533, 1, 1, 1, 1. These are the same validation recordings already screened in episode 1; no new independent evidence, and nonsignificance is not absence. H10–H14 were registered late but no corresponding test records were completed; b2→b1 had no separate registered hypothesis. Keep these pairs provisional.
- Submitted model remains the symmetric shared cubic oscillator model in `model.py` / `equations.json`; graph ranks the six supported links highest, other pairs provisionally. Unverified zero terms are modeling choices, not evidence of absence.
- No `check` call was possible before submission due to the episode step cap. Training rollout, 1/3 SD push stability, term count and coverage remain unverified this episode. Next episode, run check early, inspect deficiencies, revise and recheck before final submission.

## Next actions
1. Start by validating workspace and immediately run `check` on current model; examine long-horizon rollout and push behavior before spending steps elsewhere.
2. Preserve all unresolved six-pair ledger entries. Do not call any absent based on nonsignificance.
3. If more inferential work is permitted, improve confirmatory evidence for unresolved pairs with an error-controlled conditional test and genuinely unused recordings/data; if no fresh data, clearly label it exploratory/re-analysis. Consider equivalence bounds only with a meaningful predeclared effect margin.
4. Test interaction hypotheses with better calibrated recording-level uncertainty or held-out recording confirmation; current HAC omnibus is inconclusive and only three train recordings informed it.
5. Keep predictive association separate from direct conditional effect. Report harness submission score separately from bespoke validation change-R².
```
