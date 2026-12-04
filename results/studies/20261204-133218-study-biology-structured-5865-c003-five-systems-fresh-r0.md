# Study: biology · `20261204-133218-study-biology-structured-5865-c003-five-systems-fresh-r0`

Experiment E007 · harness agent-study 0.3.2 · model `gpt-6-luna` · 2 episodes · $0.0380 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.500 | – | -0.004 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | -0.004 | -0.004 | 0.500 | – | The data do not support a stable shared linear or self-only increment model across the three training perturbation recordings. A constant per-gene drift also failed to beat persistence in leave-one-recording-out evaluati |
| 2 | 2 | -0.004 | -0.004 | 0.500 | – | The observed data do not support reliable state-dependent one-step change prediction across the distinct perturbation recordings. Use persistence (zero estimated derivative) and omit edges rather than infer a network fro |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (1 supported, 3 refuted), 4 tests, 3 decisions; 117 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 recordings × 21 samples, validation 1 × 21; all t=0..1000 at 50-unit spacing, 10 normalized expression variables G1..G10, no missing values. Ranges and per-recording lag-1 autocorrelations and top lagged cross-correlations are printed by report.py. There are very strong cross-correlation | inconclusive |
| H1 | 1 | hypothesis | The transition increments share a state-dependent linear component across perturbation recordings, so current expression levels predict one-step changes better than persistence in an unseen recording. · predicts: A ridge regression of ΔG on all current G values, trained on two recordings, has positi | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: alpha=10; pooled delta R2=-0.6089593; model SSE=8.64763 vs persistence SSE=5.37467 | refuted |
| D1 | 1 | decision | The shared full-state linear model catastrophically failed held-out recordings, consistent with small-sample overfit and recording-specific perturbation forcing. I will use more restrictive, falsifiable models next, beginning with per-gene self-dependence rather than infer edges from raw cross-corre | inconclusive |
| H2 | 1 | hypothesis | Each gene's current expression has a repeatable self-dependent component in its next-step increment, even when cross-gene terms are omitted. · predicts: A separately fitted affine ΔGi versus Gi model, trained on two recordings, achieves pooled leave-one-recording-out change R² above 0.02. · refines  | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: pooled delta R2=-0.4125918; model SSE=7.59222 vs persistence SSE=5.37467 | refuted |
| H3 | 1 | hypothesis | A recording-invariant constant drift in the expression variables does not generalize; the zero-increment persistence forecast is safer than estimating per-gene mean drift. · predicts: The pooled leave-one-recording-out delta R² for per-gene constant-mean increment predictions is below zero. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: pooled delta R2=-0.00032658; mean-drift SSE=5.37643 vs persistence SSE=5.37467 | supported |
| D2 | 1 | decision | The persistence submission scored -0.0041 on validation, essentially at the zero-change reference and far better than the supplied VAR(1) reference. With no positive held-out evidence for state-dependent models and no intervention labels identifying direct edges, retain the conservative empty graph  | inconclusive |
| O2 | 2 | observation | The supplied report shows 3 training recordings and 1 validation recording, each 21 samples from t=0 to 1000 at 50-unit spacing, with 10 normalized-expression variables and no missing values. Within-recording lag-1 autocorrelations vary greatly by gene and recording; several large lagged cross-corre | inconclusive |
| H4 | 2 | hypothesis | Strongly regularized self-state effects contain enough reproducible signal to improve one-step change prediction beyond persistence across perturbation recordings. · predicts: A per-gene ridge model using only its current expression, with fixed alpha=1000 and an intercept, will yield positive pooled | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: alpha=1000; pooled LOO delta R2=-0.000141436058239; model SSE=5.37543361424 versus persistence SSE=5.37467344162. | refuted |
| D3 | 2 | decision | Retain the empty graph and zero-change model. The earlier recording-held-out constant-drift test and the current fixed self-only ridge test both fail to improve on persistence; in particular the new fixed-alpha model is essentially persistence and has negative cross-recording delta R². This is a con | inconclusive |

Sessions: [s01](20261204-133218-study-biology-structured-5865-c003-five-systems-fresh-r0/s01.md) · [s02](20261204-133218-study-biology-structured-5865-c003-five-systems-fresh-r0/s02.md)

## The agent's notes at the end

```
Episode 1 lessons and next steps:

- This is a very small sample for causal or dynamical identification: only three training perturbation trajectories, each 21 points. Extreme lagged correlations are not sufficient evidence for an edge because common perturbation timing can drive them.
- Leave-one-recording-out checks were useful and falsified two plausible models: full-state ridge regression of increments (R² −0.609) and self-only affine increment models (R² −0.413). A constant per-gene drift was essentially neutral but slightly worse than persistence (R² −0.000327). The persistence submission scored −0.0041 on validation, versus the given VAR(1) score −1.8144.
- In the next run, preserve recording boundaries, establish a persistence baseline, and evaluate every model by holding out whole recordings. Try only tightly regularized models with genuinely out-of-recording support. If perturbation identities or intervention labels are available, use them to compare responses and distinguish direct effects from indirect paths; otherwise leave uncertain edges out and state the limitation.
- Keep `report.py`, `test_h1.py`, `test_h2.py`, and `test_h3.py` as templates for data reporting and transparent held-out tests. Avoid interpreting a null predictive result as evidence of a null causal network.
```
