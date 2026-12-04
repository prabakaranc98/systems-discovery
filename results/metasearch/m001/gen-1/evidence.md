# Evidence pack: c007-gen1

Training systems only. Held-out systems are not shown. Scores: graph AUROC against the true graph; equation term precision/recall; causal check: interventional R² under a 3 SD push (particles, grid; 1 = perfect, VAR(1) gets 0.30 on particles and 0.99 on grid) or correlation with measured knockouts (biology; VAR(1) 0.02).

## biology, replicate 1 (`20261204-143243-study-biology-structured-0.4-67365-c007-gen1-r1`)

Tree: 7 hypotheses, 4 roots, max depth 2; calls: 41 (19 bash, 2 check, 1 submit).

Spent $0.058; 1 submissions; refusals: none

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | G8 at t predicts G2's next-step change beyond G2's own current expression and a common quadratic time trend, as a useful observed  | fractional reduction in pooled leave-one-recording-out G2 SSE from add > 0.05 | 0.428 | supported | 1/1 |
| H2 | 1 |  | prediction | G7 at t predicts G3's next-step change beyond G3's own current expression and common quadratic time trend, as an observed predicti | fractional reduction in pooled leave-one-recording-out G3 SSE from add > 0.05 | 0.469 | supported | 1/1 |
| H3 | 1 |  | prediction | G10 at t provides useful prediction of G5's next-step change beyond G5's current expression and a common quadratic time trend. Thi | fractional reduction in pooled leave-one-recording-out G5 SSE from add > 0.05 | 0.0684 | supported | 0/1 |
| H4 | 1 | H1 | prediction | G8 adds held-out predictive information for G2's next-step change beyond the current levels of all other nine genes and quadratic  | fractional OOF SSE reduction due to adding G8 to all-other-genes ridge > 0.05 | 0.0216 | refuted | 0/1 |
| H5 | 1 | H2 | prediction | G7 adds held-out predictive information for G3's next-step change beyond the current levels of all other genes and quadratic time; | fractional OOF SSE reduction due to adding G7 to all-other-genes ridge > 0.05 | 0.137 | supported | 1/1 |
| H6 | 2 |  | prediction | G1 at time t provides useful observed prediction of G6's next-step change beyond the other nine measured expression levels and qua | fractional pooled leave-one-recording-out ΔG6 SSE reduction from addin > 0.05 | -0.0639 | refuted | 1/1 |
| H7 | 2 | H5 | prediction | G7 retains useful conditional predictive information for ΔG3 when quadratic responses to every other measured gene and quadratic e | fractional pooled leave-one-recording-out ΔG3 SSE reduction from addin > 0.05 | 0.098 | supported | 1/1 |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 2 | -0.0041 | 0.67 | – | 0.0 | Three short training recordings support some reproducible observed predictive associations (not established direct causal edges): G8 predicts G2 change under th |

## biology, replicate 0 (`20261204-143243-study-biology-structured-0.4-67361-c007-gen1-r0`)

Tree: 6 hypotheses, 4 roots, max depth 1; calls: 40 (19 bash, 1 check, 2 submit).

Spent $0.064; 2 submissions; refusals: 3 in all: 3× [observation] Protocol: re-running data_report.py (exit 0) did not reproduce the numbers you r

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | G1 at time t provides useful out-of-recording predictive information for the next change in G5 beyond G5's current level and elaps | fractional reduction in pooled held-out ΔG5 squared error from adding  > 0.01 | 0.345 | supported | 1/1 |
| H2 | 1 |  | prediction | G7 at time t adds held-out-recording predictive information for the next change in G3 beyond G3's current level and elapsed time/p | fractional reduction in pooled held-out ΔG3 SSE on adding G7 > 0.01 | 0.465 | supported | 1/1 |
| H3 | 1 |  | prediction | G2 adds held-out-recording predictive information for next-step G8 change after controlling G8, elapsed time and perturbation phas | fractional reduction in pooled held-out ΔG8 SSE from adding G2 > 0.01 | -0.0935 | refuted | 1/1 |
| H4 | 2 |  | prediction | G4 at time t provides useful out-of-recording predictive information for next-step ΔG6 beyond G6's current expression, elapsed tim | pooled LORO fractional reduction in ΔG6 SSE from adding G4 > 0.01 | -0.00112 | refuted | 1/1 |
| H5 | 2 | H1 | prediction | The H1 G1-to-G5 predictive association replicates on the unused validation recording: a model fit only on the three training recor | validation-recording fractional reduction in ΔG5 SSE adding G1 > 0.01 | 0.658 | supported | 1/1 |
| H6 | 2 | H2 | prediction | The H2 G7-to-G3 predictive association replicates on the unused validation recording: a model fit only on training recordings, con | validation-recording fractional reduction in ΔG3 SSE adding G7 > 0.01 | 0.723 | supported | 1/1 |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 | 1 | -0.0324 | 0.572 | – | 0.392 | Three training trajectories give useful recording-held-out predictive associations for G1->next-step G5 and G7->next-step G3, conditional on target state and ti |
| #2 (chosen) | 2 | -0.0041 | 0.582 | – | 0.0 | The data support out-of-recording predictive associations G1(t)→ΔG5 and G7(t)→ΔG3 conditional on target level, elapsed time and phase: H1/H2 passed training lea |

## grid, replicate 0 (`20261204-143248-study-grid-structured-0.4-67363-c007-gen1-r0`)

Tree: 2 hypotheses, 2 roots, max depth 0; calls: 40 (21 bash, 0 check, 1 submit).

Spent $0.054; 0 submissions; refusals: 14 in all: 7× [test] Protocol: re-running test_h1.py (exit 0) did not reproduce the numbers you recor; 6× [test] Protocol: re-running test_h2.py (exit 0) did not reproduce the numbers you recor; 1× [hypothesis] Protocol: an existence claim needs a test with error control. Make the statistic

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | existence | Every listed frequency-to-phase edge is a direct conditional effect: w1 and the local bus frequency each contribute to the derivat | maximum two-sided normal-reference HAC p-value across 8 pre-specified  < 0.00625 | – | open | – |
| H2 | 2 |  | existence | At least one relative phase coordinate phi2..phi5 has a nonzero direct conditional linear-in-sine effect on at least one bus frequ | minimum two-sided normal-reference HAC p-value among 20 phase-sine coe < 0.0025 | – | open | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|

## grid, replicate 1 (`20261204-143248-study-grid-structured-0.4-67357-c007-gen1-r1`)

Tree: 5 hypotheses, 4 roots, max depth 1; calls: 40 (19 bash, 2 check, 2 submit).

Spent $0.068; 2 submissions; refusals: 3 in all: 2× [observation] Protocol: re-running report.py (exit 0) did not reproduce the numbers you record; 1× [test] Protocol: re-running test_kinematics.py (exit 0) did not reproduce the numbers y

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | magnitude | For each relative angle phi2..phi5, its one-step derivative has a direct conditional dependence on its own bus frequency and bus 1 | minimum signed coefficient over the 24 expected w-to-phase coefficient > 0.8 | 0.987 | supported | 8/8 |
| H2 | 1 |  | prediction | The contemporaneous angle-difference feature set (all 10 sin(phi_i-phi_j), with phi1 fixed at zero) improves out-of-recording pred | mean held-out R2 gain from sine angle differences > 0.01 | 0.245 | supported | – |
| H3 | 2 |  | existence | At least one relative phase phi2..phi5 has a nonzero instantaneous linear conditional effect on a frequency derivative w1..w5, con | minimum two-sided HAC p-value over 20 phase→frequency coefficients < 0.0025 | 0 | supported | 14/20 |
| H4 | 2 |  | existence | At least one cross-frequency variable w1..w5 has a nonzero instantaneous linear conditional effect on another frequency derivative | minimum two-sided HAC p-value over 20 cross-frequency coefficients < 0.0025 | 0.015 | inconclusive | – |
| H5 | 2 | H3 | existence | The phase→frequency conditional-effect group from H3 replicates on the two unused validation recordings: at least one of the 20 fu | minimum two-sided HAC p-value over 20 validation phase→frequency coeff < 0.0025 | 0 | supported | 14/20 |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 1 | 0.588 | 1 | 0.20 / 0.60 | 0.994 | Kinematic phase derivatives have direct conditional dependence on bus-1 and local bus frequencies with stable approximately -1/+1 coefficients (H1). A joint set |
| #2 | 2 | 0.588 | 1 | 0.20 / 0.60 | 0.994 | Use a full-state linear VAR for approximate derivatives and one-step prediction. H1 supports the eight bus-frequency→relative-phase kinematic relations; H2 supp |

## particles, replicate 0 (`20261204-143248-study-particles-structured-0.4-67359-c007-gen1-r0`)

Tree: 7 hypotheses, 3 roots, max depth 2; calls: 42 (21 bash, 2 check, 1 submit).

Spent $0.066; 1 submissions; refusals: 2 in all: 2× [test] Protocol: re-running test_controlled_classes.py (exit 0) did not reproduce the n

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | existence | At least one off-diagonal x_j → v_i edge is nonzero in the specified controlled polynomial acceleration model. | 1 - HAC Wald chi-square p-value for joint 24-coefficient off-diagonal  > 0.99 | – | open | – |
| H2 | 1 |  | existence | At least one off-diagonal v_j → v_i edge is nonzero in the controlled acceleration model. | 1 - HAC Wald chi-square p-value for joint 12-coefficient off-diagonal  > 0.99 | 0.508 | refuted | 12/12 |
| H3 | 1 | H1 | existence | At least one off-diagonal position source has a direct conditional effect in the controlled additive polynomial acceleration model | HAC joint Wald chi-square tail p-value for 24 off-diagonal position co < 0.01 | 2.56e-73 | supported | 6/12 |
| H4 | 2 |  | existence | At least one of the four own-velocity terms v_i→x_i has a direct conditional effect in the sampled kinematic equation, conditional | HAC joint Wald chi-square tail p-value for own-velocity coefficients i < 0.01 | 0 | supported | 4/4 |
| H5 | 2 | H3 | existence | At least one off-diagonal position term in the controlled additive polynomial acceleration model has a conditional association in  | Validation segmented-HAC joint Wald chi-square tail p-value for 24 off < 0.01 | 5.54e-47 | supported | 6/12 |
| H6 | 2 | H3 | existence | The training-screened pair x2→v1 has a nonzero direct conditional effect in the controlled additive polynomial acceleration model  | Validation HAC two-df Wald chi-square tail p-value for x2 and x2^3 ter < 0.01 | 3.24e-16 | supported | 1/1 |
| H7 | 2 | H4 | existence | Each of the four own-velocity links v_i→x_i has a nonzero conditional coefficient in its linear sampled position-rate equation on  | Maximum of four validation HAC two-sided Wald p-values for own v_i coe < 0.0025 | 0 | supported | 4/4 |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 1 | 0.621 | 1 | 0.42 / 1.00 | -1.437 | Training acceleration is well predicted by a controlled polynomial of all positions plus velocities, with large self-position and self-cubic terms and damping;  |

## particles, replicate 1 (`20261204-143248-study-particles-structured-0.4-67358-c007-gen1-r1`)

Tree: 5 hypotheses, 2 roots, max depth 1; calls: 40 (21 bash, 1 check, 1 submit).

Spent $0.059; 1 submissions; refusals: 3 in all: 1× [test] Protocol: re-running test_adjacent_confirm.py (exit 0) did not reproduce the num; 1× [test] Protocol: re-running test_adjacent_pair.py (exit 0) did not reproduce the number; 1× [test] Protocol: re-running test_kinematics.py (exit 0) did not reproduce the numbers y

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | existence | At least one of the four current positions has a nonzero conditional linear effect on at least one next-step velocity increment (a | block-wild-bootstrap omnibus p-value for joint position addition < 0.01 | 0.0025 | supported | 10/16 |
| H2 | 1 | H1 | existence | Each of the six adjacent-position-to-acceleration links in the four-particle chain has a positive conditional linear effect: x2→v1 | largest Bonferroni-adjusted one-sided bootstrap p-value over six adjac < 0.01 | 0.213 | inconclusive | – |
| H3 | 1 | H1 | existence | On the independent confirmation recording, both adjacent links x2→v1 and x1→v2 have positive conditional linear effects on acceler | maximum Bonferroni-adjusted bootstrap p-value for x2→v1 and x1→v2 from < 0.01 | 0.009 | supported | 2/2 |
| H4 | 1 |  | existence | Each own velocity directly predicts positive position rate: v_i→x_i for i=1..4, conditional on all current positions and velocitie | maximum Bonferroni-adjusted one-sided bootstrap p-value over four own  < 0.01 | 0.002 | supported | 4/4 |
| H5 | 2 | H1 | existence | At least one current velocity has a nonzero conditional linear effect on at least one next-step velocity increment, jointly across | block-wild-bootstrap omnibus p-value for adding all current velocities < 0.01 | 0.0005 | supported | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 2 | 0.5231 | 1 | 0.25 / 0.82 | 0.302 | There is a conditional position contribution to acceleration (H1 omnibus), with the specific confirmed positive links x2→v1 and x1→v2 supported on the independe |


## Archive (training systems only; selection and test scores are hidden from you)

| node | parent | change | prompt words | graph AUROC | supported claims true | refuted claims false | causal check |
|---|---|---|---|---|---|---|---|
| root | – | root | 840 | 0.76 | 0.91 | 0.23 | 0.44 |
| minimal | – | root | 777 | 0.68 | 0.93 | 0.41 | 0.10 |
| gen-1 | – | root | 1061 | 0.85 | 0.72 | 0.94 | 0.06 |
| gen-3 | – | root | 880 | 0.76 | 0.74 | 0.00 | 0.49 |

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