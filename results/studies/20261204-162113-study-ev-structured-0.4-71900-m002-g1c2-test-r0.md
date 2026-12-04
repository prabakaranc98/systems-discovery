# Study: ev · `20261204-162113-study-ev-structured-0.4-71900-m002-g1c2-test-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0559 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.688 | – | 0.093 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.097 | 0.093 | 0.688 | – | One-step changes in these drive telemetry traces have strong persistence/recording-level dependence; current is a robust held-out predictor of next speed and voltage changes, and weakly predicts SOC change. The submitted |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (5 supported, 1 refuted), 6 tests, 1 decisions; 164 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 151,414 rows in 242 separate recordings (length 181–4116; median 525); validation has 59,448 rows in 81 recordings (186–2452; median 529). All seven fields have zero missing values. Train ranges: speed 0–132.08 km/h, current −250.5–113.5 A, voltage 345.5–395.5 V, SOC 9.634–100%, OAT −15 | inconclusive |
| H1 | 1 | hypothesis | Current at t carries incremental predictive information about speed change at t→t+1, beyond speed and the other recorded state variables, generalizing to unseen drive recordings (a candidate current_a→speed_kmh edge). · predicts: On held-out whole recordings, adding current_a to a ridge regression p | inconclusive |
| T1 | 1 | test | tests H1 with `test_current_speed.py`: 53 held-out recordings (30,188 transitions): full Δspeed R²=0.404666; dropping current_a gives 0.065915; increment=0.338751. | supported |
| H2 | 1 | hypothesis | Current at t incrementally predicts one-second voltage change beyond voltage and the other recorded states, across unseen recordings, supporting a candidate current_a→voltage_v dependency. · predicts: Adding current_a to a held-out grouped ridge model for Δvoltage improves R² by >0.005 over the same | inconclusive |
| T2 | 1 | test | tests H2 with `test_current_voltage.py`: 53 held-out recordings (30,188 transitions): full Δvoltage R²=0.181350; dropping current_a gives 0.028347; increment=0.153003. | supported |
| H3 | 1 | hypothesis | Battery current incrementally predicts the next SOC change, consistent with SOC responding to battery charge/discharge flow. · predicts: On held-out whole recordings, adding current_a improves ΔSOC R² by at least 0.00001 over a model with the other six state variables. | inconclusive |
| T3 | 1 | test | tests H3 with `test_current_soc.py`: 53 held-out recordings (30,188 transitions): full ΔSOC R²=0.003049; dropping current_a gives 0.002999; increment=0.00004945. | supported |
| H4 | 2 | hypothesis | speed_kmh at t incrementally predicts Δcurrent_a at t→t+1 conditional on current and the other recorded state variables. · predicts: On a fixed held-out 22% of training recordings, full ridge model Δcurrent R² exceeds model without speed_kmh by >0.005. | inconclusive |
| T4 | 2 | test | The held-out gain from speed is positive but below the pre-registered practically relevant prediction threshold. | refuted |
| H5 | 2 | hypothesis | Adding standardized squared and cubed state-level features to ridge prediction improves the equally weighted grouped-holdout Δ-state R² by more than 0.003 over the linear feature model. · predicts: On the fixed seeded 22% recording holdout, the mean of seven per-variable R² values for polynomial deg | inconclusive |
| T5 | 2 | test | Cubic polynomial expansion improves the fixed grouped-holdout macro score by about 0.00746, above the pre-registered 0.003 threshold. | supported |
| D1 | 2 | decision | Replace the episode-1 linear VAR with a cubic univariate feature expansion. The same fixed recording-grouped holdout supported a +0.00746 mean Δ-R² gain; use powers of each state (no cross-products) to capture simple nonlinear level effects while retaining a compact, stable model. Correct graph cove | supported |
| H6 | 2 | hypothesis | Degree-2 ridge expansion improves held-out macro one-step ΔR² over linear ridge by more than 0.003 on the fixed group holdout. · predicts: Fixed 22% grouped holdout mean per-target ΔR² for degree 2 minus linear is >0.003. · refines H5 | inconclusive |
| T6 | 2 | test | Quadratic terms alone exceed the pre-registered group-holdout gain threshold. | supported |

Sessions: [s01](20261204-162113-study-ev-structured-0.4-71900-m002-g1c2-test-r0/s01.md) · [s02](20261204-162113-study-ev-structured-0.4-71900-m002-g1c2-test-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

- Episode-1 observation O1 remains the authoritative data report: 242 training drives / 151,414 rows, 81 validation drives / 59,448 rows, clean; transitions must stay within recording.
- Carried forward supported prediction hypotheses: H1 current_a→speed_kmh (heldout Δspeed R² gain 0.33875), H2 current_a→voltage_v (gain 0.15300), H3 current_a→soc_pct (gain 0.00004945). They are predictive, not identified causal interventions.
- H4 tested speed_kmh→current_a: incremental heldout Δcurrent R² 0.001374, below the pre-registered >0.005 predictive magnitude criterion. This is not an existence/absence test; keep it low-confidence rather than claim absent.
- H5 cubic state-level expansion improved macro heldout one-step ΔR² from 0.092614 (linear) to 0.100071 (+0.007457) on a fixed 53-recording group holdout. H6 quadratic-only improved it to 0.097254 (+0.004640). Same-split exploration means gains may be optimistic.
- Changed final candidate to quadratic expansion to temper cubic extrapolation. Initial cubic check: rollout R² 0.110 (one-step), 0.142 (10-step); largest 3-SD push move 1.62 data ranges. This motivated testing quadratic.
- Important tooling error: quadratic builder updated coefficients/equations but model.py's generated predictor still concatenated cubic features (21 features against 14 coefficient rows). The subsequent check correctly failed/non-finite due this shape mismatch. Fixed model.py by changing feature construction to [Z, Z**2], matching build_quad.py. No time remained to re-run check or submit; the quadratic artifact is therefore unverified by check and has no validation score. Run check and submit next opportunity.
- Current graph.json lists 42 non-self ordered pairs. It ranks the three previously tested current→target links highest, all other links as screened/uncertain; no pairs omitted. Screening ranks are not causal proof.
```
