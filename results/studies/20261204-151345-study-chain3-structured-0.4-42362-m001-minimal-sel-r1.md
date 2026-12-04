# Study: chain3 · `20261204-151345-study-chain3-structured-0.4-42362-m001-minimal-sel-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0466 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | 100% / 36% | 0.169 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.165 |
| SINDy (equations, model) | – | 100% / 14% | 0.168 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.246 | 0.169 | 1.000 | 100% / 27% | The main predictive interactions are reciprocal s1↔s2 and s2↔s3. The degree-2 polynomial one-step transition model is fit on training data; conditional leave-one-recording-out screening finds negligible incremental contr |
| 2 (chosen) | 2 | 0.252 | 0.169 | 1.000 | 100% / 36% | The system is best represented over the observed range by a quadratic one-step increment model. Conditional recording-held-out screens support reciprocal s1↔s2 effects and s2↔s3 effects; s1↔s3 directions are practically  |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (6 supported, 1 refuted), 7 tests, 1 decisions; 145 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings ×2500 samples; validation 2 ×2500. No missing values; dt=0.1 throughout. All states dimensionless and positive. Train ranges s1 [1.070,3.763], s2 [0.0763,2.410], s3 [0.658,2.685]; validation broader (s1 0.079–5.033, s2 0.001–3.861, s3 0.001–2.690). Within-recording | inconclusive |
| H1 | 1 | hypothesis | s1 and s2 have direct effects on each other's dynamics, beyond self-dependence and s3. · predicts: In a one-step-change equation, adding the source's linear and source×target terms to a self+other-state polynomial model will reduce held-out-recording squared error for each direction by at least 1% r | inconclusive |
| T1 | 1 | test | tests H1 with `edge_test.py`: LO-recording-out relative SSE reductions: s1→s2=0.132108, s2→s1=0.272019; minimum=0.132108. | supported |
| H2 | 1 | hypothesis | s2 directly affects s3 dynamics, beyond s1 and s3 self-dependence. · predicts: Omitting s2 from a degree-2 state polynomial for Δs3 will worsen leave-one-recording-out training prediction; relative SSE reduction exceeds 1%. | inconclusive |
| T2 | 1 | test | tests H2 with `edge_test.py`: LO-recording-out relative SSE reduction for s2→s3=0.059944 (threshold 0.01). Other screening reductions: s1→s3=0.000334, s3→s1=0.000142, s3→s2=0.066880. | supported |
| H3 | 1 | hypothesis | s1 has negligible direct predictive contribution to s3, and s3 has negligible direct predictive contribution to s1, conditional on the other measured states. · predicts: For each direction, excluding the source changes leave-one-recording-out degree-2 transition prediction by less than 1% in relativ | inconclusive |
| T3 | 1 | test | tests H3 with `edge_test.py`: Maximum LO-recording-out relative held-out SSE reduction among s1→s3 and s3→s1 was 0.000334; individual reductions 0.000334 and 0.000142. | supported |
| H4 | 1 | hypothesis | s3 directly contributes to s2 dynamics, beyond s1 and s2. · predicts: Adding s3's degree-2 features to a transition model for Δs2 reduces LO-recording-out SSE by more than 1%. | inconclusive |
| T4 | 1 | test | tests H4 with `edge_test.py`: LO-recording-out relative held-out SSE reduction for s3→s2=0.066880. | supported |
| H5 | 2 | hypothesis | Ridge regression with standardized features and penalty alpha=0.01 yields at least a 2% reduction in aggregate leave-one-recording-out SSE versus quadratic OLS. · predicts: The aggregate relative LO-recording-out SSE reduction (OLS SSE minus ridge SSE, divided by OLS SSE) exceeds 0.02. | inconclusive |
| T5 | 2 | test | Fold-standardized quadratic ridge with alpha 0.01 was effectively identical to OLS in three-fold held-recording-out prediction; the preregistered meaningful improvement was not observed. | refuted |
| H6 | 2 | hypothesis | For s2→s3, each of the three held-recording-out folds has relative SSE reduction greater than 0.01 when adding s2 polynomial features conditional on s1 and s3. · predicts: The minimum over held-out recordings of relative SSE reduction from including s2 in s3's quadratic transition regression exceeds | inconclusive |
| T6 | 2 | test | The s2→s3 contribution replicated with positive predictive improvement in every held-recording-out fold; the weakest fold reduction was 5.55%, well over the 1% criterion. | supported |
| H7 | 2 | hypothesis | The graph-consistent quadratic model omitting all s3-dependent terms from s1 dynamics and all s1-dependent terms from s3 dynamics increases LO-recording-out SSE by less than 1%. · predicts: (structured SSE − full SSE) / full SSE is below 0.01 across pooled held-out transitions and targets. · refines | inconclusive |
| T7 | 2 | test | Imposing the H3 omissions costs only 0.016% of pooled held-recording-out SSE, below the preregistered 1% bound. This supports building an equation model aligned to the screened graph. | supported |
| D1 | 2 | decision | Keep a quadratic increment model, but enforce the H3 practical absences in s1 and s3 equations: the training-only LO-recording-out test found only a 0.016% SSE cost. Retain all four positively screened cross-directions and update confidence in s2→s3 with its foldwise replication. Disregard weak ridg | inconclusive |

Sessions: [s01](20261204-151345-study-chain3-structured-0.4-42362-m001-minimal-sel-r1/s01.md) · [s02](20261204-151345-study-chain3-structured-0.4-42362-m001-minimal-sel-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes — chain3

## Evidence and current submission
- Data: 3 train and 2 validation recordings, each 2500 points, dt=0.1, no missing values. Validation explores more extreme states than train.
- Observation script `report.py`: autocorrelation is high; lagged correlation alone is confounded by persistence.
- H1/T1: degree-2 transition model leave-one-recording-out omission screen supports reciprocal predictive contributions s1→s2 and s2→s1 (relative SSE reductions 0.1321, 0.2720).
- H2/T2: s2→s3 contribution reduction 0.05994. Also screened s1→s3=0.000334.
- H4/T4: s3→s2 reduction 0.06688.
- H3/T3: maximum of s1→s3 and s3→s1 reductions was 0.000334, below the preregistered 0.01 practical threshold. This is limited to the degree-2 predictive screen / recorded ranges, not proof of universal causal absence.
- Submitted `graph.json`, `equations.json`, `model.py` with a quadratic one-step Δ-state regression (derivative coefficients in equations.json are fitted Δ coefficients divided by dt). Validation one-step R²=0.2457, above VAR(1) reference 0.1639.
- The full degree-2 one-step model had much better validation R² than degree 1 (0.2457 vs 0.1639), while degrees 3 and 4 generalized poorly (degree 3 avg 0.0971, degree 4 avg -1.016). Validation exposes a broader range, so avoid high-degree extrapolative fits.

## Next episode agenda
1. Build on H1–H4, don't restart. If another submission is available, first run `check` on current files for rollout and push stability; the episode ended before this could be done.
2. Keep degree 2 as baseline; inspect shrinkage/regularization or stability constraints and compare against current validation performance only through permitted submission feedback.
3. Investigate whether a lower-complexity interaction structure retains performance; use whole-recording held-out validation, and be alert to training/validation range shift.
4. Treat edge omissions as conditional predictive screening, not intervention-level causal proof. Consider a nonlinear or smooth conditional screen for the two weak directions if budget allows.
```
