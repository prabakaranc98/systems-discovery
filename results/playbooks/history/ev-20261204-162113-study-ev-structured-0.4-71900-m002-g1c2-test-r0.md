## Strategy

- Start from the prior observation report when it exists; do not spend a new observation on the same unchanged data. Always make transitions within recordings only.
- For change-prediction benchmarks, fit ΔX directly; use recording-grouped holdouts rather than random rows. Keep model comparisons on a fixed group split and report macro-per-variable R² because targets count equally.
- Preregister a precise test criterion. Prediction improvements do not establish a causal edge or test absence. A below-threshold magnitude result must not be described as evidence of no effect.
- Low-order standardized polynomial features can be compared with a linear VAR using matched preprocessing/holdout. Avoid choosing elaborate expansions based only on one holdout; report selection optimism. Prefer simpler models when push stability is a concern.
- Keep model.py feature-generation dimensions exactly aligned with fitted coefficient arrays; a code-generation mismatch caused a non-finite check. Verify the artifact immediately after any builder/template edits.
- Use `check` iteratively, inspect the exact failed consequence, make a targeted revision, and check again before submission. Do not treat rollout or push checks as causal validation. Never submit after a failed check without fixing and rechecking where possible.
- Ensure graph.json lists each of the 42 non-self directed pairs once. Rank tested supported relationships highest, screened relationships in a middle tier, and only put absent pairs at the bottom when absence was actually tested. Avoid self-edges.
- Reserve steps for check(s) and submission. Validation feedback is only aggregate one-step R², so make each of the two submissions a deliberate model comparison.

## Findings

- The data are real electric-car telemetry sampled at 1 Hz, split into separate drives; train has 242 recordings and validation has 81. O1 reported no missing values. Do not create boundary-crossing lags.
- Supported prediction hypotheses from episode 1: current_a incrementally predicts Δspeed (heldout R² gain 0.33875), Δvoltage (0.15300), and ΔSOC (0.00004945). The SOC signal is tiny. These observational predictive relations do not prove physical causal direction.
- Episode 2 found speed's incremental contribution to Δcurrent below the preregistered magnitude threshold: +0.001374 against a >0.005 criterion. It does not establish the edge is absent.
- On one fixed grouped train holdout, linear macro ΔR² was 0.092614; degree 2 was 0.097254 (+0.004640); degree 3 was 0.100071 (+0.007457). Degree-3 and degree-2 scores may be optimistic because explored on the same holdout. Cubic check was stable at ordinary rollout and 1-SD pushes, but a 3-SD push produced 1.62 data ranges.
- Quadratic model files were intended as the final candidate; model.py feature mismatch was repaired after check failure but final quadratic check and validation submission were not completed. Treat equations, graph scores, and final model as candidate, not verified results. No episode-2 validation score is available.
