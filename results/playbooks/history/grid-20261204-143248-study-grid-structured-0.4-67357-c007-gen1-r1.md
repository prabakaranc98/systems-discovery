## Strategy

- First make a standalone reproducible data-report script: lengths by recording, units, ranges, missingness, lag-1 autocorrelation and lagged state correlations. Record the script and the actual printed values; the notebook checker expects the observation to reproduce its numeric report. Never difference across recording boundaries.
- Keep recordings separate for confirmation. Prefer leaving out entire recordings to prevent recording-specific leakage. For dynamics, compute within-recording increments and explicitly compare prediction of increments/next state against persistence and VAR baselines.
- Screening correlations do not establish edges. For direct-effect/existence claims, condition on relevant state variables and use error-controlled tests; account for selection/multiple comparisons and serial dependence. State exactly whether a joint claim means at least one or every edge. Predictive improvement, including held-out recording prediction, is not by itself causal evidence.
- For nonlinear systems, try physically motivated features (e.g. sine differences) as joint predictors, but assess conditioning/collinearity, recording-held-out stability and simpler linear baselines. Unstable coefficients and gains from feature selection should not be promoted to individual graph edges.
- Register hypotheses before running tests. Use test scripts that print the exact registered statistic and all reported numbers; put the script and its outputs in the test record. Check that recorded output is reproduced exactly. Separate magnitude, existence and prediction claims.
- Keep an explicit ledger of verified support, tested absence, provisional screening ranks, untested branches and competing explanations. On a later episode, carry forward that ledger and investigate a different branch or driver class before more tuning.
- Validate `equations.json` schema (target names at top level), `graph.json` coverage/ranking and model implementation. Run the truth-free `check` after final edits and inspect rollout R², pushes, term count, graph coverage. If files change after check, rerun it. Compare multi-step behavior, pushes and baselines; one-step score alone is insufficient.

## Findings

- The system data contain three 4000-row training recordings and two 4000-row validation recordings, no missing values, sampled at 0.05 s; `w` variables are Hz deviations and `phi` are radians. This comes from reproducible `report.py`.
- H1 is supported as a magnitude claim: conditional per-recording regressions found approximately -1 on w1 and +1 on the local bus frequency for each relative phase derivative; minimum signed coefficient was 0.987360 across three training recordings. This supports the tested local kinematic links only.
- H2 is supported as a prediction claim: adding the joint 10 sine phase-difference feature set improved leave-one-recording-out frequency-derivative R² by a mean 0.244560 versus current frequencies alone. It does not establish which individual phase pairs are direct causal links.
- Submitted linear VAR-style model scored 0.5880 on validation, matching the supplied VAR(1) reference. Individual bus interconnections / direct angle-to-frequency edges remain unresolved; graph scores for pairs other than the H1 links are provisional, not verified absences.

## Power-network episode 2 addendum
- H3/H5 support a replicated *group-level* conditional phase→frequency signal (full-state linear effects, recording intercepts, Newey–West 20 lags, Bonferroni 20 comparisons). They do not verify every phase-to-frequency edge or intervention causality. H4 cross-frequency conditional family failed its Bonferroni criterion and remains inconclusive, not absent.
- Keep H1's eight frequency→phase kinematic links highest-confidence; never promote H2's joint phase-sine predictive result to ten individual links. Maintain every ordered pair unless an edge-specific absence test supports omission.
- Dense VAR achieves reference one-step validation score; check rollout/push behavior as reported in notes. Prefer topology-specific sine-difference tests with recording-held-out confirmation over more one-step tuning.
