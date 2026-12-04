# Evidence pack: c005-v04-luna

Training systems only. Held-out systems are not shown. Scores: graph AUROC against the true graph; equation term precision/recall; causal check: interventional R² under a 3 SD push (particles, grid; 1 = perfect, VAR(1) gets 0.30 on particles and 0.99 on grid) or correlation with measured knockouts (biology; VAR(1) 0.02).

## biology, replicate 0 (`20261204-141501-study-biology-structured-0.4-90388-c005-v04-luna-r0`)

Tree: 5 hypotheses, 1 roots, max depth 2; calls: 38 (18 bash, 3 check, 2 submit).

Spent $0.050; 2 submissions; refusals: 1 in all: 1× [observation] Protocol: re-running observe.py (exit 0) did not reproduce the numbers you recor

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | A regularized first-order state-based model of expression changes generalizes across perturbation recordings better than persisten | leave-one-recording-out pooled change R² > 0 | -0.609 | refuted | – |
| H2 | 1 | H1 | prediction | A smooth nonlinear state-to-increment map captures regulation that the failed linear ridge model misses, and generalizes across di | pooled leave-one-recording-out R² vs persistence > 0 | 0.00649 | supported | – |
| H3 | 1 | H2 | prediction | Quadratic pairwise expression terms add useful cross-gene predictive structure to next-step increments beyond persistence, and gen | pooled leave-one-recording-out R² vs persistence > 0 | -12.8 | refuted | – |
| H4 | 2 | H2 | prediction | A strongly regularized own-gene linear mean-reversion map from expression level to next-step increment predicts held-out perturbat | pooled leave-one-recording-out R² vs persistence for diagonal linear d > 0 | -0.19 | refuted | – |
| H5 | 2 | H2 | prediction | A broader, more strongly regularized RBF state-to-increment model retains positive whole-recording predictive skill, providing a r | pooled leave-one-recording-out R² vs persistence for fixed broad RBF k > 0 | 0.0288 | supported | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 | 1 | -0.0433 | 0.548 | – | 0.289 | A compact nonlinear state-to-increment kernel gives only a marginal out-of-recording predictive gain (pooled R² 0.0065 versus persistence) on the three training |
| #2 (chosen) | 2 | 0.0227 | 0.548 | – | 0.21 | The short, perturbed trajectories support only a cautious predictive account: a broad, regularized smooth state-to-increment model showed modest positive leave- |

## biology, replicate 1 (`20261204-141501-study-biology-structured-0.4-90399-c005-v04-luna-r1`)

Tree: 6 hypotheses, 4 roots, max depth 1; calls: 40 (22 bash, 3 check, 1 submit).

Spent $0.054; 1 submissions; refusals: none

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | The current expression state contains reproducible information about the next expression change beyond persistence, even when an e | leave-one-recording-out aggregate change R² > 0 | -1.68 | refuted | – |
| H2 | 1 |  | prediction | A strongly regularized pooled state-to-change linear model predicts held-out recording changes better than persistence. | minimum of the three held-out recording change R² values at λ=100 > 0 | -0.0344 | refuted | – |
| H3 | 1 |  | prediction | A highly shrunken linear mapping from the current expression state to one-step changes yields a small but consistent recording-hel | minimum held-out recording change R² at λ=300 > 0 | 0.0376 | supported | – |
| H4 | 2 | H3 | prediction | With λ fixed at 300, the pooled ridge state-to-change model generalizes better than a training-fold constant-change predictor on e | minimum held-recording fractional SSE reduction vs training-mean chang > 0 | 0.0393 | supported | – |
| H5 | 2 |  | prediction | The λ=300 ridge model predicts held-out recording changes better than persistence (zero predicted change) under the score's zero-c | minimum leave-one-recording-out fractional SSE reduction vs zero-chang > 0 | 0.0388 | supported | – |
| H6 | 2 | H5 | prediction | A more strongly regularized pooled ridge model (λ=1000) retains a held-recording gain over zero-change prediction, providing a sim | minimum held-recording fractional SSE reduction vs zero-change predict > 0 | 0.0144 | supported | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 2 | 0.0009 | 0.47 | – | -0.184 | The data support only modest predictive structure: fixed ridge state-to-change models beat zero-change prediction on each of the three leave-one-recording-out f |

## particles, replicate 0 (`20261204-141507-study-particles-structured-0.4-90401-c005-v04-luna-r0`)

Tree: 7 hypotheses, 4 roots, max depth 2; calls: 40 (20 bash, 2 check, 2 submit).

Spent $0.057; 2 submissions; refusals: none

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | The acceleration dynamics contain reproducible position-dependent forces, beyond velocity-only damping/noise. | grouped-CV Δv R² gain (position+velocity vs velocity-only) > 0.1 | 0.0524 | refuted | – |
| H2 | 1 |  | prediction | Each particle's position derivative is its own recorded velocity, with negligible direct contributions from other state variables. | pooled R² for Δx predicted by linear velocities > 0.9 | 0.988 | supported | 4/4 |
| H3 | 1 |  | prediction | Neighboring particle positions exert reproducible coupling forces on adjacent particles' velocities (in addition to own-position r | grouped-CV Δv R² gain of adjacent-position terms > 0.01 | 0.00457 | refuted | 0/6 |
| H4 | 2 |  | prediction | A sparse acceleration model using each particle's own and adjacent positions plus own velocity predicts held-out recordings better | LO-recording-out Δv R²(banded) - Δv R²(full OLS) > 0.001 | 0.000869 | refuted | – |
| H5 | 2 | H2 | prediction | The kinematic mapping from each particle's velocity to its position increment generalizes to a recording not used to estimate the  | LO-recording-out pooled Δx R² > 0.98 | 0.988 | supported | 4/4 |
| H6 | 2 | H3 | existence | At least one nearest-neighbor position directly contributes to a particle's acceleration after controlling for the complete curren | HAC Wald chi-square joint p-value for six adjacent position coefficien < 0.01 | 1.01e-12 | supported | 6/6 |
| H7 | 2 | H5 | prediction | A training-estimated position increment coefficient generalizes better than fixing the discrete update to exactly Δx=0.05v. | LO-recording-out Δx R² gain of fitted self-velocity slope over fixed 0 > 0.0001 | 9.7e-05 | refuted | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 1 | 0.5228 | 1 | 0.45 / 0.82 | 0.303 | The system is well described as four kinematic position updates (ẋᵢ=vᵢ) and noisy, approximately damped coupled-oscillator velocity dynamics. The position-velo |
| #2 | 2 | 0.5228 | 1 | 0.45 / 0.82 | 0.303 | The dynamics are a near-kinematic position update xdot_i≈v_i plus noisy, approximately linear acceleration. Recording-held-out evidence confirms the kinematics  |

## grid, replicate 0 (`20261204-141507-study-grid-structured-0.4-90400-c005-v04-luna-r0`)

Tree: 4 hypotheses, 2 roots, max depth 1; calls: 41 (26 bash, 2 check, 1 submit).

Spent $0.069; 1 submissions; refusals: 1 in all: 1× [hypothesis] Unknown rival Phase changes are independent local drift processes or are driven 

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | Each relative phase phi_i advances according to the local frequency difference w_i-w1 at the sampling interval, with a common kine | pooled held-recording R² for phase increments > 0.9 | 0.988 | supported | 8/8 |
| H2 | 1 |  | prediction | Frequency changes are driven in part by pairwise sinusoidal phase-difference terms, in addition to local frequency damping; a mode | mean leave-one-recording-out held-out R² of coupled frequency-incremen > 0.15 | 0.26 | supported | 14/20 |
| H3 | 1 | H2 | prediction | The phase difference across buses 1 and 4 contributes directly to both endpoint frequency changes (the bus-1 endpoint enters throu | mean held-out R²(full) minus R²(model with 1-4 coupling removed) > 0.02 | 2.39e-05 | refuted | 1/2 |
| H4 | 2 | H2 | prediction | The 2–3 phase coupling is predictively important in the joint pairwise swing model beyond the other candidate phase terms. | mean LOO frequency-increment R²(full) minus R²(with 2-3 coupling remov > 0.02 | 0.0213 | supported | 4/4 |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 2 | 0.5873 | 0.913 | 0.68 / 0.87 | 0.998 | Relative phase angles advance by the observed local frequency differences at each sample (H1). Frequency increments have substantial predictive dependence on si |

## particles, replicate 1 (`20261204-141507-study-particles-structured-0.4-90403-c005-v04-luna-r1`)

Tree: 8 hypotheses, 7 roots, max depth 1; calls: 43 (19 bash, 3 check, 2 submit).

Spent $0.056; 2 submissions; refusals: none

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | Each position's one-step change is primarily its own current velocity times dt (kinematic relation), with a velocity-only predicto | minimum held-out R² across x1..x4 > 0.9 | 0.988 | supported | 4/4 |
| H2 | 1 |  | prediction | At least one other particle's position directly contributes to a particle's acceleration beyond own position and velocity, consist | pooled held-out acceleration R² augmented minus base > 0.03 | 0.00411 | refuted | 6/12 |
| H3 | 1 |  | existence | The four particles have positive nearest-neighbor position-to-acceleration effects (x2→v1, x1→v2, x3→v2, x2→v3, x4→v3, x3→v4), aft | minimum Bonferroni-adjusted 95% lower block-bootstrap bound among six  > 0 | 0.12 | supported | 6/6 |
| H4 | 1 |  | existence | Each particle's own position and velocity have negative conditional coefficients in its acceleration (restoring force and drag), c | maximum simultaneous upper confidence bound across 8 self restoring/dr < 0 | -0.442 | supported | 4/4 |
| H5 | 2 |  | prediction | Other particles' current velocities provide useful additional prediction of acceleration beyond all current positions and the targ | pooled held-out acceleration R² gain from adding non-target velocities > 0.002 | -0.000409 | refuted | – |
| H6 | 2 |  | prediction | A parsimonious nearest-neighbor acceleration model predicts held-out runs better than the all-position linear acceleration model,  | pooled held-out acceleration R² gain of nearest-neighbor model over al > 0.002 | 0.00046 | refuted | – |
| H7 | 2 | H1 | prediction | Position one-step changes are predicted better by a state-dependent linear correction to the kinematic rule than by own velocity a | held-out pooled position-change R² gain over exact own-velocity kinema > 0.001 | 0.000564 | refuted | – |
| H8 | 2 |  | prediction | Mild ridge shrinkage of the all-position acceleration regression improves held-out prediction relative to ordinary least squares. | best fixed-grid ridge pooled held-out acceleration R² gain over OLS > 0.001 | 0.000193 | refuted | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 1 | 0.5228 | 1 | 0.64 / 0.82 | 0.304 | The system is well described by kinematics xdot_i≈v_i and damped, linearly coupled accelerations: each particle has a restoring self-position term, damping, and |
| #2 | 2 | 0.5228 | 1 | 0.64 / 0.82 | 0.304 | Four damped oscillators with near-kinematic position updates and acceleration set primarily by own restoring position, nearest-neighbor positions and own veloci |

## grid, replicate 1 (`20261204-141507-study-grid-structured-0.4-90406-c005-v04-luna-r1`)

Tree: 4 hypotheses, 2 roots, max depth 2; calls: 42 (28 bash, 0 check, 1 submit).

Spent $0.072; 1 submissions; refusals: 4 in all: 1× [hypothesis] Unknown rival A sparse network with apparent dense effects induced by phase coll; 1× [test] Unknown hypothesis H2; record the hypothesis first.; 1× [test] Protocol: re-running test_edges.py (exit 0) did not reproduce the numbers you re; 1× [hypothesis] about: unknown variable in {'source': 'bus1', 'target': 'bus2', 'present': True}

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | Each phase difference evolves kinematically as d(phi_i)/dt = w_i - w1 (i=2..5), in the recorded units. | held-out pooled R² for phase derivatives > 0.95 | 0.988 | supported | – |
| H2 | 1 |  | existence | All five buses have nonzero pairwise phase-coupling effects in the frequency equations (a complete interaction graph); the corresp | maximum HAC two-sided p-value among 20 directional endpoint sine coeff < 0.0025 | 0.805 | refuted | – |
| H3 | 2 | H2 | existence | The swing-like frequency dynamics have a sparse symmetric coupling topology with active links 1–2, 1–4, 1–5, 2–3, 2–4, 3–4, and 4– | maximum HAC two-sided p-value for the seven proposed symmetric edge co < 0.005 | 2.89e-11 | supported | 14/15 |
| H4 | 2 | H3 | existence | Each of the seven candidate links supported by the prior phase-only screen has nonzero phase coupling in both endpoint frequency e | maximum HAC p-value among 14 selected endpoint sine coefficients < 0.0036 | 0.459 | refuted | 1/15 |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 2 | 0.5872 | 0.599 | 0.48 / 0.93 | 0.997 | Frequency changes follow a damped, cross-frequency-coupled model with pairwise sinusoidal phase interactions; the seven-link physical candidate obtained from an |


## Archive (training systems only; selection and test scores are hidden from you)

| node | parent | change | prompt words | graph AUROC | supported claims true | refuted claims false | causal check |
|---|---|---|---|---|---|---|---|
| root | – | root | 840 | 0.76 | 0.91 | 0.23 | 0.44 |
| m001-g2c2 | – | root | 793 | 0.85 | 0.74 | 0.00 | 0.46 |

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