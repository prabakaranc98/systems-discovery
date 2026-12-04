# Study: biology · `20261204-152707-study-biology-structured-0.4-5055-m001-g2c1-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0538 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.586 | – | -0.120 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.117 | -0.120 | 0.586 | – | The data support a weak, regularized linear state-to-increment prediction model that beats persistence across held-out training recordings. Lagged correlations and coefficient magnitudes are not treated as identified cau |
| 2 | 2 | 0.117 | -0.120 | 0.586 | – | Dynamics are only weakly identified from three short perturbation trajectories. A strongly regularized unstandardized linear predictor of expression changes has modest whole-recording predictive value (H1); own-gene-only |

## Discovery trace (lab notebook)

1 observations, 3 hypotheses (2 supported, 1 refuted), 3 tests, 2 decisions; 169 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | data/train.csv: rows=63, recordings=3, variables=10, times=0..1000 by 50, units=normalized expression; missing=0
lengths: 21,21,21
ranges: G1=0.0653..0.8290; G2=0.0000..0.1891; G3=0.1936..0.5713; G4=0.3495..0.7964; G5=0.0912..0.7355; G6=0.2333..0.6962; G7=0.0787..0.6791; G8=0.0876..0.8620; G9=0.5479 | inconclusive |
| H1 | 1 | hypothesis | A strongly regularized linear state-to-increment predictor contains reproducible predictive information beyond persistence across recordings, even though the recording-specific perturbations limit causal interpretation. · predicts: Leave-one-recording-out pooled R² of ridge prediction of one-step ch | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: mean_r2 0.07630136371982384; per_gene_r2 0.051475 0.023486 0.139559 0.068495 0.216106 -0.032245 0.057516 0.063262 0.088748 0.086611 | supported |
| D1 | 1 | decision | The initial cross-recording prediction test supports only a small joint linear effect (mean held-out R² 0.0763); the dense unregularized/weakly shrunk models are unstable. With only three training recordings and potentially distinct perturbations, I will avoid asserting individual causal edges based | inconclusive |
| H2 | 2 | hypothesis | A ridge predictor trained on standardized state variables provides reproducible one-step change prediction beyond persistence across the three training recordings. · predicts: The pooled leave-one-recording-out mean per-gene R² for predicted changes will exceed 0.01. · refines H1 | inconclusive |
| H3 | 2 | hypothesis | A strongly regularized own-gene-only linear increment predictor contains reproducible predictive information across recordings, without relying on cross-gene associations. · predicts: Its pooled leave-one-recording-out mean per-gene change R² will exceed 0.01. · refines H1 | inconclusive |
| T2 | 2 | test | tests H2 with `test_h2.py`: mean_r2=-1.3230242488555701; per_gene_r2=-0.532101 -0.050498 -0.614190 -0.538763 -0.288209 -5.906654 -1.930557 -3.450589 0.074768 0.006551 | refuted |
| T3 | 2 | test | tests H3 with `test_h3.py`: mean_r2=0.06936407130384181; per_gene_r2=0.036872 0.036287 0.113278 0.065538 0.040326 0.055600 0.087888 0.046245 0.105774 0.105831 | supported |
| D2 | 2 | decision | The standardized ridge candidate catastrophically overfit in whole-recording holdout, while both the original unstandardized all-gene ridge (H1) and a separate own-gene-only ridge (H3) showed modest positive predictive value. Keep the original unstandardized alpha=1 model, which also yielded the pri | inconclusive |

Sessions: [s01](20261204-152707-study-biology-structured-0.4-5055-m001-g2c1-r0/s01.md) · [s02](20261204-152707-study-biology-structured-0.4-5055-m001-g2c1-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes — DREAM4 10-gene expression system

## Findings and evidence
- Data: 3 training recordings and 1 validation recording, 21 samples per recording (t=0..1000 at 50-unit spacing), no missing observations. Expression is normalized. The trajectories are highly heterogeneous; validation autocorrelations differ substantially from training for several genes.
- A pre-registered leave-one-recording-out prediction test (H1; ridge regression of one-step increments on the ten current expression levels, alpha=1) gave mean per-gene R² = 0.076301 versus persistence. Supported as a modest predictive result, but only 3 recording folds and not evidence of direct causal edges.
- A dense, unregularized/weakly regularized VAR-like model performed very poorly under held-out recordings in exploration. More complex polynomial fits were highly unstable. Shrinkage was important.
- Submitted model: ridge fit of increments, translated to the one-step predictor. Submission #1 achieved validation one-step change R² = 0.1175 (given VAR(1) reference: -1.8144). Training checks reported 1-step change R²=0.186, 10-step rollout R²=0.551, max 10-step movement after 1 SD push = 0.80 data ranges, after 3 SD = 1.47 ranges.
- Graph is not identified. The large raw lag correlations (e.g. G1(t)->G5(t+1)=-0.934 and G7(t)->G3(t+1)=0.608 in training) can reflect perturbation/trajectory confounding. All 90 directed pairs were retained and ranked by ridge coefficient magnitude; none were experimentally established, and no absences were asserted.

## Next episode
- Start from this notebook and inspect the new brief/data, not by assuming the same perturbations. Check whether more recordings or intervention labels are available.
- Keep the report's within-recording handling (never difference across recording boundaries).
- Compare the current ridge baseline using recording-level cross-validation; try sparse or target-specific models only if they improve held-out-recording prediction. Seek an intervention/perturbation design or repeated condition evidence before interpreting coefficients as causal edges.
- Check rollout/stability before submission and use the remaining submission strategically. Treat validation score as an overall prediction score, not graph validation.

Episode 2: Tested standardized ridge (alpha=1) by held-out recording; performance collapsed to mean gene R²=-1.323, likely because scaling altered effective shrinkage. Own-gene-only ridge had modest positive LOO R²=0.0694. Retained unscaled all-gene alpha=1 ridge and its 0.1175 validation R²; check rollout stable. Graph is coefficient ranking only, with all 90 pairs listed and no established absences.
```
