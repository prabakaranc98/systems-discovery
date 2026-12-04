# Study: biology · `20261204-143243-study-biology-structured-0.4-67365-c007-gen1-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0580 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.670 | – | -0.004 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | -0.004 | -0.004 | 0.670 | – | Three short training recordings support some reproducible observed predictive associations (not established direct causal edges): G8 predicts G2 change under the simple target/time model; G7 predicts G3 change with linea |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (5 supported, 2 refuted), 7 tests, 4 decisions; 155 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train 3 recordings ×21; validation 1×21; columns G1..G10, t sampled 50 units; no missing data. Ranges, means, SDs, within-recording lag-1 autocorrelations and lagged cross-correlations are printed by observe.py. Strong autocorrelation and common cross-lag patterns; tiny number of independent recordi | inconclusive |
| D1 | 1 | decision | Coverage plan: use distinct candidate branches rather than fit a dense VAR: screen persistent perturbation-linked trajectories (G1/G2/G8/G5), the G3/G7 branch, and G9/G10 branch. With only 3 training trajectories, early claims will be explicitly predictive associations evaluated by leave-one-recordi | inconclusive |
| H1 | 1 | hypothesis | G8 at t predicts G2's next-step change beyond G2's own current expression and a common quadratic time trend, as a useful observed predictive association; this is not a direct conditional or causal edge claim. · predicts: Leave-one-recording-out predictions from the prespecified model adding current  | inconclusive |
| H2 | 1 | hypothesis | G7 at t predicts G3's next-step change beyond G3's own current expression and common quadratic time trend, as an observed predictive association only. · predicts: Adding current G7 reduces pooled leave-one-recording-out G3 squared error by more than 5%. | inconclusive |
| H3 | 1 | hypothesis | G10 at t provides useful prediction of G5's next-step change beyond G5's current expression and a common quadratic time trend. This is a prediction claim; low gain would not establish absence of a biological edge. · predicts: Adding current G10 reduces pooled leave-one-recording-out G5 squared error | inconclusive |
| T1 | 1 | test | tests H1 with `predictive_tests.py`: Baseline OOF SSE 0.142762; with G8 0.081691; fractional reduction 0.427779 (>0.05). Supported as useful prediction in leave-one-recording-out data, not as a causal edge. | supported |
| T2 | 1 | test | tests H2 with `predictive_tests.py`: Baseline OOF SSE 0.554948; with G7 0.294781; fractional reduction 0.468812 (>0.05). Supported as useful prediction, not causal edge. | supported |
| T3 | 1 | test | tests H3 with `predictive_tests.py`: Baseline OOF SSE 0.490618; with G10 0.457051; fractional reduction 0.068418 (>0.05). Supported as useful predictive association narrowly under the registered threshold; small n and weak margin mean limited credibility, not an edge conclusion. | supported |
| H4 | 1 | hypothesis | G8 adds held-out predictive information for G2's next-step change beyond the current levels of all other nine genes and quadratic time, an observed conditional predictive claim (not a causal direct effect). · predicts: Leave-one-recording-out squared error decreases by >5% when G8 is restored to a r | inconclusive |
| H5 | 1 | hypothesis | G7 adds held-out predictive information for G3's next-step change beyond the current levels of all other genes and quadratic time; this does not identify a direct causal effect. · predicts: Leave-one-recording-out squared error decreases by >5% when G7 is added to the regularized all-other-genes bas | inconclusive |
| T4 | 1 | test | tests H4 with `conditional_prediction.py`: Conditional all-other-gene ridge baseline SSE 0.116108; adding G8 SSE 0.113598; fractional reduction 0.021619, below registered 0.05. Refuted only the pre-registered useful conditional-prediction threshold, not existence of a causal edge. | refuted |
| T5 | 1 | test | tests H5 with `conditional_prediction.py`: All-other-gene ridge baseline SSE 1.039108; with G7 SSE 0.897017; fractional reduction 0.136743 (>0.05). Supported as conditional predictive information under this model; not causal edge proof. | supported |
| D2 | 2 | decision | A distinct driver branch and a rival explanation for an existing result should be tested before further tuning of the previous predictors. | supported |
| H6 | 2 | hypothesis | G1 at time t provides useful observed prediction of G6's next-step change beyond the other nine measured expression levels and quadratic elapsed time; this is conditional prediction, not a direct causal effect. · predicts: In leave-one-recording-out ridge regression for ΔG6, adding G1 to the model w | supported |
| T6 | 2 | test | tests H6 with `branch_test.py`: baseline_SSE=1.9346089042401065; augmented_SSE=2.0582699824753883; fractional_reduction=-0.06392045336101385 | refuted |
| H7 | 2 | hypothesis | G7 retains useful conditional predictive information for ΔG3 when quadratic responses to every other measured gene and quadratic elapsed-time terms are allowed, rather than the H5 linear-control model. · predicts: Across leave-one-recording-out folds, adding linear G7 to a ridge model containing the | supported |
| T7 | 2 | test | tests H7 with `nonlinear_rival.py`: nonlinear_control_SSE=0.9629923729419504; plus_G7_SSE=0.8686376978549716; fractional_reduction=0.09798070861010501 | supported |
| D3 | 2 | decision | A parsimonious persistence baseline is preferable to the unstable dense model given the available evidence. | supported |
| D4 | 2 | decision | Persistence is stable but has limited multistep predictive adequacy; tested associations should be ranked above screening-only pairs without claiming causal graph discovery. | supported |

Sessions: [s01](20261204-143243-study-biology-structured-0.4-67365-c007-gen1-r1/s01.md) · [s02](20261204-143243-study-biology-structured-0.4-67365-c007-gen1-r1/s02.md)

## The agent's notes at the end

```
 edge existence.
- H5/T5 refines H2: G7 adds to all-other-gene/time ridge model for ΔG3, OOF SSE reduction 0.1367 (>0.05), supported as conditional predictive information. Still not causal evidence.
- All reported CV is 3-fold leave-one-recording-out, but candidate screening used the same training recordings; not independent confirmation. Autocorrelation, latent perturbation input and recording count limit claims.

## Coverage and next tests
- Distinct explored branches: G8→G2, G7→G3, G10→G5. Need preserve coverage; do not spend episode 2 only tuning these. Most of 90 pairs remain untested and should be provisionally ranked, not called absent.
- Episode 2: run `check` on current files; compare with persistence and simple regularized alternatives and revise as needed. Then explicitly explore a different driver branch (for example G1/G5 or G2/G6/G8) and a rival explanation for strong association (all measured genes, elapsed time/regime, perturbation shared causes). Seek recording-held-out or error-controlled conditional existence evidence; available data may be too small to decide. Avoid interpreting prediction gain as causal proof.
- The validation series is one recording. Use it only as final model evaluation, not as broad independent edge validation. Do not difference across recording boundaries.

# Episode 2 completion (episode 2 of 2)
## New tests and ledger updates
- D2 explicitly prioritized a distinct branch and a rival before more tuning. H6 tests G1→G6 as useful conditional prediction for ΔG6, with all other genes and quadratic time, leave-one-recording-out ridge. `branch_test.py`: baseline SSE 1.93461; with G1 2.05827; fractional reduction −0.06392, so refuted the >0.05 prediction criterion only. This is not an edge absence result.
- H7 refines H5 by allowing quadratic terms for each of the other nine states. `nonlinear_rival.py`: SSE 0.96299 vs 0.86864 with G7; reduction 0.09798, supports robust conditional prediction. Still not direct causal effect; three recordings, shared perturbations and model-selection limits remain.
## Model / graph decisions
- Original dense ridge model failed `check`: 1-step change R² −911, 10-step ≈−1.72e33, divergent pushes. Replaced by persistence, equations containing 10 zero derivatives; `check` then found 1-step R² −0.001, 10-step −0.250, no displacement under 1/3-SD pushes. Stable, but misses dynamics.
- `graph.json` lists all 90 non-self pairs. G7→G3, G8→G2, G10→G5 are elevated based on supported predictive hypotheses. All remaining pairs are provisional absolute lagged-correlation ranks, not tested presence or absence. No causal edge existence test was obtained; H4/H6 refute useful-prediction thresholds only.
- Submission #1 uses persistence and returned validation one-step R² −0.0041, near the known persistence reference 0 and far better than linear VAR(1) −1.814. One validation recording does not validate graph or causal model. No reason to use remaining submission to risk an unsupported dense model.
```
