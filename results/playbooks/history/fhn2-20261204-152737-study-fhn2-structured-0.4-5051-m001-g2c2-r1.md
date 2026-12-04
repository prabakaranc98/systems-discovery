## Strategy

- Begin with the data report once; preserve recording boundaries when computing lags, differences, folds, or resampling.
- For noisy, strongly autocorrelated trajectories, compare conditional derivative-prediction models using leave-one-recording-out validation. This is more informative than in-sample fits and reduces leakage between adjacent observations.
- For existence claims, pre-register the statistic and threshold before testing. Use paired contiguous-block bootstrap (100 samples worked here) rather than treating every time point as independent; apply multiplicity correction when screening several directions.
- Use structured, scientifically motivated bases before broad interactions. Compare gains on held-out recordings; interaction-rich models can add unstable coefficients without improving prediction.
- Fit coefficients on pooled training recordings only after selecting a defensible structure. Keep equation coefficients and `model.py` synchronized, then run the truth-free rollout/stability check before submission. Report validation feedback only as prediction evidence, not graph verification.
- Cautions: three independent recordings provide limited inferential power; block bootstraps do not create more independent runs. Conditional predictive gains are not proof of direct causation, and failure to detect a small effect is not proof of exact zero. Leave uncertain links provisional and avoid omitting untested pairs from the graph.

## Findings

- Dynamics are well predicted by two locally FHN-like activator/recovery pairs: activators have cubic self-response and recovery feedback, while recoveries depend on their local activator and recovery. Evidence: H1 and H3 supported by leave-one-recording-out tests; the sparse structured model had training-only 10-step rollout change R² 0.908.
- The two activators have reciprocal predictive coupling. Evidence: H2 supported by conditional held-out derivative prediction with block-bootstrap bounds.
- Six other cross-pair inputs (a1→b2, b1→a2, b1→b2, a2→b1, b2→a1, b2→b1) did not materially improve conditional held-out prediction. Evidence: H4 supported; the maximum Bonferroni block-bootstrap upper bound on incremental R² was 0.000329, below the pre-registered 0.01 threshold. This does not establish exact zero causal effects.
- Pooled structured OLS coefficients produced validation one-step change R² 0.5632, compared with 0.5503 for the earlier rounded-coefficient submission and 0.3142 for the linear VAR(1) reference. This supports predictive adequacy, not independent confirmation of the graph.
