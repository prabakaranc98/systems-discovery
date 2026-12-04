# Study: grid · `20261204-143856-study-grid-structured-0.4-94475-c008-gen2-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0717 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.862 | 93% / 48% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.587 | 0.575 | 0.862 | 93% / 48% | Evidence supports 11 measured-state conditional observational associations: eight frequency-to-relative-phase links (w2→phi2, w1→phi2, w3→phi3, w1→phi3, w4→phi4, w1→phi4, w5→phi5, w1→phi5) from H1, plus sine phase-differ |

## Discovery trace (lab notebook)

2 observations, 3 hypotheses (3 supported), 3 tests, 4 decisions; 209 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | First data report. 3 training recordings (4000 rows each, t=0..199.95 s), 2 validation recordings (4000 rows each), no missing values. w1..w5 are frequency deviations (scale unspecified); phi2..phi5 are phase angles relative to bus 1 in radians; dt=0.05 s. No transition/difference crosses recording  | inconclusive |
| D1 | 1 | decision | Coverage plan: treat training recordings 0-1 as discovery and hold out recording 2 as confirmation before inspecting confirmatory results. Maintain separate branches: (i) phase-rate kinematics (frequency deviations to phase changes), (ii) frequency acceleration versus angle-difference coupling and f | inconclusive |
| H1 | 1 | hypothesis | On held-out training recording 2, every one of the 8 frequency-to-relative-phase conditional associations is present: in each equation Δphi_i depends positively on w_i and negatively on w1, conditional on the other of those two frequencies. This is a conditional effect on one-step phase change, not  | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Recording 2: phi2 coefficients (w2 0.0498042938, t 299.474, p 0; w1 -0.0493917669, t -signed 249.144, p 0); phi3 (w3 0.0494622269, t 327.95, p 0; w1 -0.0495895485, t -signed 369.837, p 0); phi4 (w4 0.0494991922, t 369.054, p 0; w1 -0.0496035468, t -signed 265.857, p 0); p | supported |
| O2 | 1 | observation | Exploratory screen only, not an existence test: on discovery recordings 0-1, regress each Δw_i on all five current frequencies plus sine phase-difference terms for every other bus. The biggest repeatedly positive angular terms include sin(theta3-theta2) in the w2 equation (coefficients 0.10954971 in | inconclusive |
| H2 | 1 | hypothesis | For the candidate bus 2-3 interaction selected on discovery recordings 0-1, the recording-2 conditional coefficient of sin(phi3-phi2) in Δw2 is positive after controlling the five current frequencies and all other sine phase-difference terms in the w2 equation. This is evidence for a conditional obs | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Recording 2 n=3999. Coefficient sin(theta3-theta2)=0.1016346482, HAC SE=0.006812297671, signed t=14.919291, one-sided p=1.2344218e-50. Full fitted conditional coefficients: intercept -0.022549809; w1 0.00080306465; w2 -0.028923228; w3 0.0048634005; w4 0.0008299383; w5 0.0 | supported |
| D2 | 2 | decision | Episode 2 strategy: continue from O1/H1/H2 without redoing the report. The ledger still has 63/72 ordered pairs unaddressed and no supported absences; validation remains untouched. Prioritize a distinct untested phase-coupling pair instead of further tuning. Use recordings 0–1 only for candidate sel | inconclusive |
| H3 | 2 | hypothesis | For the phase-coupling candidate selected on discovery recordings 0–1 by the existing exploratory angular screen, sin(phi5−phi4) has a positive conditional association with Δw4 on held-out training recording 2. · predicts: In Δw4 regressed on an intercept, all five current frequencies and all four s | inconclusive |
| T3 | 2 | test | tests H3 with `test_h3.py`: n=3999; features=['1','w1','w2','w3','w4','w5','sin(theta1-theta4)','sin(theta2-theta4)','sin(theta3-theta4)','sin(theta5-theta4)']; coefficient=0.1010001637; HAC_se=0.007359752317; signed_t=13.72331; one_sided_p=3.6812879e-43; all_coefficients=[('1','0.047802051'),('w1', | supported |
| D3 | 2 | decision | The first harness check exposed a malformed/ragged coefficient matrix in the episode-1 candidate (rollouts and pushes failed). Rebuilt the model with per-target pooled coefficients on all three training recordings plus exact relative-frequency phase equations, and reran the harness check: rollout ch | inconclusive |
| D4 | 2 | decision | Submission #1 returned validation one-step change R² 0.5872, versus the stated linear VAR(1) reference 0.5880. Thus the candidate does not improve the reference predictive score; do not tune further at the cost of the better-supported structure/evidence. The graph remains a ranked status representat | inconclusive |

Sessions: [s01](20261204-143856-study-grid-structured-0.4-94475-c008-gen2-r0/s01.md) · [s02](20261204-143856-study-grid-structured-0.4-94475-c008-gen2-r0/s02.md)

## The agent's notes at the end

```
ented by sin(phi3−phi2) in Δw2; H3 similarly supports sin(phi5−phi4) in Δw4. H2 and H3 were selected on recordings 0–1 and tested on recording 2 with measured current frequencies and other target-equation sine terms controlled, HAC lag 20, one-sided threshold .01. H1 and the H2/H3 tests use one confirmation recording; load/common dynamics, autocorrelation/model misspecification and correlated sine terms prevent causal identification.
- **Untested (61/72):** every other off-diagonal ordered pair. No supported absences, equivalence tests, or intervention-identified edges. Group H1 does not imply effects for other frequency-to-phase pairs. Exploratory full-angle screen and coefficient ranks do not decide pairs. `graph.json` intentionally retains all 72 off-diagonal pairs with verified associations ranked above provisional coefficient-based ranks; low scores are not tested absences. Self-pairs are excluded.
- **Model:** after initial check revealed malformed ragged B matrix, `rebuild_candidate.py` pooled equations across train recordings and built per-equation coefficients, while using relative-frequency equations for phase states. Final training-only check: rollout change R² 0.579 at one step, 0.860 at 10; pushed moves 0.61× and 0.77× range for 1 and 3 SD; 58 terms; graph coverage 72/72. This is an empirical candidate; terms in frequency equations (including many sine terms) do not imply verified edges. No distinct stable push-response mechanism was causally established.
- Submission should cite H1,H2,H3 only for tested conditional edge evidence. Unresolved rival: hidden/shared load dynamics and observational simultaneity. Validation one-step score is available only after final submission; use it solely as predictive feedback.
- Final submission #1 validation one-step change R² = 0.5872, slightly below VAR(1) reference 0.5880. No further tuning; predictive score is not edge evidence. `graph.json`, `equations.json`, and `model.py` are submitted candidate artifacts. The model's physical response and topology remain uncertain despite stable finite training diagnostics.

## Next-run priorities
1. Do not redo O1. Keep all recording boundaries separate and reserve validation from any structure discovery.
2. If more resources, test a genuinely unresolved branch such as frequency-to-frequency effects or alternate phase terms with preselection on some recordings and a new confirmation set; report measured-state conditional effects, not causal identification. Do not promote the pooled model coefficient screen to edge evidence.
3. For any absence claims, pre-register a meaningful equivalence margin and demonstrate power; otherwise retain “untested/inconclusive.” Replicate H1/H2/H3 on independently reserved recordings if available.
4. Try a sparse/physical or regularized model to reduce correlated phase-sine components, then rerun rollout/push checks and validation comparison. The current model gets 0.5872 vs VAR 0.5880 and its terms are not causal discoveries.
```
