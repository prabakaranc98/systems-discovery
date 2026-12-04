# Playbook: DREAM4 10-gene expression time series

## Data and score constraints
- Three training recordings ×21 samples (60 transitions), one validation recording ×21. Difference only within recording. Sampling interval is 50 time units; normalized expression is dimensionless.
- Train is complete, ranges roughly G1 0.065–0.829, G2 0.00002–0.189, G3 0.194–0.571, G4 0.349–0.796, G5 0.091–0.735, G6 0.233–0.696, G7 0.079–0.679, G8 0.088–0.862, G9 0.548–0.841, G10 0.572–0.922. Lag-1 autocorrelation is heterogeneous across genes and recordings. Perturbations begin at t=0 and are removed at t=500, but identities/phase metadata are unavailable to the model.
- Validation reports one-step R² of predicted changes. Persistence scores 0; broad linear VAR is very poor (-1.814 reference). Previous run reported 0.1264 for a five-cross-term candidate.

## What worked
- Use grouped leave-one-recording-out folds; never randomly split transitions. Self-only cubic state basis improved mean centered-change R² over self-linear by 0.0505, with gains in every fold (current `test_h2.py`). Ridge alpha=1, intercept not penalized, raw state features.
- Self-cubic plus four fixed cross predictors G7→G3, G1→G4, G1→G5, G9→G10 gained 0.0344 mean grouped-LOO R² over self-cubic, with gains in all folds (`test_h1.py`). The four-term model's first current-episode validation score was 0.1136.
- Target-specific test found G2 added predictive value for G4 on top of G4 cubic and G1: mean grouped-LOO G4 R² gain 0.00913, all folds positive (`test_h3.py`). The five-term model including G2→G4 is in the current workspace, refit on all 60 transitions, but was not validated/submitted in episode 1. Earlier episode analysis also reported the five-term candidate validation at 0.1264; repeat / verify before treating as comparable.
- Equations should use per-step fitted change converted to per-second derivative by dividing coefficients by 50; `model.py` directly adds fitted changes to the state. Use restrained regularization: broad linear VAR and dense polynomial bases overfit badly.

## What did not / causal cautions
- Pooled lag correlations and cross-feature improvements do not establish direct regulation. Unknown interventions and common response trajectories can confound; only three independent training recordings are available. One-step predict() lacks time, recording, and intervention identity.
- H1/H3 support predictive utility, not the edge's causal status. In graph output score candidate links weakly (about 0.2) or omit unsupported edges. Do not turn feature inclusion into confident causal claims.
- Previous attempt's aggregate ablation of G2→G4 looked negligible/negative, while current target-specific G4 test was positive. Metric scope matters: a single edge may help its target while barely changing all-gene average. Validate with the target metric and overall metric separately.

## Recommended next-run strategy
1. Run the data report first; pre-register one or two falsifiable grouped-LOO tests.
2. Begin with self cubic + ridge alpha=1. Test only a small predetermined set of candidate cross-gene predictors, evaluate recording-held-out, and report all folds.
3. Fit the selected model on all within-recording transitions. Compare candidate validations cautiously; validation is just one recording and should not support extensive tuning.
4. The current best practical candidate is self cubic with G7→G3, G1/G2→G4, G1→G5, G9→G10. Verify validation performance for the five-term model. For actual causal topology, obtain intervention identities and independent perturbations; existing observations cannot robustly resolve direct edges.

## Episode 2 update
- Re-ran `report.py`: data are complete (3 train recordings, one validation; 21 states each; 50 s sampling). Cross-lag correlations and autocorrelations are recording-dependent; hidden perturbations remain a major confounder.
- New grouped-LOO test H4: fixed four cross predictors G7→G3, G1→G4, G1→G5, G9→G10 improved mean per-gene centered-change R² by 0.03436 over self-cubic ridge (all three folds improved). This supports predictive utility only.
- Target-specific G2→G4 test H5 gained mean G4 LOO R² 0.00913 (positive all folds), but adding it did not improve the validation average; final graph therefore omitted it.
- Final submission used four cross predictors, per-gene self cubic regressors, ridge alpha=1.5, and derivative coefficients divided by 50 in equations. Validation one-step R² was 0.1149; only marginally above prior 0.1136 and should not be interpreted as confirmed gain due the single validation recording. The model's graph edges are weak predictive candidates, not established causal regulations.
