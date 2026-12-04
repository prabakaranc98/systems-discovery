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

## Episode 1 update
- Reproduced the sparse cubic increment baseline using per-target features `[1, x_j, x_j^3]` and ridge alpha=1. With the five candidate cross terms, grouped LOO centered-change R² was [0.1422, 0.1090, 0.1302], mean 0.1271; self-only was [0.1149, 0.0920, 0.0958], mean 0.1009. Every fold improved with candidate links. This predicts utility but is not causal identification.
- Validation fit at alpha=1: sparse five-term mean R² 0.1246, self-only 0.0721. Alpha=0.5 was similar (0.1226); alpha=2 lower (0.1002). A single validation recording is weak evidence, so avoid tuning alpha too closely to it.
- Ablation of G2→G4 reduced grouped LOO mean only from 0.12713 to 0.12627 and validation score rose 0.12461→0.12610. Prefer four candidate cross predictors: G7→G3, G1→G4, G1→G5, G9→G10. Give these low graph confidence; the data have only 3 independent training recordings and perturbation responses confound edges.
- Final candidate equations use constant + own level + own cubic term, with specified cross predictors, coefficients fitted to within-recording one-step changes at ridge alpha=1. Equations are expressed as derivative coefficients by dividing per-step regression coefficients by dt=50; predict() returns X + per-step change. Verify model.py cross terms do not duplicate a self coefficient.
- Next run: submit the four-link sparse candidate to obtain the real validation feedback, compare it to the known baseline, and use grouped LOO and coefficient/recording stability before adding terms. Do not use a dense VAR; too few transitions and strong correlation make it overfit.

## Episode 2 update
- Re-ran grouped LOO for the final four-link alpha=1 model: folds [0.14177, 0.10852, 0.12850], mean 0.12627; self-only was [0.11493, 0.09200, 0.09576], mean 0.10090. Dense all-gene linear additions scored mean 0.10728, worse than sparse model. Five-link including G2→G4 gave mean 0.12713, a negligible gain; validation was 0.12461 for five-link versus 0.12610 for four-link.
- Submitted four-link alpha=1 candidate; actual one-step validation feedback was R²=0.1261, reproducing offline metric. Keep these exact model files as current best.
- Regularization refinement showed severe recording sensitivity: alpha=0.3 LOO mean 0.18257 (all folds beat alpha=1) but validation was only 0.10259; alpha=0.1 validation was 0.00663 despite LOO mean 0.16908; alpha=3 performed poorly in both. Retain alpha=1 rather than select optimistic CV alone. More recording-level data are needed.
- Current evidence supports prediction utility of sparse cross predictors, not true DREAM causal topology. Keep self effects and four candidate cross-links low-confidence, with G2→G4 excluded. Do not use the unused second submission for alpha retuning.
