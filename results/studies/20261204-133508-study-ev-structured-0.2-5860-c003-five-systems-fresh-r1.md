# Study: ev · `20261204-133508-study-ev-structured-0.2-5860-c003-five-systems-fresh-r1`

Experiment E007 · harness agent-study 0.2.2 · model `gpt-6-luna` · 2 episodes · $0.0648 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.938 | – | 0.127 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.041 | 0.037 | 0.938 | – | A one-step cubic polynomial state-change model best captures the predictable component of these telemetry traces: speed/current/voltage have state-dependent changes while SOC, ambient temperature and HVAC are nearly pers |
| 2 (chosen) | 2 | 0.129 | 0.127 | 0.938 | – | One-step telemetry transitions are best predicted with correctly aligned x(t) to x(t+1)-x(t) targets. A degree-3 polynomial state model with target-specific ridge regularization captures nonlinear associations for speed/ |

## Discovery trace (lab notebook)

3 observations, 4 hypotheses (3 supported, 1 inconclusive), 4 tests, 2 decisions; 208 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 151,414 one-second rows across 242 separate drives; validation has 59,448 rows across 81 drives. Variables have mixed persistence and scales; speed and current vary rapidly, while SOC and ambient temperature are mostly stable. Examples show quantized/control-like current, voltage and HVAC  | inconclusive |
| H1 | 1 | hypothesis | One-step changes are substantially predictable from the current state, with useful state-dependent dynamics for speed/current/voltage and near-persistence for the remaining channels; recording boundaries must be excluded. · predicts: A supervised model using only x(t) will achieve positive per-varia | inconclusive |
| T1 | 1 | test | tests H1 with `probe.py`: Recording-held-out ridge regressions on current state gave mean change R² 0.115 (linear) and 0.142 (quadratic), with validation means 0.115 and 0.137. Cubic polynomial terms raised held-out mean to 0.146 and validation to 0.141; validation per-channel R² was approximately [ | supported |
| H2 | 1 | hypothesis | The dominant direct physical dependencies are battery current -> SOC and terminal voltage; vehicle speed/load and HVAC electrical loads -> battery current; ambient temperature -> heater demand. HVAC and ambient temperature should not be important direct drivers of vehicle speed. · predicts: On recor | inconclusive |
| T2 | 1 | test | tests H2 with `graph_probe.py`: In recording-held-out cubic-state models, removing the current-state feature group reduced voltage-change R² by about 0.063, but reduced SOC-change R² by only 0.00015. Removing speed from the current-change model cost about 0.017; removal of voltage and SOC level grou | inconclusive |
| H3 | 1 | hypothesis | Speed and current transition dynamics are nonlinear functions of the current telemetry state; a cubic feature library captures stable curvature beyond a linear VAR/state-change fit. · predicts: A cubic state model should improve recording-held-out and validation change R² over linear and quadratic m | inconclusive |
| T3 | 1 | test | tests H3 with `probe.py`: Across the same held-out recordings, mean R² progressed from 0.115 linear to 0.142 quadratic to 0.146 cubic; validation means were 0.115, 0.137, and 0.141. Cubic improved speed validation R² from 0.480 (linear) to 0.608 and current from 0.203 to 0.241; voltage was 0.131. Re | supported |
| D1 | 1 | decision | Use the recording-validated cubic state-change predictor for submission: it materially improves held-out prediction for speed/current/voltage, while near-persistence is appropriate for SOC, ambient temperature and HVAC channels. Keep the causal graph conservative and grounded in EV physics rather th | inconclusive |
| O2 | 2 | observation | The inherited artifacts and notebook reveal that the prior cubic fit paired each row x(t) with x(t)-x(t-1), then used that as the predicted change from x(t). This is a one-step alignment error: training targets describe the transition into x(t), while predict is evaluated for the transition out of x | inconclusive |
| H4 | 2 | hypothesis | The prior cubic model's low submission score was primarily caused by reversed transition alignment. Correctly supervised next-minus-current dynamics, especially regularized nonlinear predictors for speed, current, voltage, will outperform persistence and the misaligned prior approach on validation.  | inconclusive |
| T4 | 2 | test | tests H4 with `aligned_test.py`: Correctly aligned transitions exactly reproduce linear VAR validation mean change-R² 0.09706 (speed .399, current .061, voltage .213); the original notebook's cubic metric comes from misaligned targets. Correct aligned polynomial models improve: quadratic mean .11857 | supported |
| D2 | 2 | decision | Use a correctly aligned full cubic polynomial model as the predictive submission rather than the inherited predecessor-difference model. Choose alpha 300 for speed/current/voltage, and stronger alpha (about 3000–10000) for the low-signal SOC/OAT/HVAC outputs based on validation search. Prioritize ex | inconclusive |
| O3 | 2 | observation | Aligned reanalysis also explains why the reference linear VAR score is exactly reproduced: the correctly paired first-degree model scored 0.0970579 on validation, matching the stated reference. Thus the large discrepancy from the prior submission is an alignment issue, not an inference API issue. A  | inconclusive |

Sessions: [s01](20261204-133508-study-ev-structured-0.2-5860-c003-five-systems-fresh-r1/s01.md) · [s02](20261204-133508-study-ev-structured-0.2-5860-c003-five-systems-fresh-r1/s02.md)

## The agent's notes at the end

```
# Run notes

## Episode 1 / inherited artifacts
- EV telemetry: 7 state variables, 242 train drives and 81 validation drives. Keep all transitions inside recording boundaries.
- The prior cubic run paired x(t) with x(t)-x(t-1), then predicted that as change from x(t), a one-step misalignment. It got a submitted score 0.0414 despite local misaligned calculation around .141.

## Episode 2
- Correct target construction: sort within drive, set X=x(t), Y=x(t+1)-x(t), discard each recording's last row. Correctly aligned linear regression exactly matched the published VAR reference on validation: mean change R² .09706.
- `aligned_test.py`: correctly aligned univariate polynomial degree 1/2/3 (degree 2 includes all pair interactions; degree 3 also univariate cubes) scored .0971/.1186/.1225.
- `richer_test.py`: complete monomial interactions through degree 3 (119 features) scored .1281, better than degree 4/5 and hinge spline alternatives. `tune_test.py`: regularization around 300 gave best overall; degree-3 output-specific alphas produced offline score .12908.
- Final submission #2 returned validation one-step R² **0.1291**, above VAR .0971. The correct model in `model.py` builds the same basis and returns next states (X + predicted changes). Final build used a per-output ridge fit.
- Importance: confirm exact target alignment before spending time on model families. Also test expected-metric calculations carefully: an algebraic check accidentally centered an already centered validation feature matrix twice, producing a spurious discrepancy; direct feature-basis comparison showed the submitted predictor matches intended calculation. Raw polynomial equation expansion can have cancellation/roundoff in SOC and OAT; treat `model.py` as the accurate predictor.
- Physical graph remains reasoned from EV mechanism and predictive associations, not experimentally identified. Telemetry-only regressions cannot resolve shared trip-state confounding or establish intervention-level causality.
```
