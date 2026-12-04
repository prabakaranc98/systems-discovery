# Study: ev · `20261204-153313-study-ev-structured-0.4-32486-m001-gen-1-test-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0656 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.708 | – | 0.093 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.097 | 0.093 | 0.708 | – | Real-world telemetry supports three qualified relationships: current_a has a family-wise-error-controlled conditional association with next voltage_v and SOC changes in independent validation drives; acceleration history |
| 2 | 2 | 0.097 | 0.093 | 0.708 | – | The checked model is a one-second, state-only linear transition forecast for telemetry. It treats current_a→voltage_v and current_a→soc_pct as the strongest tested conditional-association candidates, not intervention-ide |

## Discovery trace (lab notebook)

1 observations, 10 hypotheses (6 supported, 1 refuted, 3 inconclusive), 10 tests, 3 decisions; 223 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 151,414 rows across 242 separate recordings (length 181–4116, median 525); validation has 81 recordings (length 186–2452, median 529). No missing values in the seven variables. Units and ranges: speed 0–132.08 km/h, current −250.5–113.5 A (negative discharge), voltage 345.5–395.5 V, SOC 9. | inconclusive |
| H1 | 1 | hypothesis | On independent validation recordings, speed_kmh at t has a nonzero linear conditional association with the next one-second change in current_a, after controlling for all seven state values at t and the preceding one-second current_a change. · predicts: The recording-cluster-robust coefficient for sp | inconclusive |
| H2 | 1 | hypothesis | On independent validation recordings, current_a at t has a nonzero linear conditional association with the next one-second change in voltage_v, after controlling for all seven state values at t and the preceding voltage_v change. · predicts: The recording-cluster-robust current coefficient has Holm- | inconclusive |
| H3 | 1 | hypothesis | On independent validation recordings, current_a at t has a nonzero linear conditional association with the next one-second change in soc_pct, after controlling for all seven state values at t and the preceding SOC change. · predicts: The cluster-robust current coefficient has Holm-adjusted two-sided | inconclusive |
| H4 | 1 | hypothesis | On independent validation recordings, oat_c at t has a nonzero linear conditional association with the next one-second change in heater_w, after controlling for all seven state values at t and the preceding heater_w change. · predicts: The cluster-robust OAT coefficient has Holm-adjusted two-sided p | inconclusive |
| T1 | 1 | test | tests H1 with `conditional_edges.py`: validation cluster-robust OLS coefficient 0.0508 (SE 0.0909), raw p=0.578, Holm p=0.578 | inconclusive |
| T2 | 1 | test | tests H2 with `conditional_edges.py`: validation cluster-robust OLS coefficient 0.6304 (SE 0.0405), raw p=6.13e-26, Holm p=2.45e-25 | supported |
| T3 | 1 | test | tests H3 with `conditional_edges.py`: validation cluster-robust OLS coefficient -0.001916 (SE 0.000599), raw p=0.00199, Holm p=0.00596 | supported |
| T4 | 1 | test | tests H4 with `conditional_edges.py`: validation cluster-robust OLS coefficient -0.2795 (SE 0.1668), raw p=0.0978, Holm p=0.196 | inconclusive |
| H5 | 1 | hypothesis | Adding the previous one-second speed_kmh change improves out-of-recording prediction of the next current_a change beyond a linear model using all state values at t and the previous current_a change, when coefficients are fitted on training drives. · predicts: The validation Δcurrent R² gain is great | inconclusive |
| H6 | 1 | hypothesis | Heater and AC power together improve out-of-recording prediction of the next current_a change beyond the other state values at t and the previous current_a change, with coefficients fitted on training drives. · predicts: The validation Δcurrent R² gain is greater than 0.001. | inconclusive |
| T5 | 1 | test | tests H5 with `branch_prediction.py`: Δcurrent validation R² baseline 0.174415, with prior Δspeed 0.185764; gain=0.0113493 | supported |
| T6 | 1 | test | tests H6 with `branch_prediction.py`: Δcurrent validation R² baseline 0.174289, with heater+AC 0.174415; gain=0.0001259 | refuted |
| H7 | 1 | hypothesis | The fitted linear current-state transition model in model.py, trained on train recordings, achieves mean validation R² above 0.05 for one-step state changes. · predicts: Mean per-variable Δ R² on independent validation recordings exceeds 0.05, with persistence as zero reference. | inconclusive |
| T7 | 1 | test | tests H7 with `score_model.py`: Validation per-variable R²: speed 0.39914, current 0.06102, voltage 0.21257, SOC 0.00339, OAT 0.00039, heater 0.00179, AC 0.00115; mean=0.097064 | supported |
| D1 | 1 | decision | Prioritize verified conditional associations current_a→voltage_v and current_a→soc_pct (Holm-controlled validation tests) and the demonstrated out-of-recording predictive contribution of speed-change history to current change. Do not describe these as identified direct intervention effects. HVAC pow | inconclusive |
| D2 | 2 | decision | Episode 2 strategy: carry forward H1 and H4 as unresolved, H6 only as a refuted useful-prediction threshold (not absence), and H2/H3/H5/H7 as single-study supported. In line with the agenda, first test the previously unexamined HVAC driver class with separate conditional-association estimates for he | inconclusive |
| H8 | 2 | hypothesis | At least one of heater_w→current_a or ac_w→current_a has a nonzero linear conditional association with the next one-second current_a change on independent validation drives, controlling for all seven state values at t and the previous current_a change; this is an observed conditional association, no | inconclusive |
| T8 | 2 | test | tests H8 with `hvac_edges.py`: heater_w→current_a beta=0.0034716730, SE=0.0094526577, t=0.36727, Holm p=0.71438776; ac_w→current_a beta=−0.0001745020, SE=0.0001095608, t=−1.59274, Holm p=0.23032408; MIN_HOLM_P=0.2303240797251368 | inconclusive |
| H9 | 2 | hypothesis | At least one of current_a→voltage_v or current_a→soc_pct replicates as a nonzero linear conditional association with the next one-second target change in previously unused training drives, controlling for all seven values at t and the prior change in that target. · predicts: Across these two pre-spe | inconclusive |
| T9 | 2 | test | tests H9 with `current_replicate.py`: voltage_v coefficient=0.02339320137, SE=0.00092924388, t=25.17445, Holm p=4.13700552e-69; soc_pct coefficient=−5.44718974e-05, SE=1.33957839e-05, t=−4.06635, Holm p=6.47071861e-05; MIN_HOLM_P=4.137005518095809e-69 | supported |
| H10 | 2 | hypothesis | At least one of oat_c→heater_w or oat_c→ac_w has a nonzero linear conditional association with the next one-second HVAC-power change on the training recordings, given all contemporaneous states and the previous change of that target. · predicts: Minimum Holm-adjusted p-value for the two pre-specifie | inconclusive |
| T10 | 2 | test | tests H10 with `oat_hvac.py`: heater_w coefficient=0.00200314369, SE=0.00701199242, Holm p=0.77537323; ac_w coefficient=0.01998564664, SE=0.00877500983, Holm p=0.04725848275; MIN_HOLM_P=0.047258482748082316 | supported |
| D3 | 2 | decision | The new conditional-association tests do not convert prediction into causal evidence: H8 is inconclusive despite H6's prior refuted useful-prediction threshold. H9 replicates the current_a-to-electrical-target conditional-association family on train recordings (min adjusted p≈4.1e−69); both target-s | inconclusive |

Sessions: [s01](20261204-153313-study-ev-structured-0.4-32486-m001-gen-1-test-r0/s01.md) · [s02](20261204-153313-study-ev-structured-0.4-32486-m001-gen-1-test-r0/s02.md)

## The agent's notes at the end

```
 (speed→current conditional coefficient) and H4 (OAT→heater) unresolved; H6 remains only a refuted .001 useful-prediction threshold for the joint HVAC-power block, not an absence claim.
- H8: On validation drives, heater_w and ac_w coefficients for next Δcurrent, controlling all seven current states plus prior Δcurrent, were not significant as a Holm family (minimum adjusted p=.2303). This is inconclusive for existence. The existing H6 low prediction gain does not contradict/exclude a conditional effect.
- H9: Replication of the current_a→{voltage_v,soc_pct} conditional-association family on the training drives (all state controls plus prior target change; drive-cluster SE; Holm over two outcomes) passed, min adjusted p=4.14e−69. Both printed adjusted values were below .05, but registered group decision is “at least one”; this remains observational association, not intervention identification. H2/H3 remain the individual validation conditional-association results.
- H10: On training drives, group oat_c→{heater_w,ac_w} had min Holm p=.04726, driven by the ac_w coefficient; the heater_w coefficient was not significant (p=.775). The group result is marginal and not an individual causal edge. OAT's mostly between-drive variation and HVAC mode/driver confounding are unresolved; H4 (validation OAT→heater) remains inconclusive.
- Coverage ledger: supported conditional associations: current_a→voltage_v (H2; replicated within H9 family), current_a→soc_pct (H3; replicated within H9 family). Predictive claim: speed history→current change (H5), not an identified contemporaneous direct edge. Group-only at-least-one association: OAT→HVAC (H10), individual member unresolved. H1 and H4 unresolved. H6 prediction threshold refuted only; H8 is inconclusive on individual HVAC→current effects. Other ordered pairs are untested or screen-ranked; keep them in the graph provisionally, do not call them absent. New tests use recording-cluster errors and family adjustment but do not address unmeasured causes, nonlinear regime effects or interventions.
- Pre-submit `check`: training rollout change R² .100 at 1 step, .124 at 10; largest 10-step displacement after 1-SD/3-SD pushes .41/.63 data ranges; 56 equation terms, graph lists 42/42 pairs. This checks numerical behavior only. Validation mean one-step change R² from the state-only model is .0971, close to the provided VAR(1) .097; earlier per-target performance was highly uneven. Baseline equations include all contemporaneous linear predictors and do not encode prior speed change, drive regime, or HVAC thermostat modes. Treat them as predictive approximation, not causal equations.
- Strategy change: submit checked linear baseline rather than tuning beyond available state-only features. Keep every directed pair in graph; the highest scores denote H2/H3-supported conditional associations and H5 predictive plausibility, not proven direct causes. Graph and equation terms are necessarily more provisional than the tested claims.
```
