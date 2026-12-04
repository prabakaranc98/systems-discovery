# Study: ev · `20261204-153313-study-ev-structured-0.4-32489-m001-g2c2-test-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0457 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.542 | – | 0.118 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.119 | 0.118 | 0.542 | – | Battery current is a strong conditional one-step predictor of voltage change, while a degree-2 ridge state model gives positive change prediction across held-out recordings. Other graph directions are provisional predict |
| 2 | 2 | 0.119 | 0.118 | 0.542 | – | The telemetry is a strongly autocorrelated, partly exogenous drive process. The submitted predictor is a regularized quadratic map from the current seven-variable state to the next state change. It predicts better than p |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (3 supported, 2 refuted), 5 tests, 2 decisions; 174 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 151,414 rows across 242 recordings (181–4116 s; median 525); validation has 50,911 rows across 81 recordings. All seven variables have zero missing values. Units/ranges and lag-1 autocorrelations were printed by report.py. Train ranges: speed 0–132.08 km/h, current −250.5–113.5 A (negative | inconclusive |
| H1 | 1 | hypothesis | At one-second scale, battery current has a predictive direct effect on next-step voltage change beyond voltage, SOC, speed, heater and AC state (the current_a -> voltage_v edge). · predicts: In held-out recordings, adding current_a to a linear model for Δvoltage reduces mean recording-level squared  | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Across 242 held-out-by-recording test predictions, adding current to controls reduced mean recording-level Δvoltage MSE by 0.3048 (SE 0.02116); paired statistic t=14.40. | supported |
| H2 | 1 | hypothesis | A state-only nonlinear one-step model predicts changes in the telemetry better than persistence across unseen drives, with positive mean per-variable held-out ΔR² exceeding 0.02. · predicts: A ridge regression using standardized state levels, squares and pairwise interactions, trained on other recor | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: per_variable_change_R2 {'speed_kmh': np.float64(0.522847), 'current_a': np.float64(0.070484), 'voltage_v': np.float64(0.246505), 'soc_pct': np.float64(0.01295), 'oat_c': np.float64(-0.000824), 'heater_w': np.float64(0.004771), 'ac_w': np.float64(0.001811)} mean 0.12264917 | supported |
| D1 | 1 | decision | Use recording-held-out evidence to prioritize a state-only degree-2 ridge predictor: it forecasts changes well for speed and voltage but poorly for ambient temperature and accessories. Keep graph edges provisional except current_a -> voltage_v, whose conditional predictive effect passed a grouped he | inconclusive |
| H3 | 2 | hypothesis | Adding the immediately preceding within-drive state changes to the current-state quadratic predictor improves next-step change prediction on unseen drives. · predicts: Five-fold recording-grouped CV mean per-variable change R² improvement over the state-only quadratic model exceeds 0.005. · refines  | inconclusive |
| T3 | 2 | test | tests H3 with `test_h3.py`: baseline_R2=[0.522479,0.070399,0.246561,0.012935,-0.000832,0.004779,0.001812]; augmented_R2=[0.622903,0.201767,0.256838,0.030764,0.047400,0.022989,0.030829]; mean improvement=0.0507652 | supported |
| H4 | 2 | hypothesis | The degree-two state-only ridge model's performance depends materially on shrinkage, and a grouped-CV-selected penalty can improve prediction without relying on unavailable history. · predicts: Among ridge penalties {0.1, 1, 10, 100, 1000}, one yields mean grouped five-fold per-variable change R² at | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: mean_change_R2_by_alpha={0.1:0.12263919, 1:0.12264011, 10:0.12264918, 100:0.12272630, 1000:0.12266870}; best alpha=100, advantage=0.00007713 | refuted |
| H5 | 2 | hypothesis | Adding marginal cubic state terms to the quadratic state-only model improves out-of-drive prediction of next-step changes. · predicts: Five-fold recording-grouped CV mean across seven target change R² improves by more than 0.002 over the degree-two model. · refines H2 | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: quadratic_R2=[0.5228473,0.0704842,0.2465055,0.0129499,-0.0008240,0.0047705,0.0018108]; cubic_R2=[0.5226106,0.0830752,0.2550759,0.0127176,-0.0010697,-0.0123832,-0.0093574]; mean improvement=-0.00112504 | refuted |
| D2 | 2 | decision | The prior-increment feature yields a large grouped-CV gain (H3), but the submission interface and equations format represent only a state-to-state autonomous transition, not a history-dependent state model. The cubic and ridge-penalty tests do not improve general mean CV performance (H5/H4), so reta | inconclusive |

Sessions: [s01](20261204-153313-study-ev-structured-0.4-32489-m001-g2c2-test-r0/s01.md) · [s02](20261204-153313-study-ev-structured-0.4-32489-m001-g2c2-test-r0/s02.md)

## The agent's notes at the end

```
lidation one-step R² was .1186 (reported VAR(1) baseline .0971). Train-only check: 1-step change R² .129, 10-step .145; push tests largest displacement .37 data range at 1 SD and 1.21 ranges at 3 SD. These pushes flag nonlinear extrapolation/stability risk. Model equations contain full quadratic terms; graph contains all 42 non-self pairs ranked by predictive fitted contribution. Most edges are provisional; only current -> voltage has a targeted supported test.

## Next episode agenda
1. Start by reading lab.jsonl and this brief; maintain the distinction between forecast dependencies and causal claims.
2. Improve grouped cross-validation before model complexity: assess per-recording feature ablations and simpler linear / regularized models, possibly tune ridge within nested grouped CV. Current result was a modest improvement over VAR(1), not a major gain.
3. Investigate hard-to-predict auxiliary/weather transitions; regime or threshold effects may exist, but instantaneous state-only prediction may be intrinsically limited. Do not claim causal links based on pairwise correlations.
4. Evaluate any candidate using whole-drive folds, per-variable change R², validation only at submit, and the provided rollout/stability check. Keep equations/model.py aligned and graph coverage exactly one entry per non-self ordered pair.

## Episode 2 update
- Re-read prior notebook/model and kept O1 as the study-wide data report; no boundary-crossing transitions.
- H3: five-fold grouped-CV addition of prior within-drive Δstate to a quadratic state predictor improved mean per-variable change R² by 0.05077 (speed .523→.623; current .070→.202; gains across all targets). This is strong predictive history dependence and may reflect latent driver/controller/load state, not necessarily causal memory. Important limitation: the required submitted `predict(X)`/equations representation only supports a current-state map, so this feature was not included.
- H4: ridge penalty 100 rather than 10 improved mean grouped-CV change R² by only 0.000077, below material threshold. H5: adding cubic marginal terms decreased mean by .00113; avoid indiscriminate cubics, especially for low-signal heater/AC.
- Kept quadratic state model. `check`: train change R² .129 at one step, .145 at ten; 1-SD/3-SD push displacement .37/1.21 data ranges; 203 equation terms; all 42 directed non-self pairs ranked. These perturbation magnitudes indicate some extrapolation risk.
- Second submission unchanged in score: validation R² .1186, above linear VAR reference .0971. Supported claims remain H1 (current→voltage predictive edge conditional on measured state) and H2 (quadratic current-state model predicts better than persistence). Do not label coefficient-based graph rankings as causal discoveries. Future strategy: represent history explicitly if the task interface permits, test against unseen drives with recording-level splits; consider compact selective dynamic terms and maintain low-signal prediction caveat.
```
