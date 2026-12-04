# Study: ev · `20261204-153313-study-ev-structured-0.4-32493-m001-root-test-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0542 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.625 | – | 0.118 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.119 | 0.118 | 0.625 | – | Recorded telemetry shows strong nonlinear state-dependent dynamics, with speed contributing incremental information for future current change and current contributing much more predictive information for future voltage c |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (4 supported, 3 refuted), 7 tests, 1 decisions; 228 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train: 151,414 rows across 242 recordings (length 181–4,116; median 525); validation: 59,448 rows across 81 recordings (186–2,452; median 529). No missing values. Units/ranges: speed_kmh km/h [0,132.08] train/[0,123.38] val; current_a A, negative discharge [-250.5,113.5]/[-249.5,113]; voltage_v V [3 | inconclusive |
| H1 | 1 | hypothesis | Speed contributes predictive information about next-second battery-current change beyond current's own level and recent change (a lagged speed→current link). · predicts: A recording-grouped out-of-fold regression adding speed level and its recent change to an own-current baseline will improve held-o | inconclusive |
| T1 | 1 | test | Grouped recording-held-out prediction improves by 0.01132, just over the preregistered 0.01 threshold. This supports incremental predictive content, not definitive intervention-based causality. | supported |
| H2 | 1 | hypothesis | Battery current carries predictive information about next-second voltage change beyond voltage's own level and recent change. · predicts: Adding current level and recent current change to a voltage-history baseline will increase grouped out-of-recording-fold R² for Δvoltage by more than 0.01. | inconclusive |
| T2 | 1 | test | H2 passes its preregistered prediction threshold: adding current/history improves grouped OOF R² for Δvoltage by 0.07380. | supported |
| H3 | 1 | hypothesis | A quadratic state-only one-step change model generalizes better across drives than a linear VAR-style model. · predicts: Five-fold recording-grouped OOF mean R² across the seven next-step changes improves by more than 0.015 with all quadratic monomials added to linear features. | inconclusive |
| T3 | 1 | test | H3 passes: adding degree-2 state monomials yields a 0.02567 higher equal-weight grouped OOF R². The improvement is concentrated in speed (0.4073→0.5239) and voltage (0.1960→0.2450), with small changes elsewhere. | supported |
| D1 | 1 | decision | Keep the quadratic state-only derivative model. Recording-grouped OOF showed +0.0257 mean R² over linear, training check remained stable at 1 SD pushes (largest 10-step movement 0.37 data-range), and submission #1 scored 0.1186 validation one-step R² versus 0.0971 VAR reference. The 3 SD push reache | inconclusive |
| H4 | 2 | hypothesis | Ridge shrinkage of standardized degree-2 state features improves grouped out-of-fold mean per-variable R² over unregularized quadratic least squares. · predicts: Using the best of preregistered ridge penalties [0.1, 1, 10] selected inside each training fold, grouped OOF mean R² exceeds the OLS quadr | inconclusive |
| T4 | 2 | test | Nested grouped ridge comparison did not improve on OLS; the inner selection repeatedly chose alpha 0.1, but outer-fold mean R² fell by 0.01137. | refuted |
| H5 | 2 | hypothesis | Adding heater_w level and recent change to a grouped held-out-drive model for Δcurrent improves R² over a baseline controlling current level/change and speed level/change. · predicts: Grouped OOF R² gain for predicting Δcurrent exceeds 0.002. · refines H1 | inconclusive |
| T5 | 2 | test | Adding heater level and prior one-second heater change produced a small positive but sub-threshold grouped OOF gain for Δcurrent. | refuted |
| H6 | 2 | hypothesis | A cubic polynomial state-only change model has grouped OOF mean per-variable R² at least 0.003 higher than a quadratic model. · predicts: Grouped OOF mean R²(cubic)-mean R²(quadratic) > 0.003. · refines H3 | inconclusive |
| T6 | 2 | test | The cubic model improved speed, current and voltage prediction modestly but worsened temperature and HVAC predictions; equal-weight mean score declined. | refuted |
| H7 | 2 | hypothesis | A hybrid OOF predictor using cubic features for speed/current/voltage outputs and quadratic features for the other outputs improves equal-weight mean R² over a common quadratic model. · predicts: Grouped OOF mean per-variable R² gain is >0.003. · refines H3 | inconclusive |
| T7 | 2 | test | The target-wise hybrid improved held-out-drive mean R² by 0.00875, with unchanged scores on weaker targets and cubic gains on speed/current/voltage. | supported |

Sessions: [s01](20261204-153313-study-ev-structured-0.4-32493-m001-root-test-r1/s01.md) · [s02](20261204-153313-study-ev-structured-0.4-32493-m001-root-test-r1/s02.md)

## The agent's notes at the end

```
ding.
- H1 supported (grouped recording OOF prediction): adding speed level and recent change improved next-step Δcurrent R² by 0.01132 beyond current level/recent change. H2 supported: adding current history improved Δvoltage R² by 0.07380. These are predictive links, not intervention-confirmed causal edges.
- H3 supported: grouped OOF quadratic state-only change model exceeded linear model by 0.02567 mean per-variable R²; quadratic mean 0.12107. Prior submission #1 scored validation R² 0.1186, beating the 0.097 VAR reference.
- H4 refuted: nested grouped ridge on the full quadratic basis scored 0.10971 vs OLS 0.12107 (gain −0.01137); selected alpha was 0.1 in each outer fold, while stronger penalties were worse. Do not infer all shrinkage methods fail; the tested grid/specification did not help.
- H5 heater_w→current_a predictive gain was +0.00157, below preregistered 0.002. This neither establishes nor excludes a physical heater load effect; drive modes and model misspecification remain alternatives.
- H6 cubic all-target model underperformed quadratic (mean 0.11923 vs 0.12107; −0.00185), despite gains on speed/current/voltage; it worsened low-variation HVAC and ambient targets.
- H7 selective hybrid (cubic on speed/current/voltage, quadratic on remaining outputs) achieved grouped OOF mean 0.12983 vs 0.12107, a +0.00875 gain. This is useful predictive evidence, with some target-selection optimism and no causal proof.
- The hybrid candidate was checked and failed badly on extrapolative stability: 10-step rollout R² −264, 1-SD push movement 1.05 data ranges and 3-SD pushes diverged. I restored the known quadratic model with `python build_model.py` rather than submit the higher-OOF but unstable hybrid. The restored model/graph/equations are the same quadratic form behind submission #1. No second validation submission was made.
- Graph ranks speed→current and current→voltage highest; all other directed pairs remain listed as untested (heater→current ranked low after its subthreshold screen). Graph should be interpreted as evidence ranking, not a fully identified causal graph.

## What to try next
- Investigate target-wise nonlinear improvements with stability regularization or bounded physical dynamics. Use grouped CV and a truth-free rollout/push check before considering submission; the selective cubic gain is promising but unsafe as fit.
- Replicate H1/H2 on different grouped folds or with a second method, and use residualized/conditional edge screens with drive-level uncertainty before making graph absences. Predictive telemetry links are confounded by common driving demand.
- Try stable transformations / feature selection on HVAC and weakly varying variables, and compare against the quadratic reference on grouped held-out drives. Preserve independent validation for final feedback.
- Scripts: `report.py`, `pair_test.py`, `model_eval.py`, `build_model.py`, `ridge_test.py`, `heater_screen.py`, `cubic_test.py`, `hybrid_test.py`, `build_hybrid.py`.
```
