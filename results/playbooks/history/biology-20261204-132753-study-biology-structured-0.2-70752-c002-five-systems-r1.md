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

## Episode 1 follow-up
- Submission with four raw cross predictors (G7→G3, G1→G4, G1→G5, G9→G10), self cubic powers, target-wise ridge alpha=1 scored validation R²=0.1280. The four-term feature mapping fits substantially better than interaction products: test_raw.py reproduced the earlier raw-source LOO scores (five terms [0.1651,0.1267,0.1494], four [0.1645,0.1262,0.1477]); own-only was [0.1327,0.1005,0.1077].
- Alpha grid LOO: alpha=0.1 mean 0.1471 vs alpha=1 mean 0.1462, but alpha=0.1 folds were less consistent ([0.2728,0.1043,0.0640] vs [0.1645,0.1262,0.1477]); zero/small and large penalties were unstable/poor. Retain alpha=1 for robustness; no evidence warrants using remaining submission for a tiny LOO gain.
- This modest positive validation score is predictive, not causal validation. Keep the four cross-links low-confidence and omit G2→G4. Model file predicts discrete 50-unit increments; equations.json reports increments divided by 50 as derivatives.

## Recommended next-run workflow
1. Start with `test_raw.py`'s grouped-by-recording protocol; the cross predictors in this dataset are raw source state terms, not source×target products. Use script-level reproduction before changing terms.
2. The reference fit uses per-target columns `[1, own, own², own³]` plus only the relevant raw source variables, ridge alpha=1, and within-recording one-step increments. The four-term variant has an observed validation R²=0.1280.
3. Alpha=0.1 had nearly identical LOO mean to alpha=1 but much more uneven folds; extreme penalties and no regularization performed poorly. Prefer alpha=1 unless a future test demonstrates a clear, repeatable gain.
4. Avoid claiming causality from these observations. Cross-links G7→G3, G1→G4, G1→G5, G9→G10 have low confidence only; G2→G4 is omitted because its ablation changed LOO mean by less than 0.001. The four-link selection is for prediction.
5. Next, prioritize reproducibility and a limited, prespecified robust model comparison rather than tuning on the lone validation trajectory. Seek independent perturbation metadata or more recordings for causal identification. The candidate is modestly predictive, not a recovered mechanistic DREAM4 network.
