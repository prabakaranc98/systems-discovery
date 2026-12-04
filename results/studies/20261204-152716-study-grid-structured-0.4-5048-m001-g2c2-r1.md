# Study: grid · `20261204-152716-study-grid-structured-0.4-5048-m001-g2c2-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0634 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 100% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.587 | 0.575 | 1.000 | 100% / 100% | The five frequency variables follow damped swing-like dynamics with approximately -0.5 local damping and sine phase-difference coupling on the six supported bus links 1–2, 1–5, 2–3, 2–4, 3–4, and 4–5. The phase variables |
| 2 | 2 | 0.587 | 0.574 | 1.000 | 60% / 31% | The system has kinematic phase dynamics consistent with d(phi_i)/dt = w_i-w1 (H3) and a supported screen of reciprocal phase-coupling links 1–2, 1–5, 2–3, 2–4, 3–4, and 4–5 (H2), while phase contrasts predict frequency a |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (4 supported, 1 refuted), 5 tests, 1 decisions; 238 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 recordings × 4000 samples; validation 2 × 4000. All 9 variables complete, sampled uniformly at 0.05 s. Frequencies are rad/s deviations, phases radians. Ranges are roughly -1.5..1.45 for w and -1.21..0.58 for phase; w lag-1 autocorrelations ~0.975 and phases ~0.994. The lagged state-to-n | inconclusive |
| H1 | 1 | hypothesis | Network phase contrasts drive bus frequency accelerations, beyond each bus's own frequency damping/inertia. · predicts: A model with candidate sin(theta_j-theta_i) terms will improve leave-one-recording-out R² for frequency changes over an intercept-plus-own-frequency baseline by more than 0.10 aver | inconclusive |
| T1 | 1 | test | tests H1 with `test_phase.py`: mean_gain=0.24455964473407496, median_gain=0.22465950312490923, per_bus=[0.2027, 0.30136, 0.20373, 0.31311, 0.2019] | supported |
| H2 | 1 | hypothesis | The phase-coupling topology contains reciprocal links 1–2, 1–5, 2–3, 2–4, 3–4, and 4–5; each remaining bus pair is absent. · predicts: When each sine interaction is removed individually from a full frequency-acceleration model, the minimum leave-one-recording-out R² loss among the 12 directions corr | inconclusive |
| T2 | 1 | test | tests H2 with `edge_cv.py`: minimum proposed directional mean gain=0.032982443503604984; all 12 proposed directional terms individually had positive mean LO gain, range 0.03298–0.05182. Other 8 candidate directions had gains near zero (range approximately -0.00019 to 0.00051). | supported |
| H3 | 1 | hypothesis | The phase angles are kinematic integrals of bus-frequency differences: d(phi_i)/dt = w_i - w1 for i=2..5. · predicts: On a held-out recording, the discrete prediction phi_i(t+dt)-phi_i(t)=dt*(w_i-w1) will explain over 95% of phase increments' variance, outperforming persistence by over 0.95 R². | inconclusive |
| T3 | 1 | test | tests H3 with `test_kinematic.py`: mean held-out R²=0.9890790264611229; per_phi=[0.98860914, 0.98842875, 0.99011261, 0.9891656] | supported |
| H4 | 1 | hypothesis | Frequency accelerations follow sparse damped swing equations: a constant load offset, linear local damping, and sine of angle differences only across the screened bus links. · predicts: The selected sparse sine-coupling model will achieve mean leave-one-recording-out R² above 0.35 for frequency incr | inconclusive |
| T4 | 2 | test | tests H4 with `fit_swing.py`: mean_cv_r2 0.2556868998519292; per_bus [0.212429, 0.312421, 0.216002, 0.325027, 0.212555] | refuted |
| H5 | 2 | hypothesis | A pooled linear state-transition model is a strong and recording-generalizable predictor of one-step changes, despite the mechanistic swing model's low frequency-acceleration R². · predicts: Leave-one-recording-out mean R² averaged equally over all nine state changes exceeds 0.55 when each output is | inconclusive |
| T5 | 2 | test | tests H5 with `test_linear_cv.py`: mean_macro_lo_recording_r2=0.582049367560625; folds=[0.59112266, 0.58742438, 0.56760107] | supported |
| D1 | 2 | decision | The selected sparse swing equations passed edge screening but their leave-one-recording frequency-acceleration score is only 0.256, so they are not the best forecasting equations. I will retain the qualified graph/phase-kinematic findings, and use pooled linear transitions for frequency prediction,  | supported |

Sessions: [s01](20261204-152716-study-grid-structured-0.4-5048-m001-g2c2-r1/s01.md) · [s02](20261204-152716-study-grid-structured-0.4-5048-m001-g2c2-r1/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

## What was learned

- The carried-forward H4 sparse selected-link swing model was tested as registered and refuted as a sufficiently predictive frequency-acceleration model: leave-one-recording-out mean R² = 0.2557 (threshold > 0.35). This does not negate phase coupling; it only says that this restricted equation was an inadequate acceleration predictor.
- A pooled linear next-state-change regression on all nine current states generalized across recordings: mean macro LO-recording R² = 0.58205 (folds 0.59112, 0.58742, 0.56760), supporting H5. This is predictive evidence, not causal identification.
- Kept the already supported phase-kinematic rule and screened phase-link findings (H3, H2), and phase contrasts predicting frequency acceleration (H1). The final model uses fitted linear frequency changes and exact kinematic phase changes. The final equations list full fitted linear frequency terms, which can be predictive proxies and should not be read as identified causal edges.
- Submission #2 validation one-step change R² = 0.5870, essentially equal to the VAR(1) reference 0.588. The submitted model therefore did not materially improve on the linear baseline. `check` was not run because the episode step budget was exhausted; stability and multi-step rollout remain unchecked.

## Next episode

- If revisiting, test stabilizing/regularizing the linear frequency transition using training-only recording-held-out splits, with average-per-variable score as the metric. Compare carefully against the simple VAR(1) baseline and do not tune on validation.
- Check stability/multi-step rollout before submission, and reserve enough steps for check plus submission. Keep the physical graph separate from a dense predictive VAR coefficient matrix.
- Do not repeat the data report: `observe.py` and O1 already document the files and sampling.
```
