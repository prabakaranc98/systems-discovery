# Evidence pack: c008-gen2

Training systems only. Held-out systems are not shown. Scores: graph AUROC against the true graph; equation term precision/recall; causal check: interventional R² under a 3 SD push (particles, grid; 1 = perfect, VAR(1) gets 0.30 on particles and 0.99 on grid) or correlation with measured knockouts (biology; VAR(1) 0.02).

## grid, replicate 1 (`20261204-143856-study-grid-structured-0.4-94466-c008-gen2-r1`)

Tree: 3 hypotheses, 2 roots, max depth 1; calls: 41 (28 bash, 0 check, 1 submit).

Spent $0.059; 1 submissions; refusals: 3 in all: 1× [observation] Protocol: re-running observe.py (exit 0) did not reproduce the numbers you recor; 1× [test] The test must name the workspace script that produced it, so it can be traced.; 1× [hypothesis] Protocol: an existence claim needs a test with error control. Make the statistic

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | At least one network-angle sine feature from the candidate bus-pair class improves held-out prediction of one-step frequency chang | fractional reduction in total held-out Δw SSE > 0.05 | 0.225 | supported | – |
| H2 | 1 | H1 | existence | The bus-pair (1,5) angle-difference term has a negative conditional effect on both endpoint frequency changes, after controlling f | minimum of the two negative signed HAC t statistics, min(-t_w1,-t_w5) > 3 | 21.1 | supported | 2/2 |
| H3 | 2 |  | existence | Current w1 has a nonzero conditional association with next-step change in w2, controlling current w2, w3-w5 and all four measured  | two-sided normal-reference HAC p-value for w1 coefficient < 0.01 | 0.705 | inconclusive | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 2 | 0.4539 | 0.607 | 0.52 / 1.00 | 0.323 | A compact fitted model uses Euler frequency dynamics with all current frequencies and incident pairwise sine phase terms, and kinematic phase evolution dphi_i/d |

## biology, replicate 0 (`20261204-143851-study-biology-structured-0.4-94471-c008-gen2-r0`)

Tree: 6 hypotheses, 4 roots, max depth 1; calls: 41 (19 bash, 3 check, 2 submit).

Spent $0.058; 2 submissions; refusals: none

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | At least one of the 18 candidate current-state inputs G1..G10 except the target improves one-step change prediction for G3 or G8 b | held-out fractional SSE reduction for the selected source-target pair > 0.05 | 0.0435 | refuted | – |
| H2 | 1 |  | prediction | At least one of the 90 directed cross-gene pairs improves one-step expression-change prediction beyond target autoregression in a  | recording-2 fractional SSE reduction for selected pair > 0.1 | 0.711 | supported | – |
| H3 | 1 | H2 | existence | For the preselected pair G1→G5, the G1(t) coefficient in a linear model of ΔG5 conditional on the other nine genes' current values | absolute Newey-West HAC(2) t-statistic for G1 coefficient in ΔG5 regre > 2.5 | 2.36 | inconclusive | – |
| H4 | 2 |  | existence | In the independent validation recording, G1 has a nonzero linear conditional association with ΔG5 given all nine other current exp | absolute HAC(2) t statistic for G1 coefficient in ΔG5 model > 3.5 | 0.0534 | inconclusive | – |
| H5 | 2 |  | existence | In the independent validation recording, G8 has a nonzero linear conditional association with ΔG6 given all nine other current exp | absolute HAC(2) t statistic for G8 coefficient in ΔG6 model > 3.5 | 2.03 | inconclusive | – |
| H6 | 2 | H2 | prediction | The training-discovered pair G1→G5 improves one-step ΔG5 prediction beyond current G5 alone in the independent validation recordin | validation fractional SSE reduction for G1 in ΔG5 regression beyond G5 > 0.1 | 0.0825 | refuted | 0/1 |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 | 1 | -0.0526 | 0.609 | – | 0.121 | The train data support one selected out-of-recording predictive association (G1(t) improves forecasting ΔG5 beyond G5(t) in recording 2, after pair selection on |
| #2 (chosen) | 2 | -0.0041 | 0.609 | – | 0.0 | Only limited predictive evidence is supported: training-selected G1→G5 improved ΔG5 prediction in one training recording confirmation (H2), but this is not caus |

## particles, replicate 1 (`20261204-143856-study-particles-structured-0.4-94468-c008-gen2-r1`)

Tree: 7 hypotheses, 5 roots, max depth 1; calls: 40 (19 bash, 1 check, 2 submit).

Spent $0.062; 2 submissions; refusals: none

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | At least one off-diagonal position is conditionally predictive of a particle's next velocity change, given the full current state, | maximum partial F over 12 off-diagonal x_j -> v_i tests > 25 | 18.9 | refuted | 10/16 |
| H2 | 1 |  | prediction | Current velocities predict next position changes as Δx_i ≈ 0.05 v_i for each particle. | minimum R-squared across x1..x4 for Δx versus 0.05*v > 0.9 | 0.988 | supported | 4/4 |
| H3 | 1 | H1 | prediction | The selected pair x4 adds conditional predictive information for next-step v3 change beyond the other current state variables in a | (MSE_reduced-MSE_full)/MSE_reduced on recording 2 > 0.01 | 0.00268 | refuted | 0/1 |
| H4 | 1 |  | prediction | A linear current-state model predicts a meaningful fraction of one-step acceleration variation across all four particles in a held | mean held-out R-squared across four acceleration targets > 0.05 | 0.0642 | supported | – |
| H5 | 2 |  | prediction | At least one nonlinear pairwise relative-position feature improves prediction of next acceleration beyond full linear state on hel | 1 - pooled validation acceleration SSE_augmented / pooled validation a > 0.01 | 0.0168 | supported | 10/16 |
| H6 | 2 |  | prediction | Current velocities jointly improve held-out prediction of next acceleration conditional on current positions. | 1 - pooled validation acceleration SSE_full / pooled validation accele > 0.01 | 0.0149 | supported | – |
| H7 | 2 | H5 | prediction | The training-selected cubic relative-position feature for the x1/x4 pair improves prediction of v4 acceleration beyond full linear | 1 - validation SSE_augmented(v4) / validation SSE_linear(v4) > 0.01 | 0.0246 | supported | 1/2 |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 1 | 0.5228 | 1 | 0.45 / 0.82 | 0.303 | The reliable decided finding is predictive: current velocity predicts its own particle's next position change extremely well under the specified 0.05-s sampling |
| #2 | 2 | 0.5228 | 1 | 0.45 / 0.82 | 0.303 | Physical dynamics are consistent with near-kinematic position updates (Δx≈0.05v) and modest acceleration prediction from current state. Grouped cubic pairwise r |

## particles, replicate 0 (`20261204-143856-study-particles-structured-0.4-94473-c008-gen2-r0`)

Tree: 5 hypotheses, 3 roots, max depth 1; calls: 41 (21 bash, 2 check, 2 submit).

Spent $0.061; 2 submissions; refusals: 2 in all: 1× [hypothesis] Protocol: an existence claim needs a test with error control. Make the statistic; 1× [observation] The observation must name the workspace script that produced it, so it can be tr

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | existence | On discovery recordings 0 and 1, at least one cross-particle position x_j has a nonzero linear conditional association with accele | min(1, 12 × minimum nominal two-sided t-test p-value across 12 foreign < 0.01 | 1.23e-11 | supported | 6/16 |
| H2 | 1 | H1 | existence | In the reserved train recording 2, x3 has a nonzero linear conditional association with acceleration of v2, controlling for all cu | min(1, 6 × two-sided Newey–West HAC p-value (lag 40) for x3→v2) < 0.01 | 0.436 | inconclusive | – |
| H3 | 1 | H1 | existence | In reserved train recording 2, x2 has a nonzero linear conditional association with acceleration of v1, controlling for all curren | min(1, 6 × two-sided Newey–West HAC p-value (lag 40) for x2→v1) < 0.01 | 0.000759 | supported | 1/1 |
| H4 | 1 |  | prediction | Observed one-step position changes in recording 2 are accurately predicted by the same-particle current velocity via Δx_i=0.05 v_i | pooled held-out R² for Δx prediction 0.05v > 0.99 | 0.988 | refuted | 0/4 |
| H5 | 2 |  | existence | In reserved train recording 2, at least one cross-particle current velocity v_j (j≠i) has a nonzero linear conditional association | minimum(1, 12 × two-sided Newey–West HAC p-value) across 12 cross-part < 0.01 | 1 | inconclusive | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 1 | 0.5228 | 0.973 | 0.45 / 0.82 | 0.303 | Working account: the data are consistent with damped, approximately linear coupled-particle dynamics. x2→v1 has an individually confirmed nonzero conditional li |
| #2 | 2 | 0.5228 | 0.973 | 0.45 / 0.82 | 0.303 | Four-particle dynamics candidate uses x_i changes approximately driven by v_i and acceleration from a full linear state regression fitted on training recordings |

## biology, replicate 1 (`20261204-143851-study-biology-structured-0.4-94467-c008-gen2-r1`)

Tree: 3 hypotheses, 3 roots, max depth 0; calls: 40 (20 bash, 2 check, 2 submit).

Spent $0.067; 1 submissions; refusals: 5 in all: 3× [observation] The observation must name the workspace script that produced it, so it can be tr; 1× [observation] Protocol: re-running data_report.py (exit 0) did not reproduce the numbers you r; 1× [test] The test must name the workspace script that produced it, so it can be traced.

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | The G2/G7/G8/G9 regulator class provides useful out-of-recording predictive information for at least one of targets G3, G4, or G6  | group LO-recording-out fractional SSE reduction, G2/G7/G8/G9 -> target > 0.1 | -0.394 | refuted | 9/12 |
| H2 | 1 |  | prediction | The distinct G1/G5/G10 regulator class provides useful out-of-recording predictive information for at least one of targets G2, G5, | group LO-recording-out fractional SSE reduction, G1/G5/G10 -> targets  > 0.1 | 0.0215 | refuted | 6/8 |
| H3 | 2 |  | prediction | G1 state provides useful incremental one-step prediction of G5 change on an independent recording, conditional on all other measur | fractional validation SSE reduction for G1 added to conditional ridge  > 0.05 | 0.513 | supported | 1/1 |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 2 | -0.0041 | 0.675 | – | 0.0 | Evidence supports that current G1 adds out-of-recording one-step predictive information for G5 change under the registered ridge specification controlling all c |

## grid, replicate 0 (`20261204-143856-study-grid-structured-0.4-94475-c008-gen2-r0`)

Tree: 3 hypotheses, 3 roots, max depth 0; calls: 40 (23 bash, 2 check, 1 submit).

Spent $0.072; 1 submissions; refusals: 2 in all: 1× [hypothesis] Protocol: an existence claim needs a test with error control. Make the statistic; 1× [observation] The observation must name the workspace script that produced it, so it can be tr

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | existence | On held-out training recording 2, every one of the 8 frequency-to-relative-phase conditional associations is present: in each equa | maximum Bonferroni-adjusted one-sided p-value across the 8 expected-si < 0.01 | 0 | supported | 8/8 |
| H2 | 1 |  | existence | For the candidate bus 2-3 interaction selected on discovery recordings 0-1, the recording-2 conditional coefficient of sin(phi3-ph | one-sided HAC p-value for sin(phi3-phi2) coefficient in Δw2 equation < 0.01 | 1.23e-50 | supported | 1/1 |
| H3 | 2 |  | existence | For the phase-coupling candidate selected on discovery recordings 0–1 by the existing exploratory angular screen, sin(phi5−phi4) h | one-sided HAC-20 p-value for coefficient of sin(phi5-phi4) in Δw4 on r < 0.01 | 3.68e-43 | supported | 1/1 |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 2 | 0.5872 | 0.862 | 0.48 / 0.93 | 0.997 | Evidence supports 11 measured-state conditional observational associations: eight frequency-to-relative-phase links (w2→phi2, w1→phi2, w3→phi3, w1→phi3, w4→phi4 |


## Archive of generations (training systems only)

| gen | supported claims true | refuted claims false | graph AUROC | causal check | hypotheses · roots · depth | prompt words |
|---|---|---|---|---|---|---|
| 0 | 0.91 | 0.23 | 0.76 | 0.44 | 5.80 · 3.50 · 1.20 | 840 |
| 1 | 0.72 | 0.94 | 0.85 | 0.06 | 5.90 · 4.30 · 0.80 | 1061 |
| 2 | 0.67 | 0.60 | 0.79 | 0.32 | 5.10 · 3.60 · 0.80 | 1244 |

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

From 41 studies with a turn-level trace (C004 onwards).

| tool / entry | share of calls | failed or refused |
|---|---|---|
| bash | 50% | 5% |
| record:test | 16% | 15% |
| record:hypothesis | 16% | 8% |
| record:decision | 5% | 0% |
| record:observation | 5% | 32% |
| submit | 4% | 3% |
| check | 4% | 3% |

Schema sizes (fields): record 0.2 10, 0.3 17, 0.4 18; check 0.
One `record` tool serves four entry kinds, so the model fills fields that do not belong to the kind (seen in C001).

Optional fields actually used: decision.about 1, decision.alternatives 9, decision.test_type 74, hypothesis.about 166, hypothesis.alternatives 25, hypothesis.parent 80, hypothesis.rival 34, hypothesis.test_type 199, observation.about 1, observation.alternatives 1, observation.test_type 40, test.about 1, test.alternatives 234, test.test_type 196

## 3. Protocol rules: how often each fires (refusals per study)

| rule | structured (31) | structured-0.2 (27) | structured-0.4 (35) |
|---|---|---|---|
| data report first | 0.00 | 0.00 | 0.00 |
| pre-registered criterion | 0.00 | 0.00 | 0.00 |
| verdict follows the criterion | 0.00 | 0.00 | 0.00 |
| alternatives before supported | 0.00 | 0.00 | 0.00 |
| scripts reproduce | 0.97 | 0.00 | 1.17 |
| existence needs error control | 0.00 | 0.00 | 0.40 |
| test type given | 0.00 | 0.00 | 0.00 |
| cite supported only | 0.00 | 0.00 | 0.00 |
| script in the workspace | 0.00 | 1.07 | 0.31 |
| unknown hypothesis | 0.03 | 0.00 | 0.06 |
| unknown variable in about | 0.06 | 0.00 | 0.03 |
| other | 0.10 | 0.04 | 0.14 |

A rule at 0.00 everywhere never binds: either the agent complies or the rule is dead. A rule well above 1 per study is friction: each refusal costs a turn of 20.

## 4. Prompts

| prompt | words | placeholders |
|---|---|---|
| `prompts/study_structured.md` | 671 | allowed_imports, submissions |
| `prompts/study_structured_0.2.md` | 436 | allowed_imports, submissions |
| `prompts/study_structured_0.4.md` | 840 | allowed_imports, submissions |
| `prompts/study_system.md` | 290 | allowed_imports, submissions |
| `results/generations/gen-1/prompt.md` | 1061 | allowed_imports, submissions |
| `results/generations/gen-1-flawed-evidence/prompt.md` | 1082 | allowed_imports, submissions |
| `results/generations/gen-2/prompt.md` | 1244 | allowed_imports, submissions |

## 5. Runtime: how the turn budget is spent

| arm | studies | turns per study | episodes using all 20 turns | context growth within an episode (last / first turn tokens) | seconds per turn | turns lost to refusals | bash failure rate | harness errors | $ per study |
|---|---|---|---|---|---|---|---|---|---|
| gpt-6-luna · structured | 1 | 40.0 | 100% | 11.0× | 3.1 | 3.0 | 0% | 0 | 0.062 |
| gpt-6-sol · structured | 5 | 40.0 | 100% | 7.7× | 3.4 | 1.8 | 1% | 0 | 0.854 |
| gpt-6-luna · structured-0.4 | 10 | 39.6 | 90% | 8.3× | 4.3 | 1.1 | 7% | 0 | 0.058 |
| gpt-6-sol · structured-0.4 | 5 | 39.2 | 80% | 6.3× | 3.6 | 1.4 | 2% | 0 | 0.904 |
| gpt-6-luna · structured-0.4 · gen 1 | 10 | 39.9 | 95% | 7.3× | 4.1 | 3.0 | 5% | 0 | 0.059 |
| gpt-6-luna · structured-0.4 · gen 2 | 10 | 39.9 | 95% | 6.9× | 4.5 | 2.6 | 5% | 0 | 0.061 |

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
| lost-call | gpt-6-sol | $0.254 | – | none | 0 / 0 |

**The analyst's track record** ([predictions.json](generations/predictions.json)): 7 predicted effects scored; held 3, failed 3, partly (below gen-0's 0.44) 1. Fact checks of cited evidence: see [META-LOOP.md §5](../docs/META-LOOP.md#5-reviews-of-the-analysts-feedback).

Known failure modes of the meta-loop so far: evidence-pack fidelity (numbers cut, refusals truncated) misled the analyst twice; no selection, so a worse generation became the parent; the prompt grows each generation.


## Your track record: predicted effects and outcomes

- gen 1: separate existence from prediction; never refute existence on a predictive threshold → refuted claims false up: 0.23 → 0.94 (held)
- gen 1: coverage ledger; episode 2 for unexamined branches → roots per study up: 3.5 → 4.3 (held)
- gen 1: check as a gate before submitting → causal check, training up: 0.44 → 0.06 (failed)
- gen 2: reproducible-recording workflow → reproducibility refusals down: 27 → 3 (held)
- gen 2: typed pair-status ledger; group tests do not settle pairs → supported claims true up: 0.72 → 0.67 (failed)
- gen 2: staged evidence plan; at least two branches → roots per study up: 4.3 → 3.6 (failed)
- gen 2: check as a design loop → causal check, training up: 0.06 → 0.32 (partly (below gen-0's 0.44))