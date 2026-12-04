# Study: biology · `20261204-143243-study-biology-structured-0.4-67361-c007-gen1-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0643 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.582 | – | -0.004 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | -0.032 | -0.398 | 0.572 | – | Three training trajectories give useful recording-held-out predictive associations for G1->next-step G5 and G7->next-step G3, conditional on target state and time controls. These tests do not establish direct causal regu |
| 2 (chosen) | 2 | -0.004 | -0.004 | 0.582 | – | The data support out-of-recording predictive associations G1(t)→ΔG5 and G7(t)→ΔG3 conditional on target level, elapsed time and phase: H1/H2 passed training leave-one-recording-out prediction comparisons, and H5/H6 indep |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (4 supported, 2 refuted), 6 tests, 2 decisions; 164 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Initial report: three training recordings and one validation recording, each 21 points from t=0 to 1000 at 50-unit intervals; normalized gene expression; no missing values. The script also reports expression ranges, lag-1 autocorrelations, and top pooled lagged correlations. See exact output in resu | inconclusive |
| H1 | 1 | hypothesis | G1 at time t provides useful out-of-recording predictive information for the next change in G5 beyond G5's current level and elapsed time/perturbation-phase controls. · predicts: Leave-one-training-recording-out squared error for ΔG5 is reduced by adding G1, with mean fractional reduction >0.01. | inconclusive |
| T1 | 1 | test | tests H1 with `test_H1.py`: baseline_sse 0.623995967889519; augmented_sse 0.40863900080899046; fractional_reduction 0.3451255747836153 | supported |
| H2 | 1 | hypothesis | G7 at time t adds held-out-recording predictive information for the next change in G3 beyond G3's current level and elapsed time/perturbation phase. · predicts: Leave-one-recording-out pooled ΔG3 squared error is reduced >1% by adding G7 to controls. | inconclusive |
| T2 | 1 | test | tests H2 with `test_H2.py`: baseline_sse 0.5827608560563481; augmented_sse 0.31152649871182425; fractional_reduction 0.46542995214197735 | supported |
| H3 | 1 | hypothesis | G2 adds held-out-recording predictive information for next-step G8 change after controlling G8, elapsed time and perturbation phase. · predicts: The fractional reduction in pooled leave-one-recording-out ΔG8 SSE upon adding G2 exceeds 0.01. | inconclusive |
| T3 | 1 | test | tests H3 with `test_H3.py`: baseline_sse 2.882469345878198; augmented_sse 3.151979026286191; fractional_reduction -0.09349958249976868 | refuted |
| D1 | 2 | decision | Episode 2 coverage plan: carry forward H1/H2 as predictive-only with direct effects unresolved, and H3 as refuted only for its useful-prediction threshold; all other directed pairs remain untested. The time series show abrupt suppression/recovery patterns suggestive of perturbations, but perturbatio | inconclusive |
| H4 | 2 | hypothesis | G4 at time t provides useful out-of-recording predictive information for next-step ΔG6 beyond G6's current expression, elapsed time, and perturbation phase. · predicts: The fractional reduction in pooled leave-one-recording-out held-out ΔG6 SSE from adding G4 exceeds 0.01. | inconclusive |
| T4 | 2 | test | tests H4 with `test_H4.py`: baseline_sse 0.826308780255304; augmented_sse 0.8272372380645279; fractional_reduction -0.0011236208925881664 | refuted |
| H5 | 2 | hypothesis | The H1 G1-to-G5 predictive association replicates on the unused validation recording: a model fit only on the three training recordings, controlling for G5, elapsed time and perturbation phase, predicts validation ΔG5 better when G1 is added. · predicts: Fractional reduction in validation-recording  | inconclusive |
| T5 | 2 | test | tests H5 with `test_H5.py`: baseline_sse 0.08887367708547013; augmented_sse 0.03042408823194269; fractional_reduction 0.6576704235756585 | supported |
| H6 | 2 | hypothesis | The H2 G7-to-G3 predictive association replicates on the unused validation recording: a model fit only on training recordings, controlling for G3, elapsed time and phase, predicts validation ΔG3 better when G7 is added. · predicts: Fractional reduction in validation-recording ΔG3 SSE exceeds 0.01. · | inconclusive |
| T6 | 2 | test | tests H6 with `test_H6.py`: baseline_sse 0.12141602320350235; augmented_sse 0.03363644869342006; fractional_reduction 0.7229653236373683 | supported |
| D2 | 2 | decision | H5 and H6 replicated the H1/H2 one-step predictive increments on the lone held-out validation trajectory, strengthening out-of-recording prediction but not identifying direct regulation. H4 did not meet its small predictive-gain threshold, which says nothing about existence. No controlled direct-eff | inconclusive |

Sessions: [s01](20261204-143243-study-biology-structured-0.4-67361-c007-gen1-r0/s01.md) · [s02](20261204-143243-study-biology-structured-0.4-67361-c007-gen1-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 handoff

## Findings from this episode
- H4 tested G4(t)'s incremental prediction of ΔG6 beyond G6, time, and phase with leave-one-training-recording-out fits. Held-out SSE changed 0.82631 → 0.82724 (fractional reduction −0.00112), below the registered 1% prediction threshold. This refutes only useful prediction at that threshold, not G4→G6 existence.
- H5 independently evaluated H1 on the single validation recording, with coefficients fitted on the three training recordings: ΔG5 SSE changed 0.08887 → 0.03042, reduction 0.65767. This supports replication of predictive utility on one held-out recording, not a direct causal edge.
- H6 similarly evaluated H2 on validation: ΔG3 SSE 0.12142 → 0.03364, reduction 0.72297. Again, predictive evidence only; one validation trajectory is a weak population replication.
- Episode 1 H1/H2 remain prediction-supported on leave-one-training-recording-out fits (fractional reductions 0.3451 and 0.4654); H3's useful-prediction criterion is refuted (−0.0935). None is a conditional causal-effect test.
- Submitted graph lists all 90 ordered non-self pairs and ranks all pairs provisionally. The all-pair screen (screen_pairs.py) is a prediction screen; it does not establish causal edges. H1/H2 candidates rank highest, with H3/H4 very low. Do not read any score as a verified direct effect or absence.
- Submitted equations.json has no equations, and model.py is persistence. `check` reported change R² −0.001 at one step, −0.250 at 10 steps; pushes of 1 and 3 SD produced 0.00× data-range movement; 0 terms over 0 equations; graph coverage 90/90. Stability is trivial due to persistence, not evidence of correct dynamics.
- Submission #2 validation one-step change R² = −0.0041, slightly below persistence (0) but far above the supplied VAR(1) reference (−1.8144). Submission #1 had scored −0.0324. The state-only task's changing trajectories/hidden perturbation timing make useful prediction difficult. No graph or equation claim is validated by the submission score.

## What to try next
1. Obtain or infer perturbation identities / wildtype reference trajectories if available. Current abrupt suppression and recovery events hint at interventions, but labels are absent and contrasts across three tracks do not isolate gene-specific causal paths.
2. Test direct conditional effects with explicit controls for target history, other genes, time/phase and recording; use error-controlled inference and report the very low independent-recording power. Do not infer absence from failed prediction.
3. Try a richer but regularized state-only model with shared/phase-aware behavior, and compare against persistence on held-out whole recordings. Avoid fitting time/recording IDs if prediction input lacks them.
4. Preserve all pairs as provisional unless a direct-effect or intervention test decides them; don't promote predictive associations to causal graph edges.
```
