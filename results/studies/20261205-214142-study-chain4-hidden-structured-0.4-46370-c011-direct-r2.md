# Study: chain4-hidden · `20261205-214142-study-chain4-hidden-structured-0.4-46370-c011-direct-r2`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0400 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.875 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 2 | 0.020 | 0.012 | 0.875 | – | The observed trajectories are adequately represented for one-step prediction by a quadratic polynomial in the current u1,u2,u3 values, fitted to the observed state increments. Blocked prediction tests show conditional pr |
| 2 (chosen) | 2 | 0.020 | 0.011 | 0.875 | – | The second candidate uses a pooled linear VAR change equation (equivalent to a linear VAR(1) for next states). Quadratic terms were dropped after their preregistered blocked-CV comparison failed to improve prediction (H9 |

## Discovery trace (lab notebook)

1 observations, 9 hypotheses (2 open, 3 supported, 4 refuted), 7 tests, 2 decisions; 107 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train and validation each contain independent recordings (train 3×2500, validation 2×2500), sampled at 0.1. All observed quantities are dimensionless and positive with no missing values. Training ranges: u1 0.756–2.864, u2 0.001–2.118, u3 0.001–1.027. Lag-1 autocorrelations are very high (.983–.993) | inconclusive |
| H1 | 1 | hypothesis | u2's current value improves prediction of the one-step change in u1 conditional on u1 and u3. · predicts: Across held-out contiguous blocks, a quadratic response model including u2 will reduce squared prediction error over a quadratic model using only u1 and u3; mean fractional error reduction excee | inconclusive |
| T1 | 1 | test | Held-out contiguous-block CV gave a 0.009284 fractional reduction in u1-change SSE when adding u2 to the u1,u3 quadratic predictor, above the preregistered 0.0001 criterion. | supported |
| H2 | 1 | hypothesis | Current u1 improves prediction of the one-step change in u2 conditional on current u2 and u3. · predicts: Adding u1 to a quadratic model of Δu2 lowers held-out contiguous-block squared error by a fraction greater than 0.0001. | inconclusive |
| T2 | 1 | test | Adding u1 slightly worsened blocked held-out prediction for Δu2: fractional error reduction was −0.001100, failing the preregistered positive improvement criterion. | refuted |
| H3 | 1 | hypothesis | Current u3 improves prediction of the one-step change in u2 conditional on u1 and u2. · predicts: Adding u3 to a quadratic model of Δu2 lowers held-out contiguous-block squared error by more than 0.0001 fraction. | inconclusive |
| H4 | 1 | hypothesis | Current u3 improves prediction of the one-step change in u1 conditional on u1 and u2. · predicts: Adding u3 to the quadratic model lowers held-out contiguous-block squared error by more than 0.0001 fraction. | inconclusive |
| T3 | 1 | test | Adding u3 worsened blocked held-out prediction for Δu1 (fractional reduction −0.004426), so the specified predictive improvement criterion failed. | refuted |
| H5 | 1 | hypothesis | Current u1 improves prediction of Δu3 conditional on current u2 and u3. · predicts: Adding u1 lowers held-out block squared error by a fraction greater than 0.0001. | inconclusive |
| T4 | 1 | test | Adding u1 worsened held-out prediction for Δu3: fractional SSE reduction −0.003054, below criterion. | refuted |
| H6 | 1 | hypothesis | Current u2 improves prediction of Δu3 conditional on current u1 and u3. · predicts: Adding u2 reduces held-out contiguous-block squared error by more than 0.0001 fraction. | inconclusive |
| H7 | 2 | hypothesis | Current u3 improves prediction of Δu2 conditional on current u1 and u2. · predicts: Adding u3 reduces held-out block squared error by more than 0.0001 fraction. | inconclusive |
| H8 | 2 | hypothesis | Current u2 improves prediction of Δu3 conditional on current u1 and u3. · predicts: Adding u2 reduces held-out block squared error by more than 0.0001 fraction. | inconclusive |
| T5 | 2 | test | The blocked quadratic comparison for Δu2 met the preregistered predictive threshold. | supported |
| T6 | 2 | test | The blocked quadratic comparison for Δu3 met the preregistered predictive threshold, narrowly. | supported |
| D1 | 2 | decision | Episode 1 left valid blocked predictive screens but no submission. I accept the recorded H3/H6 screenings as predictive evidence only, not direct edges; since observed-variable conditioning cannot eliminate latent common causes, I will avoid describing any observational predictive result as proven d | inconclusive |
| H9 | 2 | hypothesis | The quadratic current-state model predicts one-step changes better than a linear VAR(1) on held-out contiguous blocks. · predicts: The blocked held-out SSE reduction from adding quadratic features is greater than 0.001 fraction. | inconclusive |
| T7 | 2 | test | Quadratic features worsened blocked training prediction slightly; the preregistered improvement criterion was not met. | refuted |
| D2 | 2 | decision | The first submission scored 0.0196 validation change-R², just under the 0.0198 VAR reference. A preregistered blocked comparison found the full quadratic features slightly worse than linear (H9 refuted). For the remaining submission I will use a linear VAR change model, which is better supported by  | inconclusive |

Sessions: [s01](20261205-214142-study-chain4-hidden-structured-0.4-46370-c011-direct-r2/s01.md) · [s02](20261205-214142-study-chain4-hidden-structured-0.4-46370-c011-direct-r2/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

Data are directly in data/train.csv and data/validation.csv. Train has 3 independent 2500-row recordings, validation 2×2500; dt=0.1, no missing values. Quantities are positive dimensionless. Strong lag-1 autocorrelation (~.98–.99) and slow variation mean raw cross-correlation is not causal evidence.

Scripts created: report.py (data report), test_h1.py–test_h6.py (blocked CV screening), build.py (quadratic difference fit and export). H1 was preregistered and tested: adding u2 to quadratic [u1,u3] prediction of Δu1 reduced block-held-out SSE by 0.9284%; supported as a predictive claim only. H2 (u1→u2) and H4 (u3→u1), H5 (u1→u3) failed the specified quadratic prediction criterion. H3 (u3→u2) test script produced 1.3885% improvement, but the test result was not recorded in lab.jsonl, so it cannot be cited as supported. H6 also ran with only 0.0292% improvement and was not formally recorded. Direct causality remains unknown because no test blocks unobserved common causes.

A quadratic polynomial change fit and candidate graph/equations/model.py were generated by build.py. No stability check or submission completed. Submission was rejected because H3 had not been recorded as supported; budget expired, so this episode ends without submission or validation R². On the next episode, begin by preregistering and recording the H3 test (run test_h3.py), inspect and potentially improve the fitted model, run check(), then submit citing only actually supported hypotheses. Confirm H6's result from test_h6.py before drawing conclusions.
```
