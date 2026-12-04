# Study: ev · `20261204-143247-study-ev-structured-0.4-67364-c007-gen1-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0565 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.938 | – | 0.093 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.097 | 0.093 | 0.938 | – | The best-supported findings this episode are recording-held-out, within-drive-demeaned conditional linear lag associations: current_a(t) with voltage_v(t+1) change (estimated positive coefficient, contrary to the prespec |
| 2 | 2 | 0.097 | 0.093 | 0.938 | – | The telemetry supports repeatable measured-state conditional predictive associations current_a→voltage_v and speed_kmh→current_a (H2/H4, independently replicated by H8/H9), but these observational regressions do not esta |

## Discovery trace (lab notebook)

1 observations, 9 hypotheses (5 supported, 4 inconclusive), 9 tests, 1 decisions; 183 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 151,414 rows in 242 recordings (length 181–4,116); validation 59,448 rows in 81 recordings (186–2,452). All listed fields have zero missing values, and t increments by exactly one second within recordings. Ranges/units, lag-one autocorrelations and strongest pooled cross-correlations are p | inconclusive |
| H1 | 1 | hypothesis | Within-recording changes in SOC have a nonzero linear conditional association with current_a at the preceding second, controlling for all seven measured state levels and elapsed time; interpret as a candidate direct lagged effect only under no omitted time-varying confounding. · predicts: On confirm | inconclusive |
| H2 | 1 | hypothesis | Within-recording voltage changes have a nonzero linear conditional association with current_a at the preceding second, controlling all measured state levels and elapsed time; candidate direct lagged effect conditional on measured state. · predicts: In confirmation recordings, current_a coefficient f | inconclusive |
| H3 | 1 | hypothesis | OAT has a nonzero linear conditional association with the next heater power change after controlling measured state and elapsed time; this is a candidate control-response branch, not an assumed causal edge. · predicts: Confirmation regression estimates a negative OAT coefficient for Δheater_w with c | inconclusive |
| H4 | 1 | hypothesis | Speed has a nonzero linear conditional association with the next current change after controlling all measured state levels and elapsed time; candidate driving-demand branch. · predicts: Confirmation regression estimates a negative speed_kmh coefficient for Δcurrent_a with cluster-robust two-sided p | inconclusive |
| T1 | 1 | test | tests H1 with `conditional_edges.py`: current_a->soc_pct: beta_std=-0.0146201466 se=0.00687229975 t=-2.12740235 p=0.0354334248795 direction_ok=False. Confirm set has 121 recordings and 76896 rows. | inconclusive |
| T2 | 1 | test | tests H2 with `conditional_edges.py`: current_a->voltage_v: beta_std=0.576282614 se=0.027069914 t=21.2886755 p=1.45769974951e-42 direction_ok=False. Confirm set has 121 recordings and 76896 rows. Nonzero conditional association is supported by p<0.0125, but the estimated sign is positive, opposite t | supported |
| T3 | 1 | test | tests H3 with `conditional_edges.py`: oat_c->heater_w: beta_std=0.00267924245 se=0.00421483684 t=0.635669316 p=0.526202389097 direction_ok=False. Confirm set has 121 recordings and 76896 rows. | inconclusive |
| T4 | 1 | test | tests H4 with `conditional_edges.py`: speed_kmh->current_a: beta_std=0.0344041646 se=0.00693859686 t=4.95837491 p=2.36391687206e-06 direction_ok=False. Confirm set has 121 recordings and 76896 rows. Nonzero conditional association is supported by p<0.0125, but estimated sign is positive, opposite pr | supported |
| H5 | 1 | hypothesis | At least one of heater_w or ac_w has a nonzero linear conditional association with the next current change after controlling for all seven state levels and elapsed time (group is explicitly ‘at least one’, not every edge). · predicts: In the held-out recording subset, at least one of the two load co | inconclusive |
| T5 | 1 | test | tests H5 with `conditional_loads.py`: heater_w->current_a: beta_std=-0.012150614 se=0.00778200043 t=-1.56137411 p=0.121068951905 direction_ok=True; ac_w->current_a: beta_std=-0.00389614333 se=0.0061271842 t=-0.635878276 p=0.526066638287 direction_ok=True. Min p=0.121068951905; 121 confirmation recor | inconclusive |
| H6 | 1 | hypothesis | A ridge model using the seven measured states at time t predicts one-second changes on unseen recordings better than persistence. · predicts: Mean per-variable R² of predicted changes exceeds 0.01 on a recording-held-out confirmation half, where zero-change persistence is R²=0; ridge penalty chosen  | inconclusive |
| D1 | 2 | decision | Episode 2 coverage choice: before tuning prediction, extend the unresolved ambient-temperature/heater-control branch (H3) with a preregistered nonlinear conditional test on a recording-held-out confirmation subset. This examines a distinct driver class and does not treat H3's linear inconclusive res | inconclusive |
| H7 | 2 | hypothesis | Within-recording OAT has a nonlinear conditional association with the next heater_w change beyond a linear effect, controlling all seven measured state levels and elapsed time; this is observational predictive structure, not proof of direct causation. · predicts: On the prespecified confirmation rec | inconclusive |
| T6 | 2 | test | tests H7 with `test_H7.py`: confirm_recordings=121 rows=76775 nonlinear_wald_chi2=3.65744608757 df=2 p=0.16061853972 beta_oat2=-0.0185569410395 beta_oat3=0.0182138799371 | inconclusive |
| T7 | 2 | test | tests H6 with `test_H6.py`: selected_lambda=0.01; confirmation mean R²=0.09769633277033861 across variables; per-variable R² speed=0.4150431370714952, current=0.06322379619558705, voltage=0.2019581769733807, SOC=0.00217992156581559, OAT=-0.00037747874821159044, heater=0.0010923226636173622, AC=0.000 | supported |
| H8 | 2 | hypothesis | The measured-state conditional association between current_a at t and Δvoltage_v replicates as nonzero on the complementary, even-indexed training recordings; it remains a predictive association rather than identified battery physics. · predicts: Within-recording-demeaned all-state/time regression g | inconclusive |
| H9 | 2 | hypothesis | The measured-state conditional association between speed_kmh at t and Δcurrent_a replicates as nonzero on the complementary, even-indexed training recordings; it is an observational predictive association, not proof speed directly causes current. · predicts: Within-recording-demeaned all-state/time  | inconclusive |
| T8 | 2 | test | tests H8 with `test_H8_H9.py`: current_a->voltage_v: beta_std=0.560315591008 se=0.0308953244972 t=18.1359348098 p=3.53907916417e-36, even recordings n=121. | supported |
| T9 | 2 | test | tests H9 with `test_H8_H9.py`: speed_kmh->current_a: beta_std=0.0346620505077 se=0.00859231526435 t=4.0340757341 p=9.68000915961e-05, even recordings n=121. | supported |

Sessions: [s01](20261204-143247-study-ev-structured-0.4-67364-c007-gen1-r1/s01.md) · [s02](20261204-143247-study-ev-structured-0.4-67364-c007-gen1-r1/s02.md)

## The agent's notes at the end

```
ording demeaned Δtarget on all measured levels and a time polynomial, with cluster-robust inference by recording.

## Findings / evidence IDs
- H2/T2: current_a(t) has a strong nonzero conditional association with Δvoltage_v on 121 held-out recordings, beta standardized +0.5763, cluster SE 0.02707, p=1.46e-42, family threshold .0125. The observed sign is opposite the preregistered negative expectation. This is conditional predictive evidence only; internal battery state, temperature and timing remain unmeasured.
- H4/T4: speed_kmh(t) has a conditional association with Δcurrent_a, beta standardized +0.03440, cluster SE .00694, p=2.36e-6 (same four-test cutoff). Sign is opposite the expected negative direction; road grade, torque demand, acceleration and regen remain plausible common causes.
- H1/T1 current→SOC was inconclusive (beta −.01462, p=.0354, cutoff .0125); not an absence result. H3/T3 OAT→heater inconclusive (beta .00268, p=.526). H5/T5 group of heater/AC→current inconclusive: heater p=.121, AC p=.526. No absence was established.
- H6 was registered but not run/recorded before episode limit. No prediction conclusion should cite it.

## Submission / diagnostics
- `model.py` is a full-training ridge fit to one-step changes; equations are forecasting terms, not causal discoveries. Grouped CV selected lambda=.01; internal recording-held-out mean per-variable change R²=.0977, but that test was not recorded. Submission #1 validation mean one-step change R²=.0965, essentially the supplied VAR(1) .0971.
- Truth-free check: rollout change R²=.099 at 1 step and .124 at 10; largest 10-step push move .41 of data range (1 SD), .60 (3 SD); 56 terms; graph lists 42/42 directed non-self pairs. Dense graph scores are provisional rankings, not evidence. Model breadth/dynamics need improvement and causal edges should not be inferred from ridge terms.

## Episode 2 agenda
- Carry forward unresolved H1/H3/H5, and explicitly examine an untested driver class/rival before tuning the predictor: e.g. AC/heater controls versus ambient temperature, speed/current with a confounding driver-demand rival, and SOC/voltage internal-state direction. Seek conditional, recording-held-out estimates with nonlinear terms / lag structure and error control; use independent recording confirmation and distinguish observational association from causal direct effect.
- If spending an inference test on a null/non-significant association, use equivalence bounds or a direct absence design; do not call nonsignificance refutation. Ensure the reported sign is included in the registered criterion. Keep hypotheses, scripts, and exact printed statistics reproducible.
- Replace dense ridge equations with simple baselines plus parsimonious nonlinear/physical equations only where evidence supports; check rollout and pushed stability, then submit. Submission 1 was no better than reference VAR; one submission remains in the current episode only if protocol allows, with next episode starting fresh.
```
