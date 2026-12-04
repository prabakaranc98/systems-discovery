# Study: grid · `20261204-133223-study-grid-structured-0.2-5858-c003-five-systems-fresh-r0`

Experiment E007 · harness agent-study 0.2.2 · model `gpt-6-luna` · 2 episodes · $0.0436 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 93% / 93% | 0.576 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.588 | 0.576 | 1.000 | 93% / 93% | Five-bus swing dynamics with phase kinematics d(phi_i)/dt=w_i-w1. Frequency acceleration is a bus-specific load offset minus damping plus symmetric sine coupling along six edges: 1-2, 1-5, 2-3, 2-4, 3-4, and 4-5. The fit |
| 2 | 2 | 0.588 | 0.576 | 1.000 | 93% / 93% | A damped swing network with bus-specific constant injections has sparse symmetric sine coupling on buses (1,2), (1,5), (2,3), (2,4), (3,4), and (4,5). Relative phases obey dphi_i/dt=w_i-w_1; one-step phase prediction use |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (1 open, 2 supported, 1 refuted), 4 tests, 2 decisions; 139 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 recordings and 9 state variables in stated order; samples are 0.05 s apart. Initial rows show smooth phase evolution and noisier frequency evolution. Will estimate within-recording derivatives and test swing-equation structure rather than differencing across recording boundaries. | inconclusive |
| H1 | 1 | hypothesis | The phase-angle dynamics are kinematic: for each i=2..5, d(phi_i)/dt = w_i - w_1, with the relative bus-1 phase equal to zero. · predicts: Across recordings, the finite difference (phi_i[t+1]-phi_i[t])/0.05 will closely match w_i[t]-w_1[t], with a slope near 1 and small residual; explicit Euler pred | inconclusive |
| H2 | 1 | hypothesis | Frequency dynamics have swing-equation form: each bus frequency is damped and driven by a sparse set of symmetric sine couplings between its phase and neighboring bus phases, plus a bus-specific constant/load term. · predicts: A shared symmetric sine-edge regression with per-bus damping and intercep | inconclusive |
| T1 | 1 | test | tests H2 with `constrained.py`: The symmetric swing fit found six repeatable strong edges: bus pairs (1,2),(1,5),(2,3),(2,4),(3,4),(4,5), with fitted couplings 1.91–2.03. The four remaining pair coefficients were 0.00–0.12 in pooled fit, and each recording independently recovered the same six strong | supported |
| D1 | 1 | decision | Use the sparse symmetric swing model with the six stable couplings, bus-specific fitted load offsets and damping, and trapezoidal phase integration. The remaining candidate couplings are omitted because they are tiny in pooled and per-recording fits. The held-out score of the corresponding model is  | inconclusive |
| T2 | 1 | test | tests H2 with `validate_model.py`: Validation of the actual submitted model.py implementation, without differencing across recordings: per-variable one-step R² [0.2012, 0.3511, 0.2477, 0.3188, 0.2102, 0.9924, 0.9904, 0.9910, 0.9908], mean 0.58816. | supported |
| O2 | 2 | observation | The workspace contains prior-episode analysis artifacts and a playbook describing a 5-bus swing-equation fit: relative phases appear kinematic (dphi_i=w_i-w_1), and sparse symmetric coupling edges were 1–2, 1–5, 2–3, 2–4, 3–4, 4–5. That model reportedly matched the VAR reference at 0.5882 validation | inconclusive |
| H3 | 2 | hypothesis | The underlying dynamics retain the swing-network structure: frequency derivatives combine bus-specific constant injection, linear damping, and antisymmetric sine phase coupling on a sparse symmetric topology; relative phases evolve from frequency differences. · predicts: A pooled symmetric-edge regr | inconclusive |
| T3 | 2 | test | Program: constrained.py and validate_model.py. Constrained pooled fit gave bus injections [1.465,-0.467,-0.492,0.936,-1.497], damping [0.498,0.555,0.487,0.513,0.496], and candidate symmetric edge coefficients [1.926,0.005,0.115,1.971,2.025,1.900,0.002,1.887,0.076,1.978]. The six strong edges recur a | supported |
| H4 | 2 | hypothesis | Adding extra sine harmonics or relaxing the symmetric physics constraint will improve frequency prediction enough to raise the equally weighted validation score, rather than merely fitting noise. · predicts: Expanded physical/nonlinear or unrestricted feature models should improve both leave-one-tra | inconclusive |
| T4 | 2 | test | Program: explore.py. Leave-one-recording-out mean frequency R² was 0.2553 for sparse physics, 0.2533 for expanded second harmonic, 0.2542–0.2552 for unrestricted linear feature ridge candidates, and 0.2518–0.2548 for widened nonlinear models. Validation mean scores were 0.5880, 0.5871, 0.5877–0.5881 | refuted |
| D2 | 2 | decision | Retain the sparse symmetric swing equations, the six reproducible edges, and trapezoidal phase update. The additional flexible/harmonic models failed leave-one-recording-out and validation comparisons; differences were noise-level and did not beat the existing score. Preserve the interpretable topol | inconclusive |

Sessions: [s01](20261204-133223-study-grid-structured-0.2-5858-c003-five-systems-fresh-r0/s01.md) · [s02](20261204-133223-study-grid-structured-0.2-5858-c003-five-systems-fresh-r0/s02.md)

## The agent's notes at the end

```
Episode 2 learned:
- Reproduced the sparse symmetric swing model and the same six supported edges as the previous analysis. Frequency estimates were stable across recordings; the phase kinematics and trapezoidal update remain highly predictive.
- Final model scored 0.5882 validation one-step R², matching the 0.5880 VAR reference. More flexible models (all edges, second harmonics, unrestricted linear/sine features with ridge) did not help generalization.

What to try next if revisiting this system:
- Do not spend effort expanding the nonlinear basis without new evidence; frequency-change noise limits achievable score.
- If useful, assess uncertainty/robustness of individual edge parameters by bootstrap or fit-by-recording, while retaining the validation boundary discipline. Compare candidate update schemes only on training cross-validation before relying on validation.
- Check whether a richer predictor is permissible if temporal history becomes available; current `predict(X)` receives only the current state, so it cannot exploit load-noise temporal structure beyond current variables.
```
