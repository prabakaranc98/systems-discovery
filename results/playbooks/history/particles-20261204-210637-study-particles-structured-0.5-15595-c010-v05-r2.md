## Strategy
- Start by making a standalone data-report script that prints recording lengths, sampling intervals, missingness, ranges/units, within-recording autocorrelation, and lagged cross-correlations; record it before hypothesizing.
- Treat independent recordings as the primary cross-validation units. Never difference across recording boundaries. For dynamics, estimate derivative targets carefully and evaluate one-step state updates on held-out recordings, especially when rows within a run are autocorrelated.
- Pre-register hypotheses before running tests. For edge/existence claims, use a p-value, confidence bound, or e-value and be explicit about dependence and confounding. Do not interpret a tiny ordinary OLS p-value as fully calibrated under strong serial correlation; include controls or independent recording checks where possible.
- Use nested, parsimonious models and evaluate both prediction and complexity. Compare linear state models against physically motivated nonlinear bases; use group-held-out validation rather than random row splits. Keep the equation library compatible with the allowed terms and ensure `model.py` reproduces the fitted equations.
- Rank all variable pairs in graph.json; omit only pairs with an actual absence test. Give directly supported pairs higher scores than merely screened/unassessed pairs.
- Run `check` before submitting, early enough to leave a submission step. Examine multi-step rollout and push stability, not only one-step fit. Reserve time for one evidence-based final revision after submission feedback.
- Keep a clear notebook trail: observation first; hypothesis with pre-registered statistic and threshold; runnable test script; test record with printed numbers and alternative explanations; decision; final citations to supported hypotheses.
- For physical systems with a few independent recordings, group-held-out prediction is useful for model comparisons, but a tiny pooled-vs-individual gain is not evidence of meaningful parameter sharing. Keep distinct per-component coefficients if sharing fails the pre-registered threshold.
- Interpret push-stability diagnostics relative to the observed domain: polynomial restoring forces can diverge under very large discrete-time pushes even when rollouts and validation are strong. Report this limitation, and do not replace supported physical terms solely to stabilize implausible states.

## Findings
- Training data consisted of three independent 4,000-row recordings at 0.05 s intervals, with no missing values. Variables are four positions and four velocities; position units were unspecified.
- H1 supported a nearest-neighbor position-to-acceleration contribution: joint partial F=56.087, p=2.139e-69 after controlling each target's own position and velocities. Serial dependence may make nominal significance optimistic.
- H2 supported matched velocity-to-position kinematics: matched slopes were 0.989–0.991, joint partial F=1,010,417 (reported p underflowed to zero).
- H3 supported a nonlinear acceleration model over an all-state linear model: adding self-cubic and local sine features improved leave-one-recording-out acceleration R² by 0.20576 on average, with improvement in all 12 comparisons.
- Current best interpretation is Duffing-like particle motion with damping and local sinusoidal coupling. The fitted one-step model achieved validation R²=0.6209 on predicted changes versus a VAR reference of 0.5231. No stability/rollout `check` was performed in this episode; validate that before changing or reusing the model.


## Episode 2 update
- The four-particle chain model remained the best fit: validation R² 0.6209 versus VAR reference 0.5231. Training check gave 1-step R² 0.640 and 10-step rollout R² 0.850.
- Two refinements failed their pre-registered practical prediction thresholds: common coefficients yielded only +0.00034 held-out acceleration R² (threshold +0.005), and fitting the kinematic slope yielded +0.00010 position-change R² (threshold +0.001). Retain particle-specific force coefficients and x_next=x+0.05v.
- Graph outputs should include exactly all 56 non-diagonal pairs; diagonal self-effects belong in equations, not this graph format.
