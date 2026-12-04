# Study: grid · `20261204-150037-study-grid-structured-0.4-87374-c009-gen3-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0697 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.818 | 60% / 20% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.375 | 0.360 | 0.886 | 87% / 100% | Candidate sparse swing dynamics with phase coupling terms. H2 and H3 support out-of-sample conditional predictive contributions of the bus-2/3 and bus-1/2 phase differences to the corresponding frequency derivatives acro |
| 2 (chosen) | 2 | 0.588 | 0.575 | 0.818 | 60% / 20% | Observationally, pairwise phase-difference terms provide conditional held-out predictive contributions to frequency derivatives for the individually tested bus pairs 1-2, 2-3, and 2-4, beyond own-frequency and other inci |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (4 supported, 1 refuted), 5 tests, 3 decisions; 213 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | CSV data report: three train recordings and two validation recordings, each 4000 samples from t=0 through 199.95 s at median 0.05 s; no missing observations. w variables are Hz deviations and phi variables radians. Ranges: train w1 (-1.1188,1.2083), w2 (-1.2393,1.3231), w3 (-1.2513,1.4477), w4 (-1.5 | supported |
| H1 | 1 | hypothesis | At least one pairwise network phase-difference term improves held-out prediction of frequency increments beyond own-frequency controls in the screening recording. · predicts: Adding all 10 pairwise sine phase terms to regressions for Δw/Δt will improve blocked held-out R² by more than 0.01 on traini | supported |
| T1 | 1 | test | tests H1 with `screen.py`: Mean held-out MSE fell from 2.46194599 to 1.82135483 after adding the ten pairwise sine terms; incremental R²=0.26019708. Five frequency targets and five contiguous folds, purged 20 observations around each held-out block. | supported |
| H2 | 1 | hypothesis | The preselected phase coupling between buses 2 and 3 has conditional predictive contributions to both endpoint frequency derivatives (w2 and w3), beyond own-frequency and other incident phase-coupling controls. · predicts: On each unused training recording (1 and 2), adding the bus-2/3 sine term wil | supported |
| T2 | 1 | test | tests H2 with `confirm_pair.py`: Blocked-CV incremental R² for the bus-2/3 phase term: recording 1 w2 0.0663130, w3 0.0486025; recording 2 w2 0.0517145, w3 0.0487040. Corresponding baseline/with-term MSEs were (1.89168,1.76623), (1.87971,1.78835), (1.94263,1.84217), (1.89536,1.80305). Minimum gain 0 | supported |
| H3 | 1 | hypothesis | The preselected phase coupling between buses 1 and 2 has conditional predictive contributions to both endpoint frequency derivatives beyond own-frequency and other incident phase controls. · predicts: On each unused training recording (1 and 2), adding the bus-1/2 sine term improves blocked out-of-f | supported |
| T3 | 1 | test | tests H3 with `confirm_12.py`: Bus-1/2 term incremental R²: recording 1 w1 0.0409348, w2 0.0781807; recording 2 w1 0.0370096, w2 0.0467767. Baseline/with-term MSEs (1.81537,1.74106), (1.91603,1.76623), (1.83044,1.76269), (1.93257,1.84217); minimum 0.0370096. | supported |
| D1 | 1 | decision | Built a sparse swing-equation candidate using finite-difference training derivatives and pooled fits. The strongest reciprocal candidate phase couplings are bus pairs 1-2, 1-5, 2-3, 2-4, 3-4, and 4-5; H2 and H3 only confirm predictive association for pairs 2-3 and 1-2 on held-out training recordings | supported |
| H4 | 2 | hypothesis | The preselected bus-2/4 phase-difference term contributes conditional held-out prediction to both endpoint frequency derivatives beyond own-frequency and other incident phase-term controls. · predicts: Minimum incremental blocked-CV R² across w2 and w4 on training recordings 1 and 2 exceeds 0.01. | inconclusive |
| T4 | 2 | test | tests H4 with `confirm_24.py`: Recording 1: w2 incremental R² 0.0502264 (baseline/with-edge MSE 1.8344953/1.7423552); w4 0.0457547 (1.8922804/1.8056996). Recording 2: w2 0.0427472 (1.8926226/1.8117183); w4 0.0380742 (1.7960471/1.7276640). Minimum 0.0380742. | supported |
| H5 | 2 | hypothesis | The phase-angle increments for all four relative angles are predicted by the kinematic relation Δphi_i = 2π·dt·(w_i-w1), over training recordings 1 and 2, better than persistence. · predicts: For every phi2..phi5, fixed-formula MSE reduction relative to zero-change baseline exceeds 0.5 in both unuse | inconclusive |
| T5 | 2 | test | tests H5 with `kinematic_test.py`: Recording 1 fractional MSE reduction: phi2 -27.317238, phi3 -27.248215, phi4 -27.132577, phi5 -27.204358. Recording 2: phi2 -27.144650, phi3 -27.213946, phi4 -27.221862, phi5 -27.160991. Min -27.317238. Fixed 2π scaling yields much larger errors than persistence. | refuted |
| D2 | 2 | decision | The 2-4 incident phase term passed the individually preselected held-out conditional prediction threshold, extending the conditional predictive support beyond pairs 1-2 and 2-3, but none of these results identifies a causal intervention effect. A new physics-based kinematic check with 2π scaling fai | supported |
| D3 | 2 | decision | Replaced the submitted swing-form candidate with pooled training-only VAR(1), because the prior candidate's validation score (0.375) was below the reference and its training rollout diagnostic was less favorable. VAR fit/check: training one-step change R² 0.580, 10-step 0.860; push 1 SD moves 0.69 d | supported |

Sessions: [s01](20261204-150037-study-grid-structured-0.4-87374-c009-gen3-r0/s01.md) · [s02](20261204-150037-study-grid-structured-0.4-87374-c009-gen3-r0/s02.md)

## The agent's notes at the end

```
pported conditional prediction | Recordings 1 and 2 minimum incremental blocked-CV R² = 0.03807; all four endpoint-by-recording values exceed 0.01, controlling own w and other incident sine terms. Preselected from recording 0. Not an intervention or identified causal edge. |
| Fixed kinematic conversion Δphi=2π dt(w_i-w1) | H5 / `kinematic_test.py` | Refuted as a useful prediction | Every angle had a large negative relative MSE gain; minimum -27.317. Could reflect units/timing convention. Do not infer frequency-angle independence. |

## Final model and diagnostics
- Replaced the earlier swing model after its validation score 0.375 (under the VAR reference 0.588) with a pooled OLS VAR(1) trained only on training transitions. Submission #2 validation one-step change R² = 0.5880, equal to the stated reference.
- `check` on the VAR: training rollout R² 0.580 (1 step), 0.860 (10 steps); 1 SD / 3 SD push movement 0.69 / 1.04 data ranges; 90 terms in 9 equations; all 72 directed pairs retained in graph.
- The dense VAR is a predictive approximation, not a causal equation model. The 3 SD diagnostic slightly exceeds one data range. The much poorer old validation score is a key revision motivation.
- Final graph ranks the phase-variable components associated with H2-H4 highest. They are conditional predictive evidence only. Other sine-screen candidates are provisional; every ordered pair is included, so no pair is represented as a tested absence.

## Still unresolved
No intervention data or adequate design identifies causal directions. Bus pairs 1-5, 3-4, 4-5 and other screened links lack individual confirmation. Exact phase-frequency unit convention remains unresolved after the 2π test failed. All H2-H4 evidence is based on one modeling approach, with shared latent dynamics and misspecification still plausible.

## Next-run agenda
1. Clarify the phase/frequency unit and sampling convention without presuming the failed 2π formula is the only alternative; preregister a calibrated prediction test on reserved training recordings, and distinguish prediction from causal interpretation.
2. Replicate H2-H4 with a second method or recording-level robustness analysis, while retaining the caveat that all current evidence is conditional prediction.
3. Individually confirm the strongest remaining screened phase-coupling candidates (particularly 1-5, 3-4, 4-5) on unused training material, with preselection and multiple-testing control; do not promote pooled-fit coefficients directly to topology.
4. Improve the candidate dynamical model only with training-based selection: consider a sparse/shrinkage VAR or structured nonlinear residual model versus the current VAR baseline. Recheck long rollout and pushed stability after every revision. Do not use validation to establish any edge or causal claim.
5. Keep the 3-SD push excess (1.04 data ranges), unresolved unit convention, limited individual pair coverage, and absence of intervention evidence visible in the final report.
```
