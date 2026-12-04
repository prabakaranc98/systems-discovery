## Strategy
- First produce a scripted data report (per-recording lengths, ranges, missingness, autocorrelation and lagged correlations). Difference within recordings only; never cross recording boundaries.
- With few short trajectories, use leave-one-recording-out validation rather than random timepoint splits; autocorrelation and perturbation-induced covariate shift make random splits overconfident.
- Start from persistence (predict zero change). Fit simple linear Δ models only as a comparison. In this run global OLS greatly overfit; ridge regularization helped, but choosing λ from the same three folds is optimistic. Use nested/blocked validation if tuning, and fold-local scaling.
- Run the truth-free check before submitting: inspect training one-step change R², rollout, and push stability. A small cross-validation gain does not excuse a strongly negative training diagnostic or divergent rollouts; simplify/shrink if needed.
- Do not infer causal edges from raw lagged correlations or unstable multivariate coefficients in tiny, noisy, perturbed data. Test edge claims with controlled, error-aware methods; list unknown edges rather than claim their absence. Rank untested pairs only as exploratory screening scores.
- Record every hypothesis before testing and clearly note model-selection bias, serial dependence, shared trends and limited independent recordings.

## Findings
- Three training recordings (21 samples each) and one validation recording (21); normalized expression values sampled at 50-unit intervals, no missing entries. Per-recording temporal and lagged correlations varied substantially.
- Global OLS state-to-change prediction was poor under leave-one-recording-out: aggregate change R² -1.683 (refuted H1). Strong ridge λ=100 had one negative fold (refuted H2). A ridge λ=300 exploratory fit gave positive held-recording R² in all three folds, minimum 0.0376 (supported H3), but this setting was selected after a sweep.
- The λ=300 model's truth-free check was poor (one-step change R² -0.211; 10-step -5.143; large pushes unstable). Episode-1 submission was changed to persistence as the safer prediction baseline. No network edges are established; graph scores are exploratory, and zero equations are a conservative fallback rather than inferred biology.

### Episode 2 evidence
- Replicated the held-recording result with a second baseline: at fixed λ=300 the ridge model reduced SSE against the training-fold constant-change predictor by 3.93–4.42% in each held recording (H4).
- Tested against the task-aligned zero-change baseline: fractional held-recording SSE reductions were 3.88%, 4.39%, and 3.95% for λ=300 (H5), and 1.44%, 1.90%, and 2.26% for λ=1000 (H6). Both tested settings beat persistence in all three folds, though these are short, autocorrelated trajectories and λ choices are not independent of prior exploration.
- Chose λ=1000 for the submitted linear change model because it is more shrunken while retaining positive held-recording scores. Truth-free diagnostics were one-step R² -0.019, 10-step R² -1.642, with 1/3 SD pushes moving up to 1.28/1.69 data ranges. Submission #1 scored validation one-step R² 0.0009, essentially persistence and far better than the stated VAR reference -1.814.
- No edge-specific hypothesis was tested; all ordered pairs remain in graph.json as exploratory ridge-coefficient rankings, with no omissions. The equations are regularized pooled linear Δ fits, not established biological regulatory laws.

