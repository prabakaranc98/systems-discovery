# Study: grid · `20261204-152716-study-grid-structured-0.4-5056-m001-g2c1-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0457 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1995604, Requested 14581. Please try again in 306ms. Visit

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.320 | 93% / 93% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.587 | 0.575 | 0.320 | 93% / 93% | Five-bus swing-like dynamics: relative phases advance at rates w_i-w1, while frequency derivatives contain local damping and sparse reciprocal sine-of-angle-difference coupling. Conditional held-out tests support the 1-2 |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (6 supported, 1 refuted), 7 tests, 1 decisions; 178 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 12,000 rows in 3 recordings, validation 8,000 in 2 recordings; both sampled uniformly at 0.05 s. All nine state columns are complete. w1..w5 range roughly -1.51 to 1.45 rad/s, phi2..phi5 roughly -1.21 to 0.58 rad. Lag-one autocorrelation is very high (w ~0.975, phi ~0.994), and phase an | inconclusive |
| H1 | 1 | hypothesis | Each relative phase obeys d(phi_i)/dt = w_i - w1 (i=2..5), up to sampling/noise error. · predicts: The finite-difference phase increment predicted by 0.05*(w_i-w1) will explain >90% of pooled phase-increment variance across recordings. | inconclusive |
| T1 | 1 | test | tests H1 with `test_phase.py`: phase_increment_r2=0.9892300714; rmse=0.0026067257 rad; n=47988 | supported |
| H2 | 1 | hypothesis | Buses 1 and 2 are directly coupled by a nonzero phase-angle force term in their frequency dynamics. · predicts: Adding sin(theta_other-theta_this) for this pair improves leave-one-recording-out frequency-acceleration prediction for the two endpoint buses by >1% normalized squared error versus a mode | inconclusive |
| T2 | 1 | test | tests H2 with `test_edge_gain.py`: 1-2 mean normalized heldout SSE gain=0.05303605; six endpoint-fold gains range 0.03779 to 0.07538 | supported |
| H3 | 1 | hypothesis | Buses 1 and 3 have no direct phase-angle coupling term in the frequency dynamics. · predicts: Conditioned on the other nine candidate pair terms, adding the 1-3 sine term will improve held-out SSE by less than 0.001 on average (normalized by reduced-model SSE) across endpoint buses and leave-one-rec | inconclusive |
| T3 | 1 | test | tests H3 with `test_edge_gain.py`: 1-3 mean normalized heldout SSE gain=-0.00020057; six endpoint-fold gains range -0.00088 to 0.00014 | supported |
| H4 | 1 | hypothesis | Buses 1 and 5 are directly coupled in the frequency dynamics. · predicts: The 1-5 phase sine term will reduce endpoint held-out SSE by more than 1% in conditional leave-one-recording-out predictions. | inconclusive |
| T4 | 1 | test | tests H4 with `test_edge_gain.py`: 1-5 mean normalized heldout SSE gain=0.05361861; gains 0.03578 to 0.06695 across six endpoint folds | supported |
| D1 | 1 | decision | The data strongly support a swing-network form: relative phases advance by frequency differences, and conditional held-out tests reveal a sparse set of sine-of-angle-difference interactions with roughly reciprocal coefficients near 2. I will submit the six strongest candidate links, damping and offs | inconclusive |
| H5 | 2 | hypothesis | The phase difference involving bus 3 has a direct sine-force contribution to the frequency derivative at bus 2 (the physical 2–3 coupling). · predicts: Adding sin(phi3-phi2) to the conditional w2-derivative model reduces held-out recording SSE by more than 1%. | inconclusive |
| T5 | 2 | test | tests H5 with `test_dir_gain.py`: target_w2 source_bus3 mean_gain=0.06963985; fold gains=0.08277, 0.07065, 0.05550 | supported |
| H6 | 2 | hypothesis | The bus 3–4 phase interaction directly contributes to bus 3 frequency dynamics, represented by phi4 predicting dw3 through the sine phase difference. · predicts: Adding sin(phi4-phi3) to the conditional dw3 model yields mean held-out recording SSE reduction greater than 1%. | inconclusive |
| T6 | 2 | test | tests H6 with `test_phi4_w3.py`: target_w3 source_bus4 mean_gain=0.04254409; fold gains=0.04491, 0.05467, 0.02805 | supported |
| H7 | 2 | hypothesis | A compact sparse swing-equation model with candidate sine couplings predicts held-out recordings better than a linear VAR(1) under recording-level cross-validation. · predicts: Its mean per-variable held-out change R² exceeds the VAR(1) by at least 0.005. | inconclusive |
| T7 | 2 | test | tests H7 with `test_model_cv.py`: fold mean R² differences (sparse sine minus VAR): -0.013136, -0.015790, -0.011219; overall mean_diff=-0.01338142 | refuted |

Sessions: [s01](20261204-152716-study-grid-structured-0.4-5056-m001-g2c1-r0/s01.md) · [s02](20261204-152716-study-grid-structured-0.4-5056-m001-g2c1-r0/s02.md)

## The agent's notes at the end

```
Episode 1 summary and agenda for Episode 2

Data/report: `report.py` describes 12,000 training samples / 3 recordings and 8,000 validation / 2 recordings, dt=0.05 s, no missing values. Strong autocorrelation. See lab O1 and scripts. `test_phase.py` supports exact kinematics d(phi_i)/dt ≈ w_i-w1 (phase increment R² 0.989; H1/T1).

Network fitting: `explore_grid.py` fits each frequency derivative on damping plus all candidate sine angle differences. The large, repeatable terms suggest sparse swing-network coupling. `test_edge_gain.py` performs conditional leave-one-recording-out edge ablations. H2/T2 found 1-2 candidate term gain 5.30%; H3/T3 found 1-3 term gain essentially zero; H4/T4 found 1-5 gain 5.36%. Other screening gains: 2-3 5.89%, 2-4 4.77%, 3-4 5.19%, 4-5 5.67%; weak candidates 1-4, 2-5, 3-5 near zero. These tests were predictive, not interventions. Note an important labeling flaw: H2-H4 `about` fields name w-to-w edges, although the tests actually ablated sine-of-phase-difference terms in frequency-derivative equations. In Episode 2 define graph hypotheses for phase-angle-to-frequency dynamics, and cite conclusions carefully.

Provisional sparse least-squares model is in equations.json/model.py. It reached training truth-free 1-step change R²=.580, 10-step rollout R²=.859; stable under pushes. Submission #1 validation R²=.5873, approximately VAR(1) reference .5880. Thus do not claim improvement or rely on model being correct from score. Need use second submission only after editing graph and preferably testing/refining equation/model. The current graph.json is incomplete (18/72 ordered pairs) and wrongly uses frequency-frequency links for phase-term evidence; fix it in Episode 2. Graph must rank all ordered pairs, represent identified angle→frequency effects and frequency→relative-phase kinematics, leave out only tested absences, and assign low scores to untested pairs rather than omitting them.

Next: inspect residuals by variable/recording; test coefficient reproducibility and alternative equations (e.g. no intercept, shared reciprocal link coefficients) without validation leakage. Fit and compare compact versus full nonlinear model using recording-held-out prediction. Validate model.py and equations.json stay aligned; run check before the second submission. Update this notebook-supported causal interpretation and correct graph encoding.
```
