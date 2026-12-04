# Study: grid · `20261204-133223-study-grid-structured-5856-c003-five-systems-fresh-r0`

Experiment E007 · harness agent-study 0.3.2 · model `gpt-6-luna` · 2 episodes · $0.0515 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.997 | 60% / 31% | 0.574 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.587 | 0.574 | 0.997 | 60% / 31% | Phase angles obey the kinematic identity d(phi_i)/dt = w_i - w1. Frequency increments are best predicted here by a train-fitted linear state regression; held-out tests support predictive utility of structured pairwise si |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (3 supported, 2 refuted), 5 tests, 1 decisions; 170 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Report on train.csv: 12,000 rows, three separate 4,000-sample recordings (200 s each, 0.05 s interval), columns recording,t,w1..w5,phi2..phi5, no missing values. w units are unspecified; phi are radians per task. Across recordings w ranges roughly -1.51 to 1.45 and phase ranges roughly -1.21 to 0.58 | supported |
| H1 | 1 | hypothesis | For each i=2..5, the phase derivative is w_i - w_1 (phase referenced to bus 1), with no additional phase-state forcing. · predicts: Across complete held-out recording(s), delta(phi_i)/0.05 predicted by w_i-w_1 has R² > 0.95. | supported |
| T1 | 1 | test | The imposed relative-angle kinematics accurately predict validation phase increments. | supported |
| H2 | 1 | hypothesis | Changes in all five frequencies are explained materially better out of sample by damping plus pairwise sine phase coupling than by damping alone. · predicts: A train-fitted model using -D_i*w_i and symmetric K_ij*sin(phi_j-phi_i) reduces validation squared frequency-increment error by at least 20% r | supported |
| T2 | 1 | test | The pooled swing model shows a modest but consistent-looking validation advantage over damping-only, narrowly clearing the preregistered threshold. | supported |
| H3 | 1 | hypothesis | The unrestricted per-target sine-coupling model generalizes materially better than the symmetric pairwise-coupling model. · predicts: Validation SSE for frequency increments is at least 5% lower for unrestricted couplings. · refines H2 | supported |
| T3 | 1 | test | Unrestricted target-specific sine couplings provide essentially no validation gain over symmetric couplings; symmetry is more economical and consistent with physics. | refuted |
| H4 | 1 | hypothesis | A linear VAR-style regression on all current states gives substantially better held-out frequency-increment prediction than the symmetric swing model. · predicts: Mean frequency-increment R² across w1..w5 improves by more than 0.03 on validation. · refines H2 | supported |
| T4 | 1 | test | The linear state regression improves held-out frequency-change R² over the structured swing predictor by about 0.057 on average. | supported |
| H5 | 1 | hypothesis | A linear-plus-sine model yields higher mean validation R² for frequency increments than the pure linear state model. · predicts: Mean frequency-increment R² improves by more than 0.01 across the five buses. · refines H4 | supported |
| T5 | 2 | test | The hybrid sine-plus-linear model is essentially tied with the linear model; the tiny gain does not meet the registered +0.01 criterion. | refuted |
| D1 | 2 | decision | Use the simpler train-fitted linear increment model for the submitted predictor rather than the hybrid: the registered hybrid improvement was only 2.4e-5 mean R², far below the +0.01 criterion, and extra nonlinear terms are not justified. Keep the exact phase kinematic identity. Treat any frequency  | inconclusive |

Sessions: [s01](20261204-133223-study-grid-structured-5856-c003-five-systems-fresh-r0/s01.md) · [s02](20261204-133223-study-grid-structured-5856-c003-five-systems-fresh-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes — five-bus power network

- Data report: train has three independent recordings of 4,000 samples each at 0.05 s; validation has two. No missing values; frequency units are not specified, phase angles are radians. Per-recording transitions are essential: never difference across recording boundaries.
- H1 supported: on 31,992 validation phase increments, fixed `Δphi_i = 0.05*(w_i-w1)` achieved R² 0.9891 (RMSE 0.00260). This is a very useful physics constraint.
- H2 supported but marginal: symmetric swing form `dw_i/dt = -D_i*w_i + Σ_j K_ij sin(phi_j-phi_i)` reduced held-out frequency-increment SSE to 0.79164 of damping-only (R² 0.2172 vs 0.0111). Interpret cautiously; noisy derivatives and shared trajectories make edge-level claims weaker than the overall improvement.
- Fitted symmetric K values were repeatable across all five recordings (three train/two validation): for pairs (12,13,14,15,23,24,25,34,35,45) approximately (1.2,-0.8,1.6,-0.5,2.3,1.5,0.7,1.4,0.8,0.5). The negative estimates for 13 and 15 are surprising for ordinary positive line susceptances; do not automatically declare a physically conventional complete network.
- H3 (unrestricted directional sine couplings give >=5% validation SSE gain) refuted: unrestricted/symmetric SSE ratio 0.99976. Added degrees of freedom barely help.
- H4 supported: linear regression of each Δw on all current states improved mean held-out frequency R² by 0.0566 over the symmetric swing model (about [0.200,0.351,0.247,0.319,0.210] vs [0.094,0.340,0.237,0.271,0.101]). This is predictive, not causal evidence.
- An exploratory hybrid (linear state plus per-target phase sine differences) did not materially improve over linear VAR: mean frequency R² difference only 0.000024 on validation. Phase relation dominates the total one-step score; combined approximate average R² is ~0.587, close to the given VAR benchmark 0.588.
- H5 was registered but not formally recorded as a test before episode end. It did not meet its preregistered +0.01 improvement criterion (observed difference ~0.000024). Don't cite it as supported.
- Files graph.json/equations.json/model.py were generated for a hybrid one-step predictor; graph is a cautious modeling proposal, not experimentally identified topology. Revisit sparse edge tests and inspect graph/equation consistency before finalizing future submissions.
```
