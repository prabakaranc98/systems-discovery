## Strategy

- Start with a reproducible report of recording lengths, ranges, units, missing values, autocorrelations and lagged correlations. Never difference between recordings.
- With noisy, highly autocorrelated time series, use increments/rates as outcomes but avoid raw finite-difference derivatives as unquestioned truth. Level correlations are confounded; evaluate predictive claims on whole held-out recordings, not random rows.
- Screen compact polynomial state libraries (constant, linear, quadratic) with pooled ridge regression. Standardize library columns using each training fold only. Compare to persistence and linear models. Use held-recording CV; with only a few runs, describe its uncertainty.
- For a candidate directed edge, ablate all library terms containing the source and measure the target's held-out prediction loss. Register the statistic and threshold before running. A predictive ablation is not proof of intervention causality; shared dynamics, collinearity, or misspecification may remain.
- Keep a script independently runnable and ensure recorded results exactly match its output. Do not report an exploratory screen as a formally tested notebook hypothesis.
- Prefer conservative shrinkage and inspect coefficients across recordings/penalties. Sparse terms are attractive but coefficients can be unstable when state variables are collinear.
- Before submit, run the truth-free `check` for rollout, stability under pushes, term count and graph coverage. Check one-step prediction separately; good one-step fit does not guarantee stable rollouts. Validation feedback is only one-step R².

## Findings

- H1: quadratic state-dependent rates predict held-out recording changes above the registered threshold. Evidence: `test_poly.py` pooled leave-one-recording-out R² = 0.19663755, above 0.19; notebook test T1 supported.
- H2: s2 contributes predictive information to s1 dynamics. Evidence: `edge_test.py` full-minus-s2-ablated held-recording R² = 0.26497385, above 0.005; notebook test T2 supported. This is predictive evidence, not an intervention result.
- The submitted quadratic ridge rate model's validation one-step change R² was 0.2458, versus the supplied VAR(1) reference 0.1639. Model equations and remaining graph relations are provisional; several edges were only screened and no rollout/stability check was completed.
