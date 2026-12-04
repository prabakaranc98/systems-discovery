## Strategy
- Start with a reproducible data report: lengths by recording, sampling interval/units, ranges, missingness, within-recording autocorrelation and lagged correlations. Never difference across recording boundaries.
- With few independent trajectories, use leave-one-recording-out validation rather than random transition splits; adjacent samples leak trajectory information. Compare all models against zero-change persistence using change MSE skill, with fixed or nested-selected hyperparameters.
- Check interventions and abrupt phase changes before fitting an autonomous state-only model. Inputs/perturbations can produce nontransportable transients; separate initial, perturbation-on, and perturbation-removal transitions where design permits. A poor held-out result can reflect unseen perturbations rather than no underlying causal network.
- A standardized ridge transition model (alpha=10) failed badly in grouped CV in this setting; do not assume regularization alone solves tiny-sample, intervention-confounded dynamics. A constant change forecast is easy to evaluate as another baseline.
- Keep graph screening statistics separate from causal claims. Pooled level-to-next-change correlation ranks pairs, but shared trends, perturbations, collinearity, and autocorrelation can cause high scores. Retain all untested pairs rather than silently declaring non-edges; only omit after an explicit absence test.
- Save runnable scripts that print the exact statistics cited in the notebook. Register thresholds before running tests, preserve caveats, and leave time to create/check/submit all three model files. Use the training-only stability and rollout check, but don't mistake it for validation.
- Treat validation as final feedback only; do not tune equations or graph to it. Persistence may be preferable to an overfit predictor when grouped CV is poor.

## Findings
- Episode 1 studied a DREAM4 10-gene system. Training has three 21-point recordings, validation one, sampled every 50 units; values are normalized and no entries are missing.
- Fixed-alpha ridge prediction of ΔG from current G had leave-one-recording-out skill −0.609 versus persistence (MSE .01441 vs .00896), so it is not transportable in this test. A separate constant-Δ exploratory CV score was −0.00033 (not registered as a formal test).
- The final conservative predictor was persistence; validation one-step R² was −0.0041, versus reported linear VAR reference −1.8144. This is predictive feedback only, not mechanistic evidence.
- All 90 non-self graph pairs were ranked by weak pooled screening correlations; no edge was validated causally. Zero derivatives are a conservative fallback, not an assertion that gene dynamics are absent.

### Episode 2 update
- The registered leave-one-recording-out constant-change test gave skill −0.0003266 (MSE 0.0089607 versus persistence 0.0089578), so it did not improve on persistence. Keep an almost tied constant forecast out of the submission.
- A separate registered gene-wise linear ΔGi~Gi predictor was much worse (skill −0.413); independent per-gene slopes are highly unstable across these three recordings. This reinforces persistence for prediction, not a claim that the biological network has no edges.
- Resubmission of persistence scored validation one-step change R² −0.0041, matching the earlier submission and far exceeding the linear VAR reference (−1.814). Do not use this validation result to tune the model.
- The graph still consists solely of a pooled association ranking; no edge presence or absence is causally established. With 3 recordings and 90 candidate directed edges, preserve all candidates and label the graph provisional.
