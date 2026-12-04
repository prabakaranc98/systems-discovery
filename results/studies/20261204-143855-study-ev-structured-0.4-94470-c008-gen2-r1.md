# Study: ev · `20261204-143855-study-ev-structured-0.4-94470-c008-gen2-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0600 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.604 | – | 0.093 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.097 | 0.093 | 0.604 | – | Current battery current contains a conditional one-step predictive association with voltage change after adjusting for the observed state and drive fixed effects, confirmed on held-out drives (H1). This is not an identif |
| 2 | 2 | 0.097 | 0.093 | 0.604 | – | Telemetry supports conditional predictive associations current_a -> voltage_v (H1, independently replicated on a pre-reserved subset of training drives as H7) and soc_pct -> voltage_v (H9), using one-step change regressi |

## Discovery trace (lab notebook)

1 observations, 10 hypotheses (3 supported, 7 inconclusive), 10 tests, 6 decisions; 200 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Standalone report executed on both files. Train: 151414 rows, 242 recordings, lengths min/median/max 181/525.0/4116; validation: 59448 rows, 81 recordings, 186/529.0/2452. No missing values. Variables, units and ranges (train; validation): speed_kmh km/h 0.0..132.08; 0.0..123.38. current_a A (negati | inconclusive |
| D1 | 1 | decision | Coverage plan: treat validation recordings as reserved confirmation (do not use them to select pairs or fit coefficients). Use training only for model construction/screening, then test six preselected telemetry branches on validation. For each pair, test the conditional association of source state a | inconclusive |
| H1 | 1 | hypothesis | Conditional predictive association: current_a at t relates to voltage_v change over t→t+1, controlling all other state variables and recording fixed effects. · predicts: The validation coefficient on current_a in a pooled within-recording regression of Δvoltage_v on all seven t-state variables is no | inconclusive |
| H2 | 1 | hypothesis | Conditional predictive association: current_a at t relates to soc_pct change over t→t+1, controlling all other state variables and recording fixed effects. · predicts: The validation coefficient on current_a in a pooled within-recording regression of Δsoc_pct on all seven t-state variables is nonzer | inconclusive |
| H3 | 1 | hypothesis | Conditional predictive association: speed_kmh at t relates to current_a change over t→t+1, controlling all other state variables and recording fixed effects. · predicts: The validation coefficient on speed_kmh in a pooled within-recording regression of Δcurrent_a on all seven t-state variables is no | inconclusive |
| H4 | 1 | hypothesis | Conditional predictive association: oat_c at t relates to heater_w change over t→t+1, controlling all other state variables and recording fixed effects. · predicts: The validation coefficient on oat_c in a pooled within-recording regression of Δheater_w on all seven t-state variables is nonzero. | inconclusive |
| H5 | 1 | hypothesis | Conditional predictive association: heater_w at t relates to current_a change over t→t+1, controlling all other state variables and recording fixed effects. · predicts: The validation coefficient on heater_w in a pooled within-recording regression of Δcurrent_a on all seven t-state variables is nonz | inconclusive |
| H6 | 1 | hypothesis | Conditional predictive association: ac_w at t relates to current_a change over t→t+1, controlling all other state variables and recording fixed effects. · predicts: The validation coefficient on ac_w in a pooled within-recording regression of Δcurrent_a on all seven t-state variables is nonzero. | inconclusive |
| T1 | 1 | test | tests H1 with `confirm.py`: current_a->voltage_v coef=0.02953158732 se=0.001727021466 t=17.099722 p=1.920020234e-28 n=59367 recordings=81 | supported |
| T2 | 1 | test | tests H2 with `confirm.py`: current_a->soc_pct coef=-7.485845089e-05 se=2.935499574e-05 t=-2.5501094 p=0.01267760552 n=59367 recordings=81 | inconclusive |
| T3 | 1 | test | tests H3 with `confirm.py`: speed_kmh->current_a coef=0.01066303112 se=0.005476256162 t=1.9471388 p=0.0550271886 n=59367 recordings=81 | inconclusive |
| T4 | 1 | test | tests H4 with `confirm.py`: oat_c->heater_w coef=-0.4512364467 se=0.316508678 t=-1.4256685 p=0.1578543878 n=59367 recordings=81 | inconclusive |
| T5 | 1 | test | tests H5 with `confirm.py`: heater_w->current_a coef=0.00034903349 se=0.0003140968054 t=1.111229 p=0.2697983398 n=59367 recordings=81 | inconclusive |
| T6 | 1 | test | tests H6 with `confirm.py`: ac_w->current_a coef=-0.0002331678748 se=0.0004875050759 t=-0.4782881 p=0.6337496518 n=59367 recordings=81 | inconclusive |
| D2 | 1 | decision | Confirmation supports only H1's conditional predictive association current_a→voltage_v (Bonferroni-adjusted criterion met); it is not identified causation and no other pair is decided absent. H2–H6 are inconclusive, not refuted. Proceed with an early unconstrained linear change-on-state model as a p | inconclusive |
| D3 | 1 | decision | Created the complete provisional directed-pair ledger in graph.json: 42 non-self pairs included. current_a→voltage_v is ranked first from the H1 confirmation (score .99); all other scores are scaled absolute train lag-one correlations, explicitly screening ranks rather than verified graph status. St | inconclusive |
| D4 | 1 | decision | Early candidate check: 1-step training change R²=.100 mean and 10-step rollout R²=.124; 1-SD and 3-SD pushes over 10 steps have largest moves .41 and .63 of data range (no explosion reported); equations have 56 terms; graph coverage 42/42. Consequences are acceptable as an early predictive candidate | inconclusive |
| D5 | 1 | decision | Submission 1 scored validation one-step change R²=0.0971, essentially matching reference linear VAR(1) 0.0971. This supports no special prediction advantage. Keep the current model as a simple candidate; avoid tuning before unresolved branches are tested in episode 2. Next focus: individually test v | inconclusive |
| D6 | 1 | decision | Selection-boundary audit: required O1 report printed validation raw lagged correlations before H1-H6 were registered. These pairs were chosen from telemetry knowledge/train patterns, but the validation descriptive correlations had also been inspected. Therefore validation is independent of model fit | inconclusive |
| H7 | 2 | hypothesis | On a pre-reserved subset of training drives (recording ID divisible by 5), current_a has a conditional predictive association with next-second voltage_v change, controlling all seven current state variables and recording fixed effects. This is replication of H1, not an identified causal effect. · pr | inconclusive |
| H8 | 2 | hypothesis | On pre-reserved training drives, voltage_v at t has a conditional predictive association with soc_pct change over t to t+1, controlling all seven state variables and recording fixed effects; observational conditional-effect claim only. · predicts: The voltage_v coefficient in the within-recording fi | inconclusive |
| H9 | 2 | hypothesis | On pre-reserved training drives, soc_pct at t has a conditional predictive association with voltage_v change over t to t+1, controlling all seven state variables and recording fixed effects; observational conditional-effect claim only. · predicts: The soc_pct coefficient in the within-recording fixe | inconclusive |
| H10 | 2 | hypothesis | On pre-reserved training drives, oat_c at t has a conditional predictive association with heater_w change over t to t+1, controlling all seven current states and recording fixed effects. · predicts: The oat_c coefficient in the within-recording fixed-effect regression of heater_w change on all seven | inconclusive |
| T7 | 2 | test | tests H7 with `episode2_tests.py`: Selected recordings=49, transitions=29344; current_a->voltage_v coefficient=0.0283375539568, cluster SE=0.00226280637647, t=12.5231899, two-sided p=9.78923451871e-17. | supported |
| T8 | 2 | test | tests H8 with `episode2_tests.py`: Selected recordings=49, transitions=29344; voltage_v->soc_pct coefficient=8.84686595712e-05, cluster SE=0.000320731937536, t=0.2758336455, two-sided p=0.783859927272. | inconclusive |
| T9 | 2 | test | tests H9 with `episode2_tests.py`: Selected recordings=49, transitions=29344; soc_pct->voltage_v coefficient=0.0747283398719, cluster SE=0.0144793188372, t=5.161039736, two-sided p=4.64826718256e-06. | supported |
| T10 | 2 | test | tests H10 with `episode2_tests.py`: Selected recordings=49, transitions=29344; oat_c->heater_w coefficient=-0.86723919318, cluster SE=0.614693948719, t=-1.41084713, two-sided p=0.164738239961. | inconclusive |

Sessions: [s01](20261204-143855-study-ev-structured-0.4-94470-c008-gen2-r1/s01.md) · [s02](20261204-143855-study-ev-structured-0.4-94470-c008-gen2-r1/s02.md)

## The agent's notes at the end

```
irected non-self pairs)
- **Conditional predictive association supported, not identified causation:** current_a -> voltage_v (H1 original validation test; H7 subset replication); soc_pct -> voltage_v (H9 subset test). H1's validation data had selection exposure as documented previously. The second result is a reserved within-training subset, not a genuinely independent population.
- **Inconclusive, not absence:** current_a -> soc_pct (H2); speed_kmh -> current_a (H3); oat_c -> heater_w (H4 and H10); heater_w -> current_a (H5); ac_w -> current_a (H6); voltage_v -> soc_pct (H8).
- **Screened only / untested:** the remaining 34 ordered pairs. No absence-supported pair and no identified causal effects. Raw lag ranking in graph.json is provisional, not an edge decision. In particular, although H9 is supported, graph.json was not revised after the test and still ranks all non-current->voltage edges by the older raw screen; interpret its scores accordingly.
- Important alternatives across battery pairs: common battery state, feedback/control, trends, measurement coupling, autocorrelation, and omitted dynamics. HVAC branch alternatives include control mode, ambient trends, and actuator hysteresis.

## Model and submission audit
- equations.json/model.py from episode 1 remain linear change-on-state OLS predictive components, not mechanistic or causal equations. Episode 2 made no material model revision and did not run `check`; multi-step rollout, stability under pushes, equation adequacy and graph coverage therefore remain unverified in this final episode.
- Submission #2 used the unchanged candidate and received validation one-step R²=.0971, equal to the provided VAR(1) reference .097. Submission #1 was also .0971. There is no demonstrated improvement over VAR.
- Graph retains all 42 pairs, which avoids asserting unsupported absences. But it was not reranked to elevate H9 after this episode; existing ranks on unresolved edges are screening scores only. Do not infer edge status from rank.

## Next-run priorities
1. Start with pair-status ledger above: hold current->voltage and soc->voltage as observational conditional associations, not causal effects; replicate H9 with an independent recording cohort/method and scrutinize voltage/SOC shared latent battery dynamics.
2. Investigate the other screened-but-untested driver classes (vehicle demand/speed, HVAC power/control and battery variables) before model tuning. Register pairs first, reserve confirmation drives, correct multiplicity, and use equivalence tests only if absence claims are intended.
3. Build a simpler candidate and run `check` for rollout, 1/3 SD push stability, term count and graph coverage. Repair failure or document it before submission. Only spend validation submissions on a prespecified prediction improvement.
4. Update graph ranks consistently with statuses: tested conditional associations highest, unresolved ranks explicitly provisional, and do not omit any untested or inconclusive pair.
```
