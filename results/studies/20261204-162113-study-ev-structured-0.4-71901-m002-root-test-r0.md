# Study: ev · `20261204-162113-study-ev-structured-0.4-71901-m002-root-test-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0433 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.906 | – | 0.117 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.117 | 0.117 | 0.906 | – | Vehicle telemetry has strong within-state predictive structure. Current at t improves prediction of speed change (H2) and voltage/SOC change jointly on a held-out drive split (H1, although the earlier per-target SOC cont |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (4 supported), 4 tests, 1 decisions; 179 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 151,414 rows across 242 drives (length 181–4,116; median 525); validation has 59,448 rows across 81 drives (186–2,452; median 529). All seven channels are complete. Train ranges: speed 0–132.08 km/h, current −250.5–113.5 A, voltage 345.5–395.5 V, SOC 9.634–100%, ambient −15.5–36°C, heater  | inconclusive |
| H1 | 1 | hypothesis | Battery current at t improves prediction of the next-step voltage and SOC changes, beyond all other state variables at t. · predicts: On held-out whole drives, adding current_a to a ridge regression for Δvoltage_v and Δsoc_pct will improve mean per-target R² by >0.002 over the same model omitting cu | inconclusive |
| T1 | 1 | test | tests H1 with `test_current.py`: Held-out whole-drive R²: voltage full 0.187727, without current 0.028650, gain 0.159077; SOC full 0.002259, without current 0.002213, gain 0.000046; mean gain 0.079561. | supported |
| H2 | 1 | hypothesis | Current at time t improves prediction of the next speed change beyond the other six state channels. · predicts: Adding current_a to a ridge predictor of Δspeed_kmh improves whole-drive held-out R² by more than 0.05. | inconclusive |
| T2 | 1 | test | tests H2 with `test_speed.py`: Held-out Δspeed R² was 0.397536 with current_a and 0.065774 without; gain = 0.331762. | supported |
| H3 | 1 | hypothesis | A quadratic state-to-change model predicts held-out one-step changes better than a linear VAR(1)-style model. · predicts: On the fixed drive holdout, polynomial degree-2 ridge with alpha 1000 will exceed linear ridge alpha 0 by >0.015 in mean across-variable R². | inconclusive |
| T3 | 1 | test | tests H3 with `test_poly.py`: Linear mean held-out R² = 0.092157; degree-2 model = 0.116810; improvement = 0.024654. | supported |
| H4 | 1 | hypothesis | Current_a improves whole-drive held-out prediction of the next voltage_v change beyond the other six variables. · predicts: The held-out Δvoltage R² gain from including current_a will exceed 0.05. · refines H1 | inconclusive |
| T4 | 2 | test | Tested H4 using a training-fitted linear ridge predictor on all training transitions and independently held-out validation drives, comparing the voltage-change R² with versus without current_a. Current gives a large positive validation gain; this remains predictive evidence, not causal identificatio | supported |
| D1 | 2 | decision | Retain the previously fitted all-training degree-2 model (rather than refitting based on the validation score), because quadratic features improved drive-held-out prediction in H3 and the truth-free check shows acceptable short/medium rollout behavior. The new independent validation ablation support | supported |

Sessions: [s01](20261204-162113-study-ev-structured-0.4-71901-m002-root-test-r0/s01.md) · [s02](20261204-162113-study-ev-structured-0.4-71901-m002-root-test-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 closeout and next steps

## What was learned

- Continued from the existing Episode 1 report and hypotheses rather than repeating the data report.
- Tested H4 using all training transitions for fitting and untouched validation drives for evaluation. Linear ridge voltage-change R² was 0.212439 with current_a and 0.029328 without it, an incremental gain of 0.183111. This exceeds the preregistered >0.05 predictive criterion. It is not intervention-level causal evidence: current can proxy for acceleration/driver demand or operating mode.
- The earlier whole-drive results remain useful: current improves speed-change prediction substantially (H2 gain 0.331762); quadratic ridge outperforms linear on the internal drive holdout (H3 mean R² 0.116810 vs 0.092157); H1's average gain 0.079561 is dominated by voltage (0.159077), while SOC gain is nearly zero (0.000046). Do not infer current→SOC from H1.
- Ran the required model check before submission. The quadratic fit had training rollout R² 0.127 at one step and 0.138 at ten steps; pushed-state maximum movement was 0.36 data ranges at 1 SD and 1.42 at 3 SD. Submitted model achieved validation one-step change R² 0.1170 vs stated linear VAR reference 0.0971. Model check found 252 equation terms and all 42 directed non-self pairs in the graph.
- Updated playbook.md to separate reusable strategy from system-specific findings. The graph scores represent screening/predictive confidence, not definitive causal identification.

## What to try next (if another episode is available)

1. Keep the current results and submitted files as the baseline; do not rerun the initial report or re-test H4 on the same validation set.
2. Improve causal-direction evidence with a preregistered, recording-level test that can distinguish current from shared driving demand (e.g. controls for lagged speed/change and operating mode, with a robust or conditional test). Use training drives for discovery and reserve untouched drives for confirmation.
3. Screen and test individual source-target pairs per target, using uncertainty/error control across multiple comparisons. Investigate speed↔current and current→voltage particularly; avoid calling SOC effects established without new evidence.
4. For equation identification, compare simpler physically motivated models and regularization levels via grouped cross-validation within training recordings. Inspect target-wise errors and pushed-state behavior; do not tune on the final validation set.
5. Re-run `check` after any model changes, then submit only if the training-only checks and internal held-out results justify the change. Preserve a clear distinction between predictive rankings and causal claims.
```
