## Strategy

- Begin with dataset shape, recording boundaries, column order, ranges, and sampling interval. Never difference across recording boundaries.
- Follow the lab protocol: record an observation, make measurable hypotheses, write/run scripts, and record results before submitting. Cite tested hypotheses.
- For smooth, noisy systems, distinguish the equation-identification target from the score target. Long-window derivatives can reduce noise and identify latent drift, but if evaluation is one-step, also fit directly to one-step changes and evaluate predictions on one-step held-out data.
- Hold out entire recordings when comparing models. Report each target's R² and use exactly the evaluator's change target, one-step horizon, and averaging convention. Do not compare a model scored on window-averaged derivatives with a one-step model.
- Compare parsimonious domain-informed features with VAR/increment regression. For network-like systems, pairwise sine differences are a useful basis; impose candidate sparsity from stable recording-level fits. Only add dense pair, polynomial, or cross-variable terms if they improve held-out recordings consistently.
- Validate algebra and implementation: phase-rate identities, sign/orientation of pairwise sine terms, model output shape, variable order, JSON syntax, timestep scaling, and independent recording boundaries. Score the exact final `model.py` locally before submission.
- Caution: direct finite-difference targets can contain load/measurement noise. One-step coefficients may differ greatly from long-window coefficients. The former can be better forecasts without being better estimates of latent physical parameters; report this distinction.
- With a limited submission budget, reserve one submission for a tested alternative rather than submitting exploratory changes. Record a decision when choosing the final forecasting-vs-physical fit.

## Findings

- The phase dynamics are strongly supported as d(phi_i)/dt = w_i - w1 for i=2..5. Finite-difference phase derivative R² was about 0.989–0.990; the final validation phase R² values were [0.9897, 0.9890, 0.9890, 0.9886]. Evidence: H1 tests and final one-step validation checks.
- Frequency dynamics include constant injections and sparse sinusoidal phase-coupling. Recording-level sparse fits supported the bidirectional links 1–2, 1–5, 2–3, 2–4, 3–4, and 4–5, with reciprocal, sign-consistent effects. Evidence: H2 recording-level sparse tests; preserved graph in graph.json.
- For the one-step forecasting objective, direct one-sample frequency-increment fits using local sine terms and self-frequency predictors scored 0.58734 averaged across variables on validation. The frequency R² values were [0.2012, 0.3509, 0.2477, 0.3189, 0.2111], with phase identity predictions near 0.989. This nearly matches the VAR(1) reference 0.588. Evidence: `test_h6e.py`, final local verification, and submission #2.
- One-step self-frequency regression coefficients were near -0.5, unlike long-window estimates near -0.03. Treat this as a predictive short-horizon result potentially affected by noise, not established latent physics. Evidence: comparison of direct one-step and 2–20 sample fits in `test_finalfit.py` / `test_h6e.py`.
- Dense nonlinear/cross-frequency features did not yield a reliable improvement. Evidence: `test_h6.py`, `test_h6c.py`, and `test_h6d.py` leave-one-recording-out comparisons.
