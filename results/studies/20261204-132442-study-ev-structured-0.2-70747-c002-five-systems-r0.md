# Study: ev · `20261204-132442-study-ev-structured-0.2-70747-c002-five-systems-r0`

Experiment E007 · harness agent-study 0.2.1 · model `gpt-6-luna` · 2 episodes · $0.0503 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.562 | – | 0.127 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.132 | 0.127 | 0.562 | – | One-second dynamics are forecastable with target-specific ridge-polynomial maps of the current telemetry state. Grouped drive-held-out tests show robust nonlinear predictive skill concentrated in speed/current/voltage, a |
| 2 | 2 | 0.132 | 0.127 | 0.562 | – | The system shows a strong predictive dependence of next-step voltage change on current, while the remaining channels are weakly predictable from the measured instantaneous state. The submitted change model uses targetwis |

## Discovery trace (lab notebook)

2 observations, 6 hypotheses (5 supported, 1 refuted), 6 tests, 4 decisions; 262 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 151,414 rows across 242 separate drives; validation has 59,448 rows across 81. All seven state channels are present; sample values show long-hold/discrete update behavior in SOC and auxiliary loads, and telemetry should be differenced only within recordings. The carried playbook reports pr | inconclusive |
| H1 | 1 | hypothesis | Battery current is a direct driver of terminal voltage response at the next sample; conditioning on the other measured channels, adding current_a should improve prediction of Δvoltage_v on unseen drives. Speed alone may be a weaker direct predictor of Δcurrent_a. · predicts: On recording-held-out fo | inconclusive |
| T1 | 1 | test | tests H1 with `test_edges.py`: Grouped 5-fold out-of-drive linear ridge Δ prediction: current_a→Δvoltage_v full R² 0.179463 vs omit-current 0.027128 (increment +0.152334); speed_kmh→Δcurrent_a +0.000935; speed→Δvoltage −0.000835. Other screened increments to Δcurrent: SOC +0.00718, heater +0.00144,  | supported |
| H2 | 1 | hypothesis | A regularized target-specific polynomial map from the current seven-channel state to one-second changes captures nonlinear short-horizon telemetry response better than linear VAR when evaluated on held-out recordings; response is strongest for speed and voltage, while auxiliary target dynamics shoul | inconclusive |
| T2 | 1 | test | tests H2 with `test_poly.py`: Five-fold GroupKFold by recording. Target-specific polynomial model out-of-fold per-variable ΔR² [0.55235, 0.06625, 0.24023, 0.00285, −0.00442, −0.03221, −0.00252], mean 0.11750. Matching standardized linear grouped model: [0.40460, 0.05657, 0.17642, 0.00219, −0.00061,  | supported |
| D1 | 1 | decision | Carry forward a nonlinear predictive model but treat its fitted terms as forecasting relationships, not automatically causal edges. The grouped conditional increment is very strong for current_a→voltage_v and near zero for speed_kmh→current_a; graph will state only the supported non-self direction r | inconclusive |
| H3 | 1 | hypothesis | The exported predictor and symbolic equations will encode the same fitted one-step polynomial changes, and the full-training fit will retain predictive skill on separate validation drives. · predicts: Evaluating equations.json on validation rows will match model.py predicted changes numerically (max | inconclusive |
| T3 | 1 | test | tests H3 with `verify_model.py`: On validation drives, fitted model per-target ΔR² [0.537849, 0.087396, 0.274530, 0.004902, 0.001805, 0.010256, 0.004426], mean 0.131595. Symbolic polynomial equations and model.py changes matched with maximum absolute discrepancy 2.99e−10. Equations retain all non-ne | supported |
| O2 | 2 | observation | Train contains 151,414 rows in 242 separate drives and validation 59,448 rows in 81 drives. Channels are highly persistent; telemetry has apparent quantization/hold segments. Carried model is targetwise polynomial ridge on adjacent within-drive Δ-state, with validation ΔR² 0.1316 (speed 0.538, curre | inconclusive |
| H4 | 2 | hypothesis | The carried polynomial settings are not necessarily optimal; tuning degree and ridge strength for the two informative targets (speed and voltage) can improve generalization across unseen drives. · predicts: On held-out recording folds, at least one tested target-specific configuration will exceed th | inconclusive |
| T4 | 2 | test | tests H4 with `tune.py`: Fixed 3-fold recording-held-out ΔR²: speed carried degree-4/alpha-300 = 0.55167; degree-3/alpha-300 = 0.55910 (+0.00743), while degree-4/alpha-1000 = 0.55530. Voltage carried degree-3/alpha-1 = 0.26190; degree-3/alpha-10 = 0.26227 (negligible), degree-4/alpha-10 = 0.22981 an | supported |
| D2 | 2 | decision | Target-specific tuning gave a repeatable grouped-CV gain for speed from reducing polynomial degree, while voltage favors retaining the carried cubic model. I will keep the causal graph conservative and now check whether retuning noisy low-skill auxiliary channels yields any worthwhile CV gains befor | inconclusive |
| H5 | 2 | hypothesis | The low-skill non-speed channels may be harmed by overly flexible / weakly regularized polynomial predictors; stronger regularization or simpler degrees can improve held-out-drive Δ prediction. · predicts: On grouped folds, one or more of current, SOC, OAT, heater, or AC will have higher R² than its | inconclusive |
| T5 | 2 | test | tests H5 with `tune_aux.py`: 3-fold recording-held-out ΔR² (carried → best tested): current 0.07951 (degree3, α=1) → 0.08034 (degree3, α=100); SOC 0.00327 → 0.00351 (degree2, α=10000); OAT −0.00207 → 0.00001 (degree1, α=10000); heater −0.14521 → 0.00235 (degree2, α=10000); AC −0.00247 → 0.00376 (deg | supported |
| D3 | 2 | decision | The grouped validation strongly exposes overfitting in the cubic heater and AC fits, with quadratic alternatives positive; OAT is best treated as nearly constant. I will update speed to cubic, use targetwise CV alternatives for weak channels, and leave voltage cubic/current-to-voltage graph unchange | inconclusive |
| H6 | 2 | hypothesis | The targetwise CV-tuned model will improve the complete seven-channel one-step ΔR² on the independent validation drives compared with the previously submitted model. · predicts: The modified model's mean validation ΔR² will exceed the previous submitted score of 0.1316. | inconclusive |
| T6 | 2 | test | tests H6 with `verify_model.py`: Modified model validation per-variable ΔR² = [0.53378, 0.08690, 0.27453, 0.00454, 0.00026, 0.00604, 0.00314], mean 0.12988, below previous submitted mean 0.1316. Raw-monomial equations and model.py predictions agree to max absolute Δ 3.1e−11. The changed model was no | refuted |
| D4 | 2 | decision | Although simpler weak-channel models improved one fixed grouped-CV split, the combined artifact scored 0.12988 on validation versus 0.1316 for the established model. Given the directly measured independent-drive result and only one submission opportunity remaining, I reject those changes and restore | inconclusive |

Sessions: [s01](20261204-132442-study-ev-structured-0.2-70747-c002-five-systems-r0/s01.md) · [s02](20261204-132442-study-ev-structured-0.2-70747-c002-five-systems-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 learnings / next run

- For EV telemetry, form adjacent transitions within each recording. A grouped five-fold evaluation (held out whole drives) is essential; random row splitting leaks drive-specific conditions.
- Target-specific ridge polynomial features from the current measured state materially improve prediction: this run's full-training validation mean ΔR² = 0.131595 vs VAR reference ~0.097. Gains come mainly from speed and voltage, while SOC/OAT/heater/AC remain near zero. Reproduce exact target subsets/degrees/alphas from playbook.
- Strong predictive conditional increment for current_a→Δvoltage_v: +0.152 R² in grouped linear model. speed_kmh→Δcurrent_a increment ~0.00094. Treat graph conservatively: current→voltage only; do not convert polynomial predictor inputs or lag correlations directly into causal edges.
- Only numpy/scipy are available; sklearn imports fail. Implement grouped splits and ridge with numpy.
- If exporting equations by converting standardized polynomial coefficients to raw monomials, keep tiny coefficients: threshold 1e−10 caused a large mismatch because small coefficients multiply large raw powers; retaining through 1e−20 matched model to <3e−10.

## Try next
1. See whether a restrained additive spline / piecewise-linear model for speed or voltage improves whole-drive held-out score without damaging validation robustness.
2. Test physical load clues via increments conditioned on speed/current/voltage and drive context; investigate heater/ac settings changes as quasi-interventions. Keep graph edge criteria preregistered, and separate predictive evidence from causation.
3. Keep auxiliary targets heavily regularized unless grouped validation confirms improvement; verify equation/model agreement before submission.

## Episode 2 learnings
- Grouped 3-fold CV showed the carried speed polynomial degree 4/alpha 300 had ΔR² 0.5517, while degree 3/alpha 300 reached 0.5591; voltage cubic remained preferable to degree 2/4. CV-only retuning of weak channels suggested stronger regularization and degrees 1–2, especially for heater/AC.
- Important caution: combining these CV changes reduced the independent validation score from 0.131595 to 0.129884. Per-channel validation also worsened slightly across every target. Refit the prior best settings for final submission; final #2 reproduced 0.1316. Do not assume a single grouped fold tuning gain transfers to the held-out drive distribution.
- `fit_artifacts.py` and `verify_model.py` regenerate and verify the final equations/model; equation expansion agrees with `model.py` predictions to <3e-10. Keep the sole conservative graph edge current_a→voltage_v, supported by the prior grouped conditional-increment test.
```
