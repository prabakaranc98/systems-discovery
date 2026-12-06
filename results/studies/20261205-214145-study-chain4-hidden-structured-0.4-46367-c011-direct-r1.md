# Study: chain4-hidden · `20261205-214145-study-chain4-hidden-structured-0.4-46367-c011-direct-r1`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0450 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.875 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.020 | 0.011 | 0.875 | – | The one-step dynamics are weak and are best represented by a parsimonious linear regression on the current observed state. The strongest reproducible predictive contributions are u3→Δu2 and u2→Δu1 (quadratic leave-one-re |

## Discovery trace (lab notebook)

1 observations, 11 hypotheses (3 open, 4 supported, 4 refuted), 8 tests, 1 decisions; 129 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings (2500 rows each) and validation 2 (2500 each), dt=0.1. Variables dimensionless; no missing values. Train ranges u1 0.756–2.864, u2 0.001–2.118, u3 0.001–1.027; validation ranges u1 0.635–2.801, u2 0.001–1.792, u3 0.001–1.050. Strong serial dependence (lag-1 autocor | inconclusive |
| H1 | 1 | hypothesis | u1's current value improves prediction of the next-step change in u2 beyond current u2 and u3 (predictive link; not yet a direct-cause claim). · predicts: In leave-one-recording-out prediction, adding u1 and its square to a quadratic state model for Δu2 reduces held-out squared error by more than 1% | inconclusive |
| T1 | 1 | test | tests H1 with `test_H1.py`: restricted_sse=11.39044216866143; expanded_sse=11.401995679164248; relative_reduction=-0.0010143162426657292 | refuted |
| H2 | 1 | hypothesis | u3's current value improves next-step prediction of u2 beyond current u1 and u2 (predictive link, not a direct-edge conclusion). · predicts: Adding u3 and its quadratic terms to a quadratic state model for Δu2 will reduce leave-one-recording-out SSE by more than 1%. | inconclusive |
| T2 | 1 | test | tests H2 with `test_H2.py`: restricted_sse=11.558338566045354; expanded_sse=11.401995679164248; relative_reduction=0.013526415235870535 | supported |
| H3 | 1 | hypothesis | u2 improves prediction of Δu1 beyond u1 and u3, as a predictive rather than direct causal link. · predicts: The u1 quadratic-state model's held-out SSE falls by >0.5% when u2 is added. | inconclusive |
| T3 | 1 | test | tests H3 with `test_H3.py`: restricted_sse=13.946477009945035; expanded_sse=13.817969988177886; relative_reduction=0.009214299903517739 | supported |
| H4 | 1 | hypothesis | u1 substantially improves prediction of Δu3 beyond u2 and u3 (predictive link). · predicts: Adding u1 to a quadratic-state Δu3 model improves leave-one-recording-out SSE by >1%. | inconclusive |
| H5 | 1 | hypothesis | u2 substantially improves prediction of Δu3 beyond u1 and u3 (predictive link). · predicts: Adding u2 to a quadratic-state Δu3 model improves leave-one-recording-out SSE by >1%. | inconclusive |
| H6 | 1 | hypothesis | u3 substantially improves prediction of Δu1 beyond u1 and u2 (predictive link). · predicts: Adding u3 to a quadratic-state Δu1 model improves leave-one-recording-out SSE by >1%. | inconclusive |
| H7 | 2 | hypothesis | u1 substantially improves prediction of Δu3 beyond u2 and u3 (predictive link, not direct causation). · predicts: Adding u1 to a quadratic-state Δu3 model improves leave-one-recording-out SSE by >1%. | inconclusive |
| H8 | 2 | hypothesis | u2 substantially improves prediction of Δu3 beyond u1 and u3 (predictive link, not direct causation). · predicts: Adding u2 to a quadratic-state Δu3 model improves leave-one-recording-out SSE by >1%. | inconclusive |
| H9 | 2 | hypothesis | u3 substantially improves prediction of Δu1 beyond u1 and u2 (predictive link, not direct causation). · predicts: Adding u3 to a quadratic-state Δu1 model improves leave-one-recording-out SSE by >1%. | inconclusive |
| T4 | 2 | test | tests H7 with `test_new.py`: relative held-out SSE reduction 0.000872916665; restricted SSE=10.226559040, expanded SSE=10.217632106 | refuted |
| T5 | 2 | test | tests H8 with `test_new.py`: relative held-out SSE reduction 0.000917589219; restricted SSE=10.227016306, expanded SSE=10.217632106 | refuted |
| T6 | 2 | test | tests H9 with `test_new.py`: relative held-out SSE reduction 0.000510508339; restricted SSE=13.802311722, expanded SSE=13.795265527 | refuted |
| H10 | 2 | hypothesis | The predictive contribution of u3 to Δu2 replicates under a linear-state model, beyond u1 and u2. · predicts: In leave-one-recording-out validation, adding u3 lowers Δu2 SSE by >0 in relative terms. · refines H2 | inconclusive |
| H11 | 2 | hypothesis | The predictive contribution of u2 to Δu1 replicates under a linear-state model, beyond u1 and u3. · predicts: In leave-one-recording-out validation, adding u2 lowers Δu1 SSE by >0 in relative terms. · refines H3 | inconclusive |
| T7 | 2 | test | tests H10 with `replicate.py`: linear relative held-out SSE reduction by adding u3 to Δu2=0.014336849438; restricted SSE=11.538658979, expanded SSE=11.373230962 | supported |
| T8 | 2 | test | tests H11 with `replicate.py`: linear relative held-out SSE reduction by adding u2 to Δu1=0.013550624887; restricted SSE=13.951554141, expanded SSE=13.762501865 | supported |
| D1 | 2 | decision | I will use a compact linear state-transition model rather than the earlier quadratic candidate. Training recording-held-out checks show linear Δ-state fits generalize slightly better overall (change R² by variable 0.0206, 0.0195, 0.0087, compared with quadratic 0.0166, 0.0170, 0.0127), while cubic a | inconclusive |

Sessions: [s01](20261205-214145-study-chain4-hidden-structured-0.4-46367-c011-direct-r1/s01.md) · [s02](20261205-214145-study-chain4-hidden-structured-0.4-46367-c011-direct-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

## System findings and evidence
- Data report (`report.py`): three 2500-point training runs and two 2500-point validation runs, dt=0.1, dimensionless, complete. Lag-1 autocorrelations are very high (.983-.993), so raw lagged correlations are not causal evidence.
- H1, u1 -> Δu2 incremental prediction: refuted at the registered >1% CV improvement criterion; whole-recording quadratic CV gave relative SSE change -0.00101.
- H2, u3 -> Δu2 predictive: supported; recording-held-out quadratic CV SSE reduction 0.01353. This is predictive only; hidden common forcing is not ruled out.
- H3, u2 -> Δu1 predictive: supported; recording-held-out quadratic CV SSE reduction 0.00921. This is predictive only, not direct causality.
- A broad all-state polynomial model CV comparison found the linear Δ-state regression slightly better overall than quadratic (mean held-out R² on changes about .016 vs .015); cubic and higher generalized worse. One-step dynamics are weakly predictable.
- Current submitted candidates should not be read as established direct edges. Passive observation cannot settle latent common causes. `screen.py` reported only small incremental effects for u1/u3 directions into u3 and u3 into u1.

## Next episode agenda
1. Read the current notebook/submission state and build on it; don't repeat the report unless needed.
2. Try principled nuisance/confounding analyses and replicate the predictive findings with a second specification (e.g. linear increments or temporal block tests); avoid promoting predictive links to direct edges absent a defensible common-cause strategy.
3. Test nonlinear, regularized and possibly transformed dynamics with recording-level validation; the observed one-step change signal is small, so prioritize generalization.
4. Inspect/check the model equations for consistency with `predict` and run the truth-free stability/rollout check before submitting.

## Episode 2 outcome
- Reused report O1. H7/H8/H9 tested the remaining quadratic leave-one-recording-out prediction directions: u1→Δu3 .000873, u2→Δu3 .000918, u3→Δu1 .000511 (all below 1%). H10/H11 linear replications supported the predictive H2/H3 patterns: u3→Δu2 .014337, u2→Δu1 .013551.
- Chose the linear OLS state-change model; coefficients in equations.json are the derivative per time units and predict adds 0.1 times the derivative. Truth-free check stable; submission #1 validation one-step R² .0198, same as VAR(1) reference. No direct edges identified against unobserved confounding.
```
