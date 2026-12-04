# Study: biology · `20261204-133518-study-biology-structured-5856-c003-five-systems-fresh-r1`

Experiment E007 · harness agent-study 0.3.2 · model `gpt-6-luna` · 2 episodes · $0.0534 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.533 | – | -0.004 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | -0.053 | -0.870 | 0.434 | – | One-step changes are largely noisy and poorly predictable from three recordings; the most defensible forecaster is a strongly shrunk linear mapping from current expression to increments. A weak candidate causal graph is  |
| 2 (chosen) | 2 | -0.004 | -0.004 | 0.533 | – | The short and heterogeneous trajectories do not support a reliable forecasting increment model, so use persistence for one-step prediction. The sole graph candidate G7→G3 is retained at low confidence based on a small co |

## Discovery trace (lab notebook)

2 observations, 3 hypotheses (1 open, 2 supported), 2 tests, 1 decisions; 137 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 separate 21-point recordings; validation has one 21-point recording. Variables G1–G10 are normalized expression, t advances in 50-unit steps from 0 to 1000. No missing expression values. Train ranges and lag correlations printed by report.py. Train lag-1 autocorrelation is high for G1/G5 | inconclusive |
| H1 | 1 | hypothesis | G7 has a direct one-step influence on G3 expression change (G7 → G3). · predicts: In leave-one-recording-out forecasts of ΔG3, adding current G7 to the other current genes reduces held-out squared error. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: reduced_sse=0.8427768401283442; full_sse=0.8055903101723626; fractional_reduction=0.044123815683305395 | supported |
| H2 | 1 | hypothesis | A strongly regularized linear state-to-change model captures a small but reproducible component of the one-step dynamics beyond persistence. · predicts: Leave-one-recording-out forecasts using ridge regression of expression changes on current expression (ridge penalty 100 after training-only standar | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: per_gene_scores=[0.028894,0.108626,0.170617,0.054889,0.042445,-0.425364,-0.017028,-0.098853,0.114488,0.162535]; mean_score=0.014125040289998291 | supported |
| D1 | 1 | decision | The recording-held-out tests show dynamics are mostly noisy/unpredictable: a dense linear model has only a 1.4% average improvement over persistence, and a polynomial model was substantially worse in exploratory checks. I will use the heavily shrunk linear increment model for forecasting, avoid nonl | inconclusive |
| O2 | 2 | observation | The standalone report.py reads train.csv and validation.csv and reports recording lengths and t ranges, variable ranges and units, missing-value counts, within-recording lag-1/2/3 autocorrelations, and the largest lagged cross-correlations. It reports 3 training recordings and 1 validation recording | inconclusive |
| H3 | 2 | hypothesis | The candidate G7→G3 predictive effect is stable across recording contexts rather than being driven by one trajectory. · predicts: In leave-one-recording-out fits, adding G7 to the other current genes will lower held-out G3-change SSE in at least two of the three held-out recordings. · refines H1 | inconclusive |

Sessions: [s01](20261204-133518-study-biology-structured-5856-c003-five-systems-fresh-r1/s01.md) · [s02](20261204-133518-study-biology-structured-5856-c003-five-systems-fresh-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

## What happened
- The data were only 3 train recordings × 21 points and 1 validation recording, so there were just 60 one-step training transitions and many noisy increments.
- The data report found substantial variable-to-variable lag correlations, but those are vulnerable to shared perturbation/time trends and do not establish direct regulation.
- Conditional LO-recording-out ridge testing for G7→G3 gave only a modest held-out residual reduction (4.4%). Treat this as weak predictive evidence, not proof of a molecular direct edge.
- Strongly regularized linear increments yielded only +0.014 mean per-gene relative score under LO-recording-out validation; some genes had large negative scores. Polynomial features were much worse.
- The full ridge submission got validation one-step R² -0.0526, below persistence (0). The fitted increments did not transfer reliably to the held-out recording. A second submission was not made; model.py was changed afterward to persistence but was not submitted.

## Next
- Begin from persistence/near-persistence, not dense VAR or polynomial dynamics. Compare candidate models with recording-held-out splits and tune shrinkage using only training recordings.
- With only three trajectories, avoid confident dense causal graphs. Use time-series correlations only to nominate tests; prefer intervention comparisons or stable held-out conditional improvements, and label uncertain edges as such.
- When possible fit a high-shrinkage model and add signal only if it improves across multiple held-out recordings. Distinguish forecasting equations from claims about direct biological regulation.
```
