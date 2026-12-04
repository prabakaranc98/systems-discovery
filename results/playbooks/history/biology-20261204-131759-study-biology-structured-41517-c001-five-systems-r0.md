# Playbook: DREAM4 10-gene expression time series

## Data and scoring
- Three training recordings ×21 samples and one validation recording ×21; only 60 training transitions. Keep all differences within recording. Sampling interval is 50 time units. Expression is normalized dimensionless.
- Interventions alter the trajectories, but recording identity, perturbed gene(s), and intervention phase are unavailable to the stateless `predict(X)`. Intervention shifts and common response trajectories can masquerade as network edges.
- Objective is one-step R² of predicted changes averaged over genes. Persistence scores 0, and unrestricted linear VAR is very poor (-1.814 validation in the task reference).

## Predictive candidate and evidence
- Best known validation score before episode 2: R²=0.1264 from the five-cross-term sparse cubic increment model (in-sample fit on all training transitions, ridge alpha=1 with unscaled raw feature basis). That candidate had self cubic features for every gene and cross predictors G7→G3, G1/G2→G4, G1→G5, G9→G10.
- Episode 2 grouped LOO comparison (`test_h1.py`) showed self-only vs five-term cross model per-fold centered change R²: [(0.1455,0.1778),(0.1051,0.1348),(0.1093,0.1531)], average gain 0.03527. This supports predictive usefulness of the candidate set, not causal identification.
- Ablation (`test_drop.py`) of G2→G4: full LOO fold R² [0.16513,0.12670,0.14945], ablated [0.16453,0.12621,0.14772], difference -0.00094. The edge is a negligible predictor in this tiny sample; the current workspace candidate has removed it and refit with `build_drop.py`. This four-term version has not been validated, so compare against the known 0.1264 candidate before choosing it in a future run.
- Earlier tests support sparse cubic over broad VAR or dense polynomial libraries. Self-only cubic averaged 0.1136 LOO in prior analysis; unrestricted VAR / all-gene regression overfit.

## Causal cautions and workflow
- Do not equate cross-lag correlation or LOO predictive utility with direct regulation. Gene trajectories co-move, and perturbations create shared time responses. There are only three independent training trajectories and no intervention metadata. Cross-gene links should be low confidence or omitted unless independently verified.
- A conservative output graph may be empty or contain low-score candidate links. In current files the four candidate links are scored weakly (0.2), and G2→G4 is removed. Treat graph as exploratory; equations are a predictive coarse-grained model, not the underlying DREAM4 biochemical ODEs.
- Use grouped leave-one-recording-out, report all folds and compare to self-only baseline. Avoid tuning many terms against three folds. Do not difference across recordings. Refit the selected feature specification on all training transitions for submission.
- To improve causal discovery, collect independent perturbations with identities/phase provided or direct interventional data. Otherwise prioritize robust held-out one-step prediction over claiming the exact topology.
