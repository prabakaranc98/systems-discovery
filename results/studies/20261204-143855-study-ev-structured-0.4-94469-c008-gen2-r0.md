# Study: ev · `20261204-143855-study-ev-structured-0.4-94469-c008-gen2-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0552 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.562 | – | 0.093 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | -0.001 | -0.001 | – | – | Observed telemetry supports three limited conditional predictive associations: current_a at t predicts residual voltage_v change at t+1 beyond other state variables; speed_kmh adds a very small unique prediction gain for |
| 2 (chosen) | 2 | 0.097 | 0.093 | 0.562 | – | The recording-disjoint conditional prediction tests support information from current_a for voltage_v changes, speed_kmh for current_a changes, and heater_w for current_a changes, controlling for the other measured state  |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (1 open, 3 supported, 1 inconclusive), 4 tests, 5 decisions; 203 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train: 151414 rows, 242 recordings, lengths min/median/max {'min': 181.0, 'median': 525.0, 'max': 4116.0}; validation: 59448 rows, 81 recordings, lengths {'min': 186.0, 'median': 529.0, 'max': 2452.0}. Units speed_kmh km/h, current_a A (negative discharge), voltage_v V, soc_pct %, oat_c °C, heater_w | inconclusive |
| H1 | 1 | hypothesis | Conditional predictive-effect evidence: current_a at t adds out-of-recording predictive information for voltage_v change at t+1 beyond the six other contemporaneous state variables (including voltage_v). This is not an identified causal effect. · predicts: A model trained on the predesignated even-n | inconclusive |
| H2 | 1 | hypothesis | Conditional predictive-effect evidence: current_a at t adds out-of-recording predictive information for voltage_v change at t+1 beyond the six other contemporaneous state variables (including voltage_v). This is not an identified causal effect. · predicts: A model trained on the predesignated even-n | inconclusive |
| H3 | 1 | hypothesis | Conditional predictive-effect evidence: speed_kmh at t adds out-of-recording predictive information for current_a change at t+1 beyond the six other contemporaneous state variables (including current_a); this is not an identified causal effect. · predicts: The conditional model with speed_kmh improv | inconclusive |
| T1 | 1 | test | tests H1 with `pairtest.py`: current_a -> voltage_v: 121 confirmation recordings, relative_SSE_reduction=0.17917046, bootstrap_2.5pct=0.16430287, bootstrap_97.5pct=0.19234981 | supported |
| T2 | 1 | test | tests H3 with `pairtest.py`: speed_kmh -> current_a: 121 confirmation recordings, relative_SSE_reduction=0.00105178, bootstrap_2.5pct=0.00034753, bootstrap_97.5pct=0.0017332 | supported |
| D1 | 1 | decision | Coverage status after pair tests: current_a -> voltage_v and speed_kmh -> current_a have recording-split conditional predictive-effect support (H1/H3), not identified causal effects. No individual absence has been tested. Unresolved branches include heater/ac load -> current, oat_c -> heater_w, curr | inconclusive |
| H4 | 1 | hypothesis | Conditional predictive-effect evidence: heater_w at t adds predictive information for current_a change at t+1 beyond the other six state values; this observational association would not identify a causal effect because accessory settings and common electrical demand may confound it. · predicts: Addi | inconclusive |
| T3 | 1 | test | tests H4 with `loadtest.py`: heater_w -> current_a: 81 confirmation recordings, relative_SSE_reduction=0.00310957, bootstrap_2.5pct=0.00107093, bootstrap_97.5pct=0.0057038 | supported |
| D2 | 2 | decision | Episode 2 carries forward H1/H3/H4 and all unresolved pairs from notes. Following the precommitted agenda, test the untested battery-accounting branch current_a -> soc_pct before predictor tuning. Use a fixed recording-id holdout (id % 3 == 1) reserved before inspecting this pair; fit on the other t | inconclusive |
| H5 | 2 | hypothesis | Conditional predictive-effect evidence claim: current_a at t adds information for soc_pct change at t+1 beyond the other six observed state variables under a linear, pooled transition model. This is one targeted individual-pair test, not a claim about all battery-related pairs; it is not an identifi | inconclusive |
| T4 | 2 | test | tests H5 with `test_soc.py`: fit_recordings=161; confirmation_recordings=81; confirmation_transitions=50079; relative_SSE_reduction=4.806277500937638e-05; bootstrap_2.5pct=-0.00048287316539926626; bootstrap_97.5pct=0.0003888801580788434 | inconclusive |
| D3 | 2 | decision | Built a training-only linear VAR(1) differential model (56 constant/linear terms), replacing the failed persistence candidate. `check` reports change R² 0.100 at one step and 0.124 at ten steps; largest 10-step push displacement is 0.41× data range for 1-SD pushes and 0.63× for 3-SD pushes, so this  | inconclusive |
| D4 | 2 | decision | Final model audit: submitted the linear VAR differential model in submission #2. The harness reports validation one-step change R²=0.0971, equal to the stated VAR(1) reference 0.097; this is predictive performance only and does not upgrade any graph edge. Graph audit: H1/H3/H4 are the only individua | inconclusive |
| D5 | 2 | decision | Final file audit confirms graph.json contains 42 unique directed non-self pairs with finite scores; equations.json has seven targets and 56 linear terms. The 39 lower-ranked pairs (including H5) are not uniformly supported: H5 is explicitly inconclusive and the other 38 remain untested; their provis | inconclusive |

Sessions: [s01](20261204-143855-study-ev-structured-0.4-94469-c008-gen2-r0/s01.md) · [s02](20261204-143855-study-ev-structured-0.4-94469-c008-gen2-r0/s02.md)

## The agent's notes at the end

```
ode 2 prioritized this untested battery-accounting branch. Fit on 161 drives with id%3 != 1; held-out confirmation on 81 drives with id%3 == 1; controls were the other six contemporaneous variables. Relative SSE reduction 4.806277500937638e-05; cluster-bootstrap 2.5th percentile -0.00048287316539926626, 97.5th 0.0003888801580788434. Registered lower-bound criterion >0 failed; interval spanning zero does not support absence.
- **Remaining 38 ordered non-self pairs: untested.** There are 42 total directed pairs; 3 supported conditional effects, 1 inconclusive pair, 38 untested. No absence tests were conducted. No pair is an identified causal effect. Graph scores for untested pairs are ranking aids only: mean within-recording descriptive lagged correlations from training, not existence evidence. Scores of the three supported pairs are elevated to put them first; do not read any remaining listed edge as established.

### Causal limitations / rivals
The supported results show conditional predictive information in observed telemetry under the specified linear models and controls. They do not distinguish direct causation from latent battery state, route/driver regime, vehicle control policy, common dynamics, time trends, or unmeasured accessory state. Recording-cluster bootstrap and out-of-recording confirmation address serial dependence within drives and some fitting optimism, not observational confounding. No interventions, valid instruments, or causal identification assumptions were available. H5 is low-information/inconclusive, not tested absence.

## Model, checks, and submissions
Submission #1: persistence, validation R² -0.0013; training check rollout change R² -0.002 at 1 step, -0.012 at 10, no terms. Replaced this with a training-fitted linear VAR(1) differential model (56 constant/linear terms). `check` on training reports change R² 0.100 at 1 step, 0.124 at 10 steps; largest 10-step displacement 0.41× data range at 1-SD pushes and 0.63× at 3-SD pushes; 42/42 graph pairs listed. These checks are modest, training-only predictive and generic stability checks, not causal evidence or proof of realistic interventions. Submission #2 validation one-step change R² 0.0971, matching the stated VAR(1) reference (0.097). Do not interpret this score as graph validation. Equations are predictive model components, not verified mechanisms; cross-variable terms beyond H1/H3/H4 are not edge-supported.

## Graph audit and closure
`graph.json` includes every directed non-self pair, so none are silently omitted as absent. Top scores correspond to H1, H3 and H4. H5 is not promoted to supported; lower scores are only descriptive screening order. No verified absences. This preserves complete pair status even though graph format provides a ranked candidate list. Unresolved: all 38 untested pairs; potential confounding for supported pairs; inconclusive current_a→soc_pct; limited model form and realistic push validation. No further claims of causal edges should be made.
```
