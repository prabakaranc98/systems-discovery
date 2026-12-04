# Study: particles · `20261204-132652-study-particles-structured-0.2-70750-c002-five-systems-r1`

Experiment E007 · harness agent-study 0.2.1 · model `gpt-6-luna` · 2 episodes · $0.0205 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 85% | 0.622 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.623 | 0.622 | 1.000 | 100% / 85% | Four particles share a damped onsite cubic oscillator acceleration with nearest-neighbor chain displacement coupling; each position is driven by its own velocity. The physical derivative equations use pooled train coeffi |
| 2 | 2 | 0.623 | 0.622 | 1.000 | 100% / 85% | Each particle follows a shared damped cubic oscillator with nearest-neighbor displacement coupling; positions are driven by their own velocities. A discrete-time position correction near 0.4 times the observed accelerati |

## Discovery trace (lab notebook)

4 observations, 2 hypotheses (2 supported), 2 tests, 2 decisions; 71 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 4,000-step recordings and validation 2; variables are eight particle positions/velocities at dt=0.05. The playbook reports a stable shared particle model: each position advances from its own velocity, while acceleration combines damping, onsite cubic restoring force, and near | inconclusive |
| H1 | 1 | hypothesis | The deterministic acceleration is shared across particles and has the local form c0 + gamma*v_i + alpha*x_i + beta*x_i^3 + k*sum_{j adjacent}(x_j-x_i), with chain adjacency; positions have kinematic updates driven by own velocity. · predicts: Pooled train coefficients should be stable in leave-one-r | inconclusive |
| T1 | 1 | test | tests H1 with `test.py`: Whole-recording holdouts (train on other 2, evaluate Δv/dt): local shared model R² = 0.2678, 0.2733, 0.2766, versus own-variable-only R² = 0.2621, 0.2668, 0.2699. Coefficients in folds were close; all-train coefficients [constant, own v, own x, own x^3, adjacent displacement | supported |
| D1 | 1 | decision | Use the parsimonious shared chain oscillator model supported by whole-recording train holdouts. Keep the observed acceleration form and chain coupling; use the train-estimated c=0.4009 correction in the discrete position predictor, while equations.json represents the physical derivatives. Do not tun | inconclusive |
| O2 | 1 | observation | Submission #1 scored validation one-step R² 0.6225, exceeding the provided VAR(1) reference 0.5231 and matching the playbook's prior result. This supports retaining the fitted physical model; no second submission is needed. | inconclusive |
| O3 | 2 | observation | Episode 2 data again contain three training recordings (12,000 rows total) and two validation recordings (8,000 rows), with 8 state variables and 0.05 s sampling; rows are grouped by recording. The prior submitted artifacts encode a shared damped cubic oscillator with nearest-neighbor chain coupling | inconclusive |
| H2 | 2 | hypothesis | The position/velocity dynamics are described by the shared local chain force in the existing model, and the position update uses an acceleration correction near 0.4 rather than the exact constant-acceleration coefficient 0.5 at sampled resolution. · predicts: Across whole-recording training holdouts | inconclusive |
| T2 | 2 | test | tests H2 with `test2.py`: Whole-recording holdouts (fit force on other two recordings) gave local-chain acceleration R² 0.26776, 0.27332, 0.27662 versus no-coupling own-variable model 0.26211, 0.26681, 0.26994. Local coefficients were stable: force coefficients [constant, own velocity, own position, | supported |
| D2 | 2 | decision | Retain the shared nearest-neighbor chain force and pooled coefficients: it beats the no-coupling alternative in all three whole-recording training holdouts, with stable parameters. Keep the train-estimated c≈0.4009 position update rather than 0.5; its held-out gain is tiny, so treat it as a minor di | inconclusive |
| O4 | 2 | observation | The submitted shared chain-force model scored validation one-step change R² 0.6225, consistent with the previous submission and above the VAR(1) reference 0.5231. No further validation-driven tuning is warranted. | inconclusive |

Sessions: [s01](20261204-132652-study-particles-structured-0.2-70750-c002-five-systems-r1/s01.md) · [s02](20261204-132652-study-particles-structured-0.2-70750-c002-five-systems-r1/s02.md)

## The agent's notes at the end

```
# Notes
```
