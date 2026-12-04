## Strategy
- Begin with a reproducible data-report script: lengths by recording, units/time step, missingness, ranges, within-record autocorrelation, and lagged cross-correlations. Keep transitions strictly within recordings.
- With only a few short recordings, treat pooled lag correlations as screens, not edge decisions; temporal perturbations create shared trends and confounding. Distinguish direct conditional effects from prediction throughout.
- For predictive claims, compare a small, prespecified driver set against a target-history/time baseline using leave-recording-out folds; reserve a genuinely unused recording for confirmation where possible. Label candidate screening/selection and winner optimism. Prediction gain does not decide causal existence or absence.
- For existence claims, state the conditional effect and controls, use error-controlled inference over screened/tested pairs, and seek independent recording or intervention confirmation. A joint/maximum result is not evidence for every listed pair. Non-significant or low-R² prediction is not evidence of no edge.
- Study interventions and change points as a distinct evidence class; separate response to a perturbation or its removal from a directed gene-to-gene edge. Account for recording-level sample size and lack of controls.
- Fit small, regularized increment models; use persistence and simple baselines. Check multi-step rollout, push stability, equation term count, and graph coverage before submitting. Do not mistake a good fit or algebraic term for causal evidence.
- Validate graph JSON pair count (for 10 variables, 90 non-self ordered pairs) and avoid self-links unless specifically intended. If absences have not been tested, rank all unresolved pairs rather than silently omitting them.

## Findings
- DREAM4 dataset has 3 training recordings and 1 validation recording, each 21 points at 50 s; 60 train transitions, no missing values. Common trends and autocorrelation make causal attribution difficult.
- H1/H3: G1→G5 and G7→G3 carry predictive information beyond target level and quadratic time in held-recording training prediction; both showed positive gain on the sole validation recording. This supports prediction only; direct causal edges remain unresolved.
- H1 also included G2→G8, which did not improve held-recording prediction. That is not a tested causal absence.
- H2: G1's first sampled increment after the stated 500 s perturbation removal exceeded its prior increment by an average 0.3095 expression units in the three train recordings. This was exploratory and descriptive; it does not establish an edge.
- No graph pair's direct conditional existence or absence has been decided. Other pairs remain untested.
- Ridge one-step prediction submission scored -1.5571 validation change R², versus the provided VAR reference -1.8144. Training check showed 0.417 one-step and 0.623 10-step rollout change R²; pushes were moderate at 1 SD but a 3 SD push moved up to 1.64 data ranges. These are forecasting/check outcomes, not causal validation. The submitted graph had an avoidable self-pair count defect (100 entries rather than 90).
