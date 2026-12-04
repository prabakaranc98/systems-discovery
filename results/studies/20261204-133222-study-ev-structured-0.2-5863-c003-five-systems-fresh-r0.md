# Study: ev · `20261204-133222-study-ev-structured-0.2-5863-c003-five-systems-fresh-r0`

Experiment E007 · harness agent-study 0.2.2 · model `gpt-6-luna` · 2 episodes · $0.0556 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.938 | – | 0.123 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.128 | 0.123 | 0.938 | – | One-step changes are dominated by nonlinear operating-point effects in speed, current, and voltage: battery current is strongly associated with speed change and voltage change; speed and current also have weaker mutual p |
| 2 (chosen) | 2 | 0.128 | 0.123 | 0.938 | – | The telemetry is best modeled for one-step increments with a regularized nonlinear state predictor: cubic polynomial features of all seven current state variables explain most predictable speed, current and voltage chang |

## Discovery trace (lab notebook)

2 observations, 7 hypotheses (5 supported, 2 refuted), 7 tests, 2 decisions; 207 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 242 drive recordings, 1 Hz rows, with discrete/flat telemetry likely mixed driving and accessory loads. Initial rows show speed changing rapidly while heater/AC/OAT/SOC stay flat; current and voltage can change in steps. Need learn within-recording derivatives and not cross recording bound | inconclusive |
| H1 | 1 | hypothesis | Vehicle motion and electrical load are coupled: speed change is predictably associated with present battery current and speed, while current change is associated with current operating speed/current. Accessory states and weather are likely mostly piecewise constant and weak predictors of their own c | inconclusive |
| T1 | 1 | test | tests H1 with `test1.py`: On held-out recordings, quadratic ridge on all seven states gave per-target increment R² [speed .523, current .064, voltage .234, SOC .005, OAT -.001, heater .002, AC -.002], mean .118. Removing current from speed's features (state set speed, voltage, SOC, OAT, heater, AC)  | supported |
| H2 | 1 | hypothesis | Voltage changes may reflect the electrical operating point (especially current and voltage), while SOC changes may reflect discharge current integrated through a battery capacity and SOC quantization; non-electric thermal/accessory increments are mostly unforecastable from instantaneous state. · pre | inconclusive |
| T2 | 1 | test | tests H2 with `test2.py`: Degree-3 polynomial ridge on held-out recordings improved mean increment R² to .125 (speed .561, current .075, voltage .253, SOC .002, OAT -.003, heater -.002, AC -.010). Voltage R² with all inputs was .234 at degree 2; excluding current fell to .028, whereas excluding spee | supported |
| D1 | 1 | decision | Use target-increment cubic polynomial regression because group-held-out testing beat quadratic/linear and validation preprocessing yields an internally measured mean R² around 0.127; fit coefficients on all training transitions and emit the exact same model in model.py. The graph includes physical c | inconclusive |
| H3 | 1 | hypothesis | The cubic increment model trained on all training recordings will generalize to unseen validation recordings and its exported equations will reproduce the model's polynomial increments closely. · predicts: One-step validation mean R² will exceed 0.12, and direct evaluation of equations.json will dif | inconclusive |
| T3 | 1 | test | tests H3 with `verify_model.py`: Validation increments scored mean R² 0.12749; per variable [speed .5333, current .0868, voltage .2613, SOC .0037, OAT .0003, heater .0054, AC .0017]. Direct equation evaluation on 100 random validation states differed from model.py increments by maximum 0.0330, due t | supported |
| H4 | 1 | hypothesis | Using sparse, target-specific polynomial inputs and ridge penalties can reduce nuisance terms and improve prediction of the three learnable increments (speed, current, voltage) compared with the all-input cubic model. · predicts: On held-out recordings, at least one target's increment R² will improv | inconclusive |
| T4 | 1 | test | tests H4 with `test4.py`: On the same recording-group holdout, target-specific small cubic input sets did not outperform all-state models. All inputs gave speed R² .5608 (smallest relevant speed set speed/current/voltage .5377), current .0758 (vs best reduced .0672), and voltage .253 (vs best reduce | refuted |
| O2 | 2 | observation | This is episode 2 using the same EV telemetry task. The prior submission scored validation increment R² 0.1275. Prior grouped-recording tests found learnable one-step changes primarily in speed, current, voltage; SOC, ambient temperature, heater and AC changes were almost unpredictable from instanta | inconclusive |
| H5 | 2 | hypothesis | The prior global cubic ridge model's fixed regularization is not necessarily optimal across targets or polynomial degrees; separate target-specific ridge strength and polynomial degree may improve held-out mean increment R², particularly for the learnable speed/current/voltage targets. · predicts: A | inconclusive |
| T5 | 2 | test | tests H5 with `tune.py`: Two grouped-recording holdouts: common degree-3, normalized lambda .001 baseline mean R² .1254 and .1346. Target-wise best over degree/penalty grid averaged .1307 and .1408. Speed remained near .56; current improved up to .092/.109 with degree 4; voltage .253/.287 (degree 3  | supported |
| H6 | 2 | hypothesis | A robust target-specific final model can use degree-3 features for speed, degree-4 for current and voltage with moderate ridge penalties, while weakly learnable outputs are best handled by a constant training-mean increment rather than flexible polynomials. · predicts: On additional recording-group  | inconclusive |
| T6 | 2 | test | tests H6 with `test6.py`: Three additional recording-group splits gave baseline cubic mean R² .1212, .1274, .1207. The proposed hybrid (degree-4 current and voltage with low penalties, constant mean weak outputs) scored .1262, .1161, .0966. It boosted current inconsistently but degraded voltage seve | refuted |
| H7 | 2 | hypothesis | Blending a degree-4 current-change model with the more stable cubic current model may retain some current improvement while reducing split-specific overfit; speed and voltage should stay on the cubic baseline. · predicts: An ensemble with modest degree-4 weight for current should improve current R²  | inconclusive |
| T7 | 2 | test | tests H7 with `test7.py`: Across five grouped-recording holdouts, replacing 25% of cubic current-change prediction with a degree-4 model (lambda .001) raised the mean score on all five: baseline means .1253,.1345,.1212,.1274,.1207 versus .1270,.1360,.1228,.1297,.1221 (about +.0017 average). Current  | supported |
| D2 | 2 | decision | Keep the empirically stable cubic all-target model and add a conservative 25% ensemble of a degree-4 ridge model only for current_a increments. The grouped tests showed consistent, small gains from this blend, whereas replacing the voltage model or fully trusting degree 4 was unstable. Continue to r | inconclusive |

Sessions: [s01](20261204-133222-study-ev-structured-0.2-5863-c003-five-systems-fresh-r0/s01.md) · [s02](20261204-133222-study-ev-structured-0.2-5863-c003-five-systems-fresh-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes — EV telemetry

The second submission improved validation mean one-step increment R² from 0.1275 to 0.1281 (VAR reference 0.0971). It kept the all-state cubic ridge model and blended 25% of a degree-4 model into the current_a increment only. This conservative change was selected after grouped-recording tests: the blend improved mean R² on all five tested folds, whereas full degree-4 models were less robust. Final validation per-variable R²: speed 0.5333, current 0.0911, voltage 0.2613, SOC 0.0037, OAT 0.0003, heater 0.0054, AC 0.0017. Centered-basis `model.py` and expanded raw-monomial `equations.json` agreed within 1e-9 over random validation states; each per-target equation is a polynomial in the permitted terms. Graph links remain partly physically motivated, not causally established by these observational tests.

What to try next: test recording-level context or lagged dynamics if the interface is expanded to allow them; assess higher-order/current models with nested grouped cross-validation rather than selecting on one split. Current-only degree-4 was unstable and voltage degree-4 frequently overfit. Keep all recordings separated when forming transitions. Also check equations against the centered implementation because raw polynomial expansion can be cancellation-prone at high state magnitudes. The final episode's target-specific blend gained only ~0.0006 validation R² overall, so avoid claiming a large gain.
```
