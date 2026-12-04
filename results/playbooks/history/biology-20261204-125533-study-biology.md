# Playbook: DREAM4 10-gene expression time series

## Data and objective

- Three training recordings × 21 samples and one validation recording × 21 samples; 10 genes, 50-unit spacing, only 60 valid training transitions. Do not difference across recordings.
- Perturbations are active from t=0 and removed at t=500. Recording identity and time are not passed to `predict(X)`, so a stateless predictor cannot directly condition on intervention or phase.
- The task scores one-step predicted changes. Use leave-one-recording-out (LOO), not random transition splits. Report foldwise metrics: with 3 folds, means are noisy.

## Best model and results so far

- **Known best validation score: R²=0.1264.** Current `model.py`, `equations.json`, `graph.json` are this candidate. It was submitted again during episode 3 and returned the same score.
- Candidate is a target-wise cubic increment model with alpha=1 in the unscaled basis `[G_j, G_j², G_j³, selected cross genes, 1]`. Each gene has its own cubic self-response. Add only these five selected cross terms: G7→G3, G1→G4, G2→G4, G1→G5, G9→G10. This sparse model's LOO centered change R² was [0.1651, 0.1267, 0.1494], mean 0.1471 (older test T4).
- A simpler self-cubic model at alpha=1 obtained [0.1327, 0.1005, 0.1077], mean 0.1136 (T3/T4). Full five-input model was better on all three LOO folds.
- Episode 3 compared affine models with standardized predictors: self-only ridge alpha=100 had centered per-gene LOO R² [0.094, 0.082, 0.057], mean 0.0776; all-gene affine alpha=100 mean 0.0143. Thus a weak self-only relationship is reproducible, but less predictive than the restricted nonlinear candidate.
- An exhaustive subset test found dropping G2→G4 gave mean 0.14615 vs 0.14709, with fold scores [0.1645, 0.1262, 0.1477]. Near tie, but does not establish the edge is false. No second submission was made.

## What failed / cautions

- Weakly regularized all-gene VAR(1) overfits severely (historical LOO around -1.6). Generic dense quadratic/cubic feature sets also overfit; the data cannot support many coefficients.
- Earlier playbook emphasized self-only ridge because at the time the sparse cubic cross-input tests had not been considered. Newer targeted tests support the five-input cubic predictor as the best current candidate. Feature scaling/regularization differs: the successful sparse cubic fit uses raw powers and alpha=1; do not infer it from standardized alpha=100 results.
- LOO selection over 3 recordings is itself very small-sample model selection. Cross-gene coefficients/edges are exploratory, not confirmed causal interactions. Predictive state dependence does not prove a direct regulatory edge.
- The observable series confounds intervention identity, response phase, and network regulation. There is no strong basis to claim the exact DREAM4 causal topology from these data alone.

## Recommended next run

1. Begin with the current five-edge sparse cubic candidate and reproduce its LOO scores. Keep validation R² 0.1264 as the known baseline.
2. If allowed a new submission, compare the four-edge subset (drop G2→G4) or a mild blending/shrinkage variant using training-only LOO. The tested subset is nearly tied but not better; do not assume it wins validation.
3. Keep all data grouped by recording and compare foldwise. Avoid hyperparameter searches over large feature libraries; three folds make extensive tuning unreliable.
4. Keep the graph conservative and label cross edges low confidence. An empty or self-only causal graph may be more defensible scientifically even if the sparse cross terms aid prediction.
5. Obtain additional independent perturbations / time points or direct intervention metadata before claiming causal topology.
