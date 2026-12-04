# Evidence pack: m001-minimal-sel

Training systems only. Held-out systems are not shown. Scores: graph AUROC against the true graph; equation term precision/recall; causal check: interventional R² under a 3 SD push (particles, grid; 1 = perfect, VAR(1) gets 0.30 on particles and 0.99 on grid) or correlation with measured knockouts (biology; VAR(1) 0.02).

## biology, replicate 0 (`20261204-151311-study-biology-structured-0.4-42354-m001-minimal-sel-r0`)

Tree: 3 hypotheses, 1 roots, max depth 1; calls: 30 (16 bash, 2 check, 2 submit).

Spent $0.041; 2 submissions; refusals: 1 in all: 1× [observation] Protocol: re-running report.py (exit 0) did not reproduce the numbers you record

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | A weak, approximately linear dependence of one-step gene expression changes on the current expression state generalizes across per | pooled leave-one-recording-out change R² for ridge alpha=1 > 0.05 | 0.0811 | supported | – |
| H2 | 2 | H1 | prediction | Adding fixed time/phase features to a ridge model of one-step changes improves leave-one-recording-out performance across the thre | pooled LOSO change R², state plus linear-time and post-500 indicator r > 0.1 | -1.44 | refuted | – |
| H3 | 2 | H1 | prediction | A diagonal (each gene's change depends only on its own current level) ridge predictor generalizes with positive pooled leave-one-r | pooled LOSO change R² for self-only ridge alpha=1 > 0.05 | 0.0678 | supported | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 1 | 0.1175 | 0.586 | – | 0.324 | The system shows weak state-dependent short-term dynamics in training, but data are insufficient to identify causal regulatory edges confidently. Submitted dyna |
| #2 | 2 | 0.1175 | 0.586 | – | 0.324 | The most defensible predictive account is weak approximately linear state dependence: all-training ridge regression predicts one-step changes modestly better th |

## grid, replicate 1 (`20261204-151318-study-grid-structured-0.4-42363-m001-minimal-sel-r1`)

Tree: 3 hypotheses, 2 roots, max depth 1; calls: 19 (11 bash, 0 check, 0 submit).

Spent $0.032; 0 submissions; refusals: 1 in all: 1× [hypothesis] Protocol: an existence claim needs a test with error control. Make the statistic

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | magnitude | The relative phase kinematics are well approximated by phi_i(t+dt)-phi_i(t)=dt*(w_i-w1). | minimum per-recording and per-phase increment R² for dt*(w_i-w1) > 0.95 | 0.987 | supported | 8/8 |
| H2 | 1 |  | magnitude | The power network has direct swing-equation coupling on bus-pair lines (1,2), (1,5), (2,3), (2,4), (3,4), (4,5); the other four bu | worst-recording gap: min(active K) - max(abs(inactive K)) > 1 | 1.26 | supported | 18/18 |
| H3 | 1 | H2 | prediction | Frequency acceleration follows swing dynamics: a bus-specific constant power term, local linear damping, and equal-and-opposite si | minimum held-recording pooled frequency-increment R² > 0.2 | 0.234 | supported | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|

## biology, replicate 1 (`20261204-151312-study-biology-structured-0.4-42367-m001-minimal-sel-r1`)

Tree: 4 hypotheses, 3 roots, max depth 1; calls: 33 (18 bash, 2 check, 1 submit).

Spent $0.041; 1 submissions; refusals: 2 in all: 1× [hypothesis] Unknown rival State-dependent structure is too recording-specific and persistenc; 1× [test] Unknown hypothesis H1; record the hypothesis first.

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | A strongly shrunken linear state-to-change model captures a small amount of dynamics that generalizes across these recordings bett | pooled leave-one-recording-out change R² of standardized linear ridge  > 0 | 0.0157 | supported | – |
| H2 | 1 |  | magnitude | The perturbation onset and removal intervals have substantially larger changes than ordinary within-phase intervals in training, c | event-interval mean change norm / non-event mean change norm > 1.5 | 2 | supported | – |
| H3 | 2 |  | prediction | A self-state-only linear change model is more transferable across the three recordings than the full 10-gene state model, because  | LOSO macro change R² difference (self-only minus full, alpha 100) > 0 | 0.0606 | supported | – |
| H4 | 2 | H3 | prediction | The self-only shrinkage model has a repeatable positive cross-recording predictive gain over persistence, not just a pooled artifa | mean of three held-out recording macro change R² scores > 0.05 | 0.0791 | supported | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 1 | -2.7175 | 0.546 | – | 0.117 | The observed system has strong intervention-related transients, while state-only ridge dynamics provide only a tiny pooled leave-one-recording-out gain and are  |

## grid, replicate 0 (`20261204-151318-study-grid-structured-0.4-42364-m001-minimal-sel-r0`)

Tree: 3 hypotheses, 2 roots, max depth 1; calls: 24 (12 bash, 1 check, 0 submit).

Spent $0.033; 0 submissions; refusals: 4 in all: 1× [hypothesis] Unknown rival All-pairs or common smooth phase motion explains the apparent coup; 1× [test] Unknown hypothesis H2; record the hypothesis first.; 1× [hypothesis] about: unknown variable in {'source': '1', 'target': '2', 'present': True}; use ; 1× [test] Protocol: re-running topology_test.py (exit 0) did not reproduce the numbers you

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | Each relative phase evolves as d(phi_i)/dt = w_i - w1 (i=2..5), with sampled change approximated by dt times the instantaneous fre | R² of phase-increment regression > 0.98 | 0.989 | supported | 8/8 |
| H2 | 1 |  | prediction | The direct phase-coupling links among buses are 1–2, 1–5, 2–3, 2–4, 3–4, and 4–5; force on each endpoint depends on the signed sin | minimum across six asserted edges of leave-one-recording-out relative  > 0.01 | 0.0477 | supported | 12/12 |
| H3 | 1 | H2 | prediction | A sparse swing-equation predictor (local frequency damping, constant injection, and only the six screened sine-coupled bus links,  | relative held-out SSE improvement over VAR(1) > 0 | 0.00112 | supported | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|

## particles, replicate 1 (`20261204-151318-study-particles-structured-0.4-42398-m001-minimal-sel-r1`)

Tree: 6 hypotheses, 3 roots, max depth 2; calls: 37 (17 bash, 2 check, 2 submit).

Spent $0.044; 2 submissions; refusals: 1 in all: 1× [test] A test needs a result and a verdict: supported, refuted or inconclusive.

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | Acceleration of the four particles contains a shared direct dependence on other particles' positions, beyond own position and velo | fractional reduction in leave-one-recording-out acceleration MSE > 0.05 | 0.00259 | refuted | 6/16 |
| H2 | 1 |  | prediction | Other particles' positions linearly affect each particle's acceleration, consistent with coupled spring-like forces. | fractional reduction in leave-one-recording-out acceleration MSE > 0.05 | 0.00435 | refuted | 6/16 |
| H3 | 1 |  | prediction | Each particle's acceleration is predictably controlled by its own position and velocity (a self-restoring, damped oscillator compo | fractional acceleration MSE reduction relative to fold-mean predictor > 0.05 | 0.0613 | supported | 4/4 |
| H4 | 1 | H3 | prediction | The self-restoring force is detectably nonlinear and benefits from a cubic position term in addition to linear self-position and d | fractional reduction in leave-one-recording-out acceleration MSE from  > 0.01 | 0.219 | supported | 4/4 |
| H5 | 1 | H4 | prediction | Cross-particle position interactions improve acceleration prediction beyond a nonlinear self-force model. | fractional reduction in leave-one-recording-out acceleration MSE from  > 0.01 | 0.00717 | refuted | 6/12 |
| H6 | 2 | H4 | prediction | RK4 integration using coefficients refit on the other two recordings reduces grouped leave-one-recording-out one-step transition S | fractional reduction in pooled LO recording transition SSE, RK4 vs Eul > 0.001 | 0.000282 | refuted | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 | 1 | 0.6188 | 0.602 | 0.80 / 0.73 | -1.417 | Particles follow kinematic position updates and predominantly individual nonlinear damped oscillations: xdot_i=v_i, while vdot_i is well predicted by a cubic se |
| #2 (chosen) | 2 | 0.6202 | 0.602 | 0.80 / 0.73 | 0.941 | Each particle behaves predominantly as an independent damped cubic self-oscillator: xdot_i=v_i and vdot_i=c0_i+c1_i*x_i+c3_i*x_i^3+c4_i*v_i. Grouped recording t |

## particles, replicate 0 (`20261204-151317-study-particles-structured-0.4-42349-m001-minimal-sel-r0`)

Tree: 5 hypotheses, 2 roots, max depth 2; calls: 38 (21 bash, 2 check, 1 submit).

Spent $0.054; 1 submissions; refusals: 1 in all: 1× [test] Protocol: re-running test_cross.py (exit 0) did not reproduce the numbers you re

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | existence | Each particle's velocity directly drives its own position increment, with coefficient near the 0.05 s sampling interval. | minimum absolute t statistic among four own-velocity coefficients > 5 | 993 | supported | 4/4 |
| H2 | 1 |  | prediction | The acceleration dynamics have a substantial nonlinear self-position restoring component: adding each particle's own cubic positio | mean leave-one-recording-out R² improvement from adding target self x³ > 0.1 | 0.206 | supported | 4/4 |
| H3 | 1 | H2 | prediction | Other particles' positions directly affect particle acceleration, beyond each particle's own Duffing-like position and velocity dy | mean leave-one-recording-out R² improvement from adding other position > 0.005 | 0.00558 | supported | 6/12 |
| H4 | 2 | H3 | prediction | Nearest-neighbor position coupling contributes reproducibly to acceleration beyond each particle's own position, cubic restoring f | mean LOO R² improvement from local neighbor positions > 0.003 | 0.00584 | supported | 6/6 |
| H5 | 2 | H3 | prediction | Distant (non-neighbor) positions add negligible out-of-recording predictive value to acceleration once local neighbor positions an | mean LOO R² improvement from adding distant positions < 0.001 | -0.000262 | supported | 6/6 |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 2 | 0.6212 | 1 | 1.00 / 1.00 | -1.428 | Positions advance approximately kinematically from their own velocities. Accelerations follow a nonlinear Duffing-like own-position force with damping and local |


## Archive (training systems only; selection and test scores are hidden from you)

| node | parent | change | prompt words | graph AUROC | supported claims true | refuted claims false | causal check |
|---|---|---|---|---|---|---|---|
| root | – | root | 840 | 0.76 | 0.91 | 0.23 | 0.44 |
| minimal | – | root | 777 | 0.68 | 0.93 | 0.41 | 0.10 |
| gen-1 | – | root | 1061 | 0.85 | 0.72 | 0.94 | 0.06 |
| gen-3 | – | root | 880 | 0.76 | 0.74 | 0.00 | 0.49 |
| g1c1 | gen-1 | Replace the single sentence about group results with an explicit boundary on whe | 1081 | 0.90 | 0.56 | – | 0.41 |
| g1c2 | gen-1 | Replace the deficiency-handling sentence in Decide so failed behavioral checks c | 1078 | 0.90 | 0.72 | 0.95 | 0.42 |

## Setup audit

Generated by `uv run csd harness-audit`, from the code and the run records. The study audits ask how one agent worked; this asks what the setup does to every agent. Findings feed the meta-loop's evidence pack.

## 1. Task definitions

| system | description words | variables named in it | time step stated | causal sentences naming a true edge (text leak) | held-out data in the workspace |
|---|---|---|---|---|---|
| particles | 27 | 4 of 8 | yes (0.05 s, in the brief) | none | none |
| grid | 36 | 4 of 9 | yes (0.05 s, in the brief) | none | none |
| ev | 38 | 7 of 7 | yes (1.0 s, in the brief) | none | none |
| biology | 50 | 2 of 10 | yes (50.0 s, in the brief) | none | none |
| climate | 107 | 4 of 4 | yes (1.0 month, in the brief) | none | latest year 2015 (held-out starts 2016): none |

Not yet checked by code (see [TASKS.md](../docs/TASKS.md)): units per variable, an anonymized twin for the recall control, and whether each scored item is identifiable from the data ([IDENTIFIABILITY.md](../docs/IDENTIFIABILITY.md)).

## 2. Tools

From 51 studies with a turn-level trace (C004 onwards).

| tool / entry | share of calls | failed or refused |
|---|---|---|
| bash | 51% | 5% |
| record:test | 16% | 16% |
| record:hypothesis | 14% | 7% |
| record:decision | 6% | 0% |
| record:observation | 5% | 35% |
| submit | 4% | 3% |
| check | 4% | 2% |

Schema sizes (fields): record 0.2 10, 0.3 17, 0.4 18; check 0.
One `record` tool serves four entry kinds, so the model fills fields that do not belong to the kind (seen in C001).

Optional fields actually used: decision.about 3, decision.alternatives 15, decision.parent 1, decision.test_type 110, hypothesis.about 193, hypothesis.alternatives 27, hypothesis.parent 88, hypothesis.rival 43, hypothesis.test_type 232, observation.about 1, observation.alternatives 2, observation.test_type 55, test.about 1, test.alternatives 267, test.test_type 229

## 3. Protocol rules: how often each fires (refusals per study)

| rule | structured (31) | structured-0.2 (27) | structured-0.4 (45) |
|---|---|---|---|
| data report first | 0.00 | 0.00 | 0.00 |
| pre-registered criterion | 0.00 | 0.00 | 0.00 |
| verdict follows the criterion | 0.00 | 0.00 | 0.00 |
| alternatives before supported | 0.00 | 0.00 | 0.00 |
| scripts reproduce | 0.97 | 0.00 | 1.11 |
| existence needs error control | 0.00 | 0.00 | 0.33 |
| test type given | 0.00 | 0.00 | 0.00 |
| cite supported only | 0.00 | 0.00 | 0.00 |
| script in the workspace | 0.00 | 1.07 | 0.56 |
| unknown hypothesis | 0.03 | 0.00 | 0.04 |
| unknown variable in about | 0.06 | 0.00 | 0.02 |
| other | 0.10 | 0.04 | 0.11 |

A rule at 0.00 everywhere never binds: either the agent complies or the rule is dead. A rule well above 1 per study is friction: each refusal costs a turn of 20.

## 4. Prompts

| prompt | words | placeholders |
|---|---|---|
| `prompts/study_minimal_0.4.md` | 777 | allowed_imports, submissions |
| `prompts/study_structured.md` | 671 | allowed_imports, submissions |
| `prompts/study_structured_0.2.md` | 436 | allowed_imports, submissions |
| `prompts/study_structured_0.4.md` | 840 | allowed_imports, submissions |
| `prompts/study_system.md` | 290 | allowed_imports, submissions |
| `results/generations/gen-1/prompt.md` | 1061 | allowed_imports, submissions |
| `results/generations/gen-1-flawed-evidence/prompt.md` | 1082 | allowed_imports, submissions |
| `results/generations/gen-2/prompt.md` | 1244 | allowed_imports, submissions |
| `results/generations/gen-3/prompt.md` | 880 | allowed_imports, submissions |

## 5. Runtime: how the turn budget is spent

| arm | studies | turns per study | episodes using all 20 turns | context growth within an episode (last / first turn tokens) | seconds per turn | turns lost to refusals | bash failure rate | harness errors | $ per study |
|---|---|---|---|---|---|---|---|---|---|
| gpt-6-luna · structured | 1 | 40.0 | 100% | 11.0× | 3.1 | 3.0 | 0% | 0 | 0.062 |
| gpt-6-sol · structured | 5 | 40.0 | 100% | 7.7× | 3.4 | 1.8 | 1% | 0 | 0.854 |
| gpt-6-luna · structured-0.4 | 10 | 39.6 | 90% | 8.3× | 4.3 | 1.1 | 7% | 0 | 0.058 |
| gpt-6-sol · structured-0.4 | 5 | 39.2 | 80% | 6.3× | 3.6 | 1.4 | 2% | 0 | 0.904 |
| gpt-6-luna · structured-0.4 · gen 1 | 10 | 39.9 | 95% | 7.3× | 4.1 | 3.0 | 5% | 0 | 0.059 |
| gpt-6-luna · structured-0.4 · gen 2 | 10 | 39.9 | 95% | 6.9× | 4.5 | 2.6 | 5% | 0 | 0.061 |
| gpt-6-luna · structured-0.4 · gen 3 | 10 | 39.3 | 75% | 8.7× | 4.4 | 2.4 | 4% | 0 | 0.061 |

Every episode that uses all 20 turns ended on the step limit: the budget, not the agent, decided when to stop.

## 6. Evaluation: how much truth, how much precision

| system | truth | pairs scored | causal check |
|---|---|---|---|
| particles | full (simulator) | 56 | interventions |
| grid | full (simulator) | 72 | interventions |
| ev | partial: physics labels | 14 | none yet |
| biology | gold-standard graph | 90 | knockouts (measured) |
| climate | partial: theory labels, recall-prone | 9 | lead-6 forecast |

Replicates: 2 per system per condition (1 for Sol). Interval widths, from [EVALUATION.md](EVALUATION.md): held-out graph AUROC about ±0.15; pooled claim shares ±0.1 to ±0.3. Differences smaller than that are not established.

## 7. The meta-loop

| generation | analyst | cost | evidence pack (chars) | prompt problems | changes (prompt / code) |
|---|---|---|---|---|---|
| gen-1 | gpt-6-sol | $0.040 | 14322 | none | 3 / 0 |
| gen-1-flawed-evidence | gpt-6-sol | $0.044 | 14395 | none | 3 / 1 |
| gen-2 | gpt-6-sol | $0.048 | 14790 | none | 4 / 0 |
| gen-3 | gpt-6-sol | $0.065 | 20102 | none | 3 / 1 |
| lost-call | gpt-6-sol | $0.254 | – | none | 0 / 0 |

**The analyst's track record** ([predictions.json](generations/predictions.json)): 7 predicted effects scored; held 3, failed 3, partly (below gen-0's 0.44) 1. Fact checks of cited evidence: see [META-LOOP.md §5](../docs/META-LOOP.md#5-reviews-of-the-analysts-feedback).

Known failure modes of the meta-loop so far: evidence-pack fidelity (numbers cut, refusals truncated) misled the analyst twice; no selection, so a worse generation became the parent; the prompt grows each generation.

## 8. Methods the agents used (from the scripts behind their recorded claims)

Share of studies whose recorded scripts use each technique. Nothing here was given as code: the agents wrote it. A method that rises after a prompt names it is induced; one that appears unprompted is emergent.

| method | gpt-6-luna · structured (26) | gpt-6-luna · structured-0.2 (27) | gpt-6-luna · structured-0.4 (10) | gpt-6-luna · structured-0.4 · gen 1 (10) | gpt-6-luna · structured-0.4 · gen 2 (10) | gpt-6-luna · structured-0.4 · gen 3 (10) | gpt-6-sol · structured (5) | gpt-6-sol · structured-0.4 (5) |
|---|---|---|---|---|---|---|---|---|
| least squares | 100% | 100% | 100% | 90% | 100% | 100% | 80% | 100% |
| ridge / lasso / sparse regression | 27% | 48% | 40% | 0% | 10% | 30% | 60% | 60% |
| term libraries (SINDy-like) | 12% | 11% | 10% | 0% | 0% | 0% | 0% | 20% |
| nonlinear / curve fitting | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| finite differences | 88% | 85% | 100% | 60% | 60% | 70% | 60% | 100% |
| simulation / rollout | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| F-test / Wald / likelihood ratio | 4% | 7% | 20% | 20% | 0% | 0% | 0% | 0% |
| p-values / t-tests | 0% | 4% | 60% | 70% | 50% | 0% | 0% | 80% |
| HAC / robust standard errors | 4% | 4% | 10% | 20% | 30% | 10% | 0% | 40% |
| bootstrap / permutation | 8% | 7% | 20% | 10% | 10% | 40% | 20% | 0% |
| cross-validation / held-out | 23% | 22% | 30% | 10% | 30% | 40% | 40% | 60% |
| correlation / lagged correlation | 100% | 22% | 100% | 100% | 100% | 100% | 100% | 100% |
| conditional independence / partial correlation | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| transfer entropy / mutual information / CCM | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| spectral / Fourier | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| kernels / trees / neural / GP | 0% | 7% | 0% | 0% | 0% | 0% | 0% | 20% |
| symbolic regression / equation search | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |


## Your track record: predicted effects and outcomes

- gen 1: separate existence from prediction; never refute existence on a predictive threshold → refuted claims false up: 0.23 → 0.94 (held)
- gen 1: coverage ledger; episode 2 for unexamined branches → roots per study up: 3.5 → 4.3 (held)
- gen 1: check as a gate before submitting → causal check, training up: 0.44 → 0.06 (failed)
- gen 2: reproducible-recording workflow → reproducibility refusals down: 27 → 3 (held)
- gen 2: typed pair-status ledger; group tests do not settle pairs → supported claims true up: 0.72 → 0.67 (failed)
- gen 2: staged evidence plan; at least two branches → roots per study up: 4.3 → 3.6 (failed)
- gen 2: check as a design loop → causal check, training up: 0.06 → 0.32 (partly (below gen-0's 0.44))