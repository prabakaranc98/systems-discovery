# Study: biology · `20261204-141508-study-biology-structured-0.4-90713-c006-v04-sol-r0`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-sol` · 2 episodes · $0.9236 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.523 | – | 0.004 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.056 | -0.003 | 0.523 | – | Sparse mean-reverting diagonal gene dynamics with G1-associated repression of G5, cautiously downweighted due to perturbation confounding; all nonself candidate graph edges ranked by conditional lag associations rather t |
| 2 (chosen) | 2 | 0.071 | 0.004 | 0.523 | – | Ten noisy genes exhibit predominantly self mean-reversion, with independently recording-validated but observationally confounded G1→G5 and G7→G3 cross-regulation. Dynamics use heavily shrunk diagonal ridge (penalty 100), |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (4 supported, 2 refuted), 6 tests, 0 decisions; 141 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 3 independent 21-point trajectories, dt=50 s, normalized gene expression; no missing data. Strong autocorrelation for G1/G5/G8, low G9/G10; lag correlations heavily confounded by trajectory trends and perturbation schedule. | inconclusive |
| H1 | 1 | hypothesis | A shrinkage-regularized linear dynamical drift predicts held-out recordings' changes better than persistence. · predicts: Mean held-out across-gene change R² for leave-one-recording-out ridge-on-change forecast exceeds zero. | inconclusive |
| T1 | 1 | test | tests H1 with `test1.py`: Nested LOOR ridge strengths [1000,100,100]; per-gene R2 [0.0216,0.0855,0.1131,0.0329,0.0223,-0.4058,-0.0018,-0.0927,0.0495,0.1222]; mean -0.005312. | refuted |
| H2 | 1 | hypothesis | A diagonal mean-reverting model predicts cross-recording changes better than persistence, because the multivariate linear model overfits confounded trajectories. · predicts: Mean gene-wise held-out LOOR change R² is greater than zero. | inconclusive |
| T2 | 1 | test | tests H2 with `test2.py`: Nested alpha [100,100,100], gene R² [0.0247,0.1242,0.1405,0.0576,0.0267,-0.0239,0.0545,-0.0488,0.1983,0.1938], mean 0.074758. | supported |
| H3 | 1 | hypothesis | G1 directly or indirectly influences G5's next-step change beyond G5's current value and perturbation phase. · predicts: Conditioning on current G5, removal phase, and recording intercepts, G1 has a negative coefficient in a regression of ΔG5; phase-preserving circular-shift randomization yields p<0 | inconclusive |
| T3 | 1 | test | tests H3 with `test3.py`: coefficient -0.439550 p_value 0.000050 null_quantile -0.204726 | supported |
| H4 | 2 | hypothesis | On independent held-out recordings, adding G1 as a strongly shrunken predictor of G5 change improves G5 prediction relative to self-only mean reversion. · predicts: Leave-one-recording-out improvement in G5 change R² exceeds zero. · refines H3 | inconclusive |
| T4 | 2 | test | tests H4 with `test4.py`: self_R2 0.026684 coupled_R2 0.045917 improvement 0.019233 | supported |
| H5 | 2 | hypothesis | Shrinkage of the intercept toward zero, reflecting the transient perturbation schedule, improves prediction beyond self-only shrinkage. · predicts: Average leave-one-recording-out per-gene R² change improves over the unshrunk-intercept diagonal baseline. · refines H2 | inconclusive |
| T5 | 2 | test | tests H5 with `test5.py`: baseline 0.074758 intercept_shrunk 0.074316 improvement -0.000442 | refuted |
| H6 | 2 | hypothesis | G7 adds predictive information for next-step G3 change beyond G3 expression. · predicts: Held-out G3 change R² is greater under bivariate ridge than under diagonal ridge. | inconclusive |
| T6 | 2 | test | tests H6 with `test6.py`: self_R2 0.140548 coupled_R2 0.154157 improvement 0.013609 | supported |

Sessions: [s01](20261204-141508-study-biology-structured-0.4-90713-c006-v04-sol-r0/s01.md) · [s02](20261204-141508-study-biology-structured-0.4-90713-c006-v04-sol-r0/s02.md)

## The agent's notes at the end

```
# End-of-run notes
Training is three independent 21-point time courses, 50 s spacing, with perturbation removed at 500 s; validation was never opened. Episode 1 submission scored 0.0559 validation mean per-gene change R²; episode 2 improved to 0.0715. Final model, graph and equations are in model.py, graph.json and equations.json. Final training truth-free check: one-step 0.130, 10-step 0.373; 3-SD pushes largest displacement 1.22 data ranges. LOOR diagonal shrinkage R² 0.074758, multivariate ridge -0.005312. LOOR bivariate G1/G5 improves G5 R² 0.026684 to 0.045917 (H4); separate phase- and recording-restricted permutation test found negative conditional G1→G5 association p=0.00005 (H3). LOOR G7/G3 improves G3 R² 0.140548 to 0.154157 (H6). Intercept halving worsens mean LOOR R² by 0.000442 (H5). Final fitted per-step cross coefficients G1→G5 -0.02365727, G7→G3 +0.04892472; these associations need not be direct causal interactions. Most other graph pairs are ranked but not tested. The shared perturbation and tiny number of recordings are the chief limits. Next work: more independent experiments or gene-specific interventions, control phase/time explicitly if supplied in prediction interface, replicate cross effects under interventions and compare sparse mechanistic regulatory dynamics against conservative predictive drift.
```
