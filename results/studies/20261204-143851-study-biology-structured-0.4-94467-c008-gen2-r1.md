# Study: biology · `20261204-143851-study-biology-structured-0.4-94467-c008-gen2-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0674 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.675 | – | -0.004 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | -0.004 | -0.004 | 0.675 | – | Evidence supports that current G1 adds out-of-recording one-step predictive information for G5 change under the registered ridge specification controlling all current measured gene states and quadratic time. This is pred |

## Discovery trace (lab notebook)

2 observations, 3 hypotheses (1 supported, 2 refuted), 3 tests, 3 decisions; 198 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | FILE data/train.csv rows 63 recordings [(0, 21, 0.0, 1000.0, [50.0]), (1, 21, 0.0, 1000.0, [50.0]), (2, 21, 0.0, 1000.0, [50.0])] variables ['G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'G7', 'G8', 'G9', 'G10'] units normalized expression; step 50 time units
missing {'G1': 0, 'G2': 0, 'G3': 0, 'G4': 0, 'G5': | inconclusive |
| D1 | 1 | decision | Pair-status ledger at episode-1 start: all 90 off-diagonal directed gene pairs untested; no absences or causal edges claimed. Broad screen only is possible with 60 within-recording transitions and three training recordings. The validation recording is reserved now for confirmation after train-only e | inconclusive |
| H1 | 1 | hypothesis | The G2/G7/G8/G9 regulator class provides useful out-of-recording predictive information for at least one of targets G3, G4, or G6 beyond that target's current expression and a shared time trend. This is a group prediction screen, not a claim about any individual pair or causal effect. · predicts: Le | inconclusive |
| T1 | 1 | test | tests H1 with `screen1.py`: Fold 0 cumulative baseline SSE 0.28985202, group SSE 0.29666616, reduction -0.02350904; fold 1 cumulative baseline SSE 0.74456024, group SSE 0.72242911, reduction 0.02972375; fold 2/final baseline SSE 1.35664070, group SSE 1.89066007, reduction -0.39363361. Registered sta | refuted |
| H2 | 1 | hypothesis | The distinct G1/G5/G10 regulator class provides useful out-of-recording predictive information for at least one of targets G2, G5, or G6 beyond that target's current expression and a shared time trend. This is a second group prediction screen, not an individual-pair or causal claim. · predicts: Fixe | inconclusive |
| T2 | 1 | test | tests H2 with `screen2.py`: Fold 0 cumulative baseline SSE 0.23895969, group SSE 0.24301090, reduction -0.01695352; fold 1 cumulative baseline SSE 0.48308110, group SSE 0.46471968, reduction 0.03800898; fold 2/final baseline SSE 1.21822314, group SSE 1.19198240, reduction 0.02154017. Registered stat | refuted |
| O2 | 2 | observation | Exploratory held-out training signal prioritizes an individual pair for independent prediction confirmation, while leaving causal status unresolved. | inconclusive |
| H3 | 2 | hypothesis | G1 state provides useful incremental one-step prediction of G5 change on an independent recording, conditional on all other measured current gene states, G5 self-state, and quadratic time trend; this is a predictive claim, not a causal edge claim. · predicts: Adding current G1 to a ridge model fitte | inconclusive |
| T3 | 2 | test | tests H3 with `confirm_g1_g5.py`: validation transitions 20; baseline SSE 0.0574193184; augmented SSE 0.0279645184; fractional SSE reduction 0.5129771804 | supported |
| D2 | 2 | decision | The independent validation result supports only prediction for G1→G5 under a specific conditional ridge model. It does not upgrade the pair to conditional-effect or identified-causal status, because a single noisy validation trajectory and hidden perturbation/common causes cannot distinguish regulat | inconclusive |
| D3 | 2 | decision | The fitted state-only ridge model is rejected because the checker reported strongly negative rollout scores and unstable pushed responses. Prefer a persistence fallback: it makes no supported regulatory claim, has bounded identity dynamics, and sacrifices unverified one-step improvement. Preserve th | inconclusive |

Sessions: [s01](20261204-143851-study-biology-structured-0.4-94467-c008-gen2-r1/s01.md) · [s02](20261204-143851-study-biology-structured-0.4-94467-c008-gen2-r1/s02.md)

## The agent's notes at the end

```
sal edge.
- **H1:** G2/G7/G8/G9 -> at least one of G3/G4/G6 did not meet its registered >10% LO-recording prediction usefulness threshold; observed reduction -0.39363361. Prediction-group criterion refuted only, not absence and no individual member decisions.
- **H2:** G1/G5/G10 -> at least one of G2/G5/G6 (excluding self source) did not meet its >10% usefulness threshold; observed reduction 0.02154017. Prediction-group criterion refuted only; not absence/member-level decisions.
- **Other directed pairs:** no individual conditional-effect, absence, or identified-causation tests. Candidate exploration ranked training-only incremental predictors G1→G5 (0.458733528 mean fold fractional SSE reduction), G7→G3 (0.413183979), G8→G2 (0.322303624); all folds positive for these top three. This is a post hoc screen, not edge evidence. G7→G3 and G8→G2 were not individually confirmed.
- `graph.json` lists all 90 off-diagonal pairs and 78 distinct ranking scores; no pair is omitted and therefore no absence is implied. The ranks are provisional, not causal confidence; G1→G5 is prioritized but only predictive evidence supports it. Do not claim identified causal effects or tested absences.

## Model and submission
- Fitted state-only ridge delta model (alpha 10) had 110 terms. `check()` found one-step training change R² -11.480, 10-step rollout R² -17.707, and push max movement 3.03× data range for both 1-SD and 3-SD pushes. Rejected.
- Reverted to persistence (`predict(X)=X`, zero terms). `check()` then: rollout change R² -0.001 at one step and -0.250 at ten steps; pushes 0.00× range for 1 SD and 3 SD. Stable but weak rollout; do not overstate equation quality.
- Submitted persistence model with all-pair provisional graph, citing H3. Submission #1 validation R² of change = -0.0041 (reference VAR(1) -1.8144); only marginally below persistence baseline 0. This is not causal evidence. One submission remains in episode, but no budget/time remains; do not change files without a strong rationale.

## Next steps if another episode exists
1. Keep H3 as prediction-only. To assess causal relevance, obtain intervention assignments or independent recordings with known perturbations; condition on assignment and time, and distinguish direct edge from perturbation/common cause.
2. Carry H1/H2 forward as unresolved pair statuses, not absences. Investigate untested branches with a pre-registered individual-pair design; reserve confirmation data first and use multiplicity control across any screened pairs.
3. Test G7→G3 or G8→G2 only with an independent confirmation set; do not use the same validation trajectory as if it were independent a second time.
4. Try simpler/shrunk dynamical forms or explicit known time/perturbation covariates if deployment allows them, but keep the required `predict(X)` limitations explicit. Run rollout and 1-/3-SD push checks after every material revision; reject fits with exploding behavior. Prioritize stable predictive consequences over one-step fit.
```
