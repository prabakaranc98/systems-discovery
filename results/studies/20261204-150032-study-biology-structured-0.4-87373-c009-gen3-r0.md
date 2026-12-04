# Study: biology · `20261204-150032-study-biology-structured-0.4-87373-c009-gen3-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0605 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.488 | – | -0.025 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | -0.872 | -2.631 | 0.623 | – | A dense ridge-linear model over normalized gene expression changes is a predictive candidate, not a causal reconstruction. G1->G5 has limited held-out one-step predictive evidence conditional on the other genes, time and |
| 2 (chosen) | 2 | 0.026 | -0.025 | 0.488 | – | Training evidence supports conditional out-of-recording predictive association G1(t) with ΔG5, replicated on a second held-out recording (H1 and H3). This remains a predictive—not identified causal—claim: shared trajecto |

## Discovery trace (lab notebook)

2 observations, 3 hypotheses (2 supported, 1 refuted), 3 tests, 6 decisions; 178 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Output of report.py: data/train.csv: rows=63 recordings=3 cols=['recording', 't', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'G7', 'G8', 'G9', 'G10'] missing=0; CSV used as-is, no native-file cleaning/alignment/codes; sorted within recording; no cross-boundary differences; expression=normalized levels, t u | inconclusive |
| D1 | 1 | decision | Use recordings 0 and 2 only to screen exploratory pairwise dynamics, reserve entire recording 1 for confirmation of a single selected candidate. Validation remains untouched. Treat all effects as predictive/conditional associations, not interventions: perturbation assignments are undocumented and on | inconclusive |
| H1 | 1 | hypothesis | G1 at t has a useful one-step predictive association with the next change in G5, conditional on current G2–G10 levels, recording phase and linear time; this is not a causal-edge claim. · predicts: On the entirely held-out recording 1, a fixed ridge model trained on recordings 0 and 2 has lower squar | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: train_rows=40 test_rows=20 features_full=12; MSE_reduced=0.008010216614388816, MSE_full=0.005155213747036537, improvement=0.002855002867352279; test_delta_mean=0.0017906999999999986, test_delta_sd=0.058641770203789044; full_R2_vs_mean=-0.4991066590659312. | supported |
| D2 | 1 | decision | H1 supports only a modest held-out predictive association, not causality. Build a candidate low-complexity linear state-to-change model from training now. Keep all untested directed pairs provisional; do not treat fitted coefficients as evidence. Use the check for rollout and push diagnostics and re | inconclusive |
| D3 | 1 | decision | Initial candidate is ridge-linear, one-step mean change R² 0.397 on training and check reports 10-step R² 0.621. Push tests moved 0.95× data range at 1 SD and 1.67× at 3 SD: extrapolation exists, but no catastrophic blow-up was flagged. It has 110 terms (intercept plus all ten genes per equation) an | inconclusive |
| H2 | 1 | hypothesis | G7 at t has a useful one-step predictive association with ΔG4 conditional on all other current expression levels, phase and linear time, as a prediction claim only. · predicts: A model trained on recordings 1 and 2 with G7 lowers held-out recording 0 ΔG4 MSE versus the otherwise identical model omit | inconclusive |
| T2 | 2 | test | Executed the pre-registered held-out-recording prediction comparison for H2. G7 inclusion worsened MSE: reduced 0.003075543717977123, full 0.0034607714860754183, gain=-0.0003852277680982952. Full-model R² against held-out mean was 0.3279789057724374. H2's registered positive-gain criterion fails; th | refuted |
| H3 | 2 | hypothesis | G1 adds useful one-step prediction of ΔG5 conditional on the other nine expression values, time, and phase on held-out recording 0, training on recordings 1 and 2. · predicts: The MSE of reduced model excluding G1 minus full model including G1 will be positive on recording 0. · refines H1 | inconclusive |
| T3 | 2 | test | Held-out-recording replication of H1 yielded positive conditional predictive gain: reduced MSE 0.01278737006806525 versus full MSE 0.007032788023936229, improvement 0.005754582044129022; full R² versus held-out mean was 0.3087877076429777. | supported |
| D4 | 2 | decision | Episode-two evidence revises the edge table: H1's G1→G5 conditional predictive usefulness replicated on a second held-out recording (H3), but remains observational and not causal. H2's G7→G4 prediction claim failed its registered gain criterion (T2), which refutes usefulness under its specified spli | inconclusive |
| O2 | 2 | observation | Training-only leave-one-recording-out ridge sweep (cv_ridge.py) found zero-baseline pooled R² of -0.8523 at alpha=5, -0.2777 at 25, +0.01575 at 100, +0.01917 at 1000, then +0.00200 at 10000. Fold-specific alpha=1000 R² values were +0.01442,+0.01896,+0.02258; alpha=100 retained strong fold variation. | inconclusive |
| D5 | 2 | decision | Based on training-only recording CV, revised candidate from ridge alpha=5 to alpha=1000, substantially shrinking all dynamic terms. The check reports 10-step change R²=.016, versus .621 for alpha=5, but 1SD/3SD pushed largest moves improve from .95/1.67× to .43/.59× data range; this is a conservativ | inconclusive |
| D6 | 2 | decision | Submission #2 used the alpha=1000 conservative model and achieved validation one-step R²=+0.0261, versus prior submission #1 at -0.872 and persistence reference 0. The score supports a useful validation prediction only; it does not validate graph edges, equations as causal laws, or intervention resp | inconclusive |

Sessions: [s01](20261204-150032-study-biology-structured-0.4-87373-c009-gen3-r0/s01.md) · [s02](20261204-150032-study-biology-structured-0.4-87373-c009-gen3-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 carryover
Data report O1 (`report.py`): 3 train recordings and 1 validation recording, each 21 points at t=0..1000, dt=50; no missingness. CSV read as-is, sorted within recording; never difference across boundaries. Expression normalized. Strong lagged correlations differ by recording (train r0 G1→G5, r1 G7→G4, r2 G8→G5), likely perturbation/trajectory confounding; don't infer causal edges from these alone.

## Evidence table
| Pair/class | Screen | Claim/data/control | Status and unresolved rival |
|---|---|---|---|
| G1→G5 | Strong lagged correlation in r0/r2 | H1/T1: prediction; fit r0+r2, hold out r1; ΔG5 on current other nine genes, linear time, t>=500 phase; standardized ridge alpha=5 | Supported predictive usefulness only: heldout reduced/full MSE=.0080102/.0051552 (gain=.0028550), but full R² vs test mean=-.499. Not identified causal. Could reflect differing perturbations, autocorrelation or shared trends. |
| G7→G4 | r1 lagged correlation .772 | H2 registered, planned fit r1+r2, holdout r0, controls other genes/time/phase | Untested. Start episode 2 by testing this unresolved pair. |
| Other ordered pairs | Broad reporting/screen only | No pair-specific confirmation or adequate equivalence test | Untested; do not call absent. |

## Candidate, consequence diagnostics, submission
Files from `build_candidate.py`: 10-state linear ridge model mapping current states to Δstate, alpha=5, fitted on 60 within-recording transitions. `equations.json` has 110 terms; graph lists all 90 ordered pairs provisionally and ranks G1→G5 highest. Coefficients are not causal evidence. `check` reported 1-step training change R²=.397, 10-step=.621, 1SD/3SD largest moves=.95/1.67× data range; no dramatic blowup but extrapolation remains. Model was submitted (submission 1) and received validation one-step R²=-.8720 (VAR(1) reference -1.8144). This score is predictive only and not evidence for edges or intervention truth.

Validation was never used for claim testing or model selection. Episode 2: first complete pre-registered H2; maintain predictive-vs-causal distinction; revisit dense-model complexity and out-of-range pushes only after the pair test, with a targeted simpler alternative/recheck if feasible. Causal graph remains unidentified because perturbation assignments and a wild-type reference are unavailable.
```
