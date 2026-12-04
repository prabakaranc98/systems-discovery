# Study: grid · `20261204-152000-study-grid-structured-0.4-72092-m001-g1c2-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0615 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 60% / 20% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.588 | 0.575 | 1.000 | 60% / 20% | The clearest individual direct conditional effects are the four kinematic pairs w1→phi_i and wi→phi_i (i=2..5), supported by H1. H2/H4 support phase-variable joint conditional effects for every frequency-change target bu |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (4 supported, 1 refuted, 2 inconclusive), 7 tests, 4 decisions; 257 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 4000 samples each; validation has 2 of 4000. All nine variables complete, sampled at 0.05 s. w1..w5 are frequency deviations (units unspecified), phi2..phi5 are radians relative to bus 1. Ranges and per-variable lag-1 autocorrelations (~0.975 for w, ~0.994 for a | inconclusive |
| H1 | 1 | hypothesis | For each i=2..5, Δphi_i has direct conditional effects from both w_i (positive) and w1 (negative), conditional on all other current state variables and recording intercepts; every one of these eight links is nonzero. · predicts: Each conditional coefficient has its predicted sign and a two-sided HAC | inconclusive |
| T1 | 1 | test | tests H1 with `test_kinematics.py`: coeff_t_p_by_phi [[(-0.0494855,-774.81,0),(0.0494842,814.21,0)],[(-0.0495872,-803.93,0),(0.0495017,809.13,0)],[(-0.0495246,-795.88,0),(0.0496248,926.28,0)],[( -0.0495686,-774.68,0),(0.0496386,783.92,0)]]; max_bonferroni_family_p=0.0 | supported |
| H2 | 1 | hypothesis | For each frequency target w1..w5, at least one of the four contemporaneous phase variables has a nonzero conditional effect on Δw, after controlling all five current frequencies and recording intercepts (linear conditional-effect screen). This is a group claim per target, not evidence for every angl | inconclusive |
| T2 | 1 | test | tests H2 with `test_phase_group.py`: target_joint_wald_p_coeffs [(3003.30,0,[0.086436,-0.001564,0.012839,0.078613]),(5101.27,0,[-0.284560,0.101419,0.092557,-0.002871]),(3004.38,0,[0.095931,-0.191371,0.087541,0.005280]),(5520.73,0,[0.092396,0.094125,-0.283230,0.094014]),(2884.25,0,[0.000980,0.002120, | supported |
| H3 | 1 | hypothesis | As a competing driver class to phase-mediated coupling, each Δw_i has at least one non-self current frequency with a direct conditional linear effect after controlling all four phases, all frequency variables and recording intercepts. Group-level claim, not each cross-frequency pair. · predicts: Fou | inconclusive |
| T3 | 1 | test | tests H3 with `test_freq_group.py`: target_joint_wald_p_coeffs [(6.2524,0.18108,[0.001576,-0.000740,-0.003325,-0.001025]),(6.0003,0.19912,[0.002371,0.000601,0.001194,0.003601]),(4.9604,0.29138,[0.001049,-0.000121,0.000414,-0.003469]),(6.1826,0.18592,[0.000335,0.000374,0.001209,0.004235]),(0.3901,0.9 | refuted |
| H4 | 1 | hypothesis | On the two independent validation recordings, each Δw_i has at least one nonzero phase coefficient conditional on all current states and recording intercepts, confirming H2's phase-driver group result. · predicts: HAC joint four-phase coefficient test rejects for each of five frequency targets; the  | inconclusive |
| T4 | 1 | test | tests H4 with `test_phase_validation.py`: target_joint_wald_p_coeffs [(2194.55,0,[0.083335,0.001136,0.009283,0.084227]),(4478.30,0,[-0.296622,0.099458,0.108351,0.001490]),(2753.91,0,[0.098943,-0.187885,0.090773,0.004079]),(3589.15,0,[0.097129,0.096153,-0.286855,0.093091]),(2023.23,0,[-0.000911,-0.00 | supported |
| D1 | 2 | decision | Episode 2 coverage plan: carry forward supported H1/H2/H4 and refuted H3 without changing their scope. Unresolved topology remains broad: H2/H4 are group phase-to-frequency effects, not individual bus edges, and H3 only rejects its target-wide nonself linear-frequency group claim. Prioritize the unt | inconclusive |
| H5 | 2 | hypothesis | At least one of the 16 off-anchor current-frequency terms (w_j with j neither bus 1 nor the phase's locally indexed bus) has a nonzero direct linear conditional effect on a phase-change target, within the conditional linear model on the two validation recordings. · predicts: After controlling all ni | inconclusive |
| D2 | 2 | decision | Correction before interpreting H5: there are 20 frequency→phase ordered pairs total, of which H1 addresses eight (w1→each phase and each local wi→phii), leaving 12 off-anchor pairs, not 16. test_offanchor.py tests exactly the 12 enumerated in H5's about field. The preregistered 0.003125 cutoff is co | inconclusive |
| T5 | 2 | test | tests H5 with `test_offanchor.py`: 12 off-anchor conditional coefficients on validation: min raw HAC p=0.0594301883 (w2→phi4; beta=0.0001209997, SE=0.0000641909); other p-values range 0.0594–0.8118. Bonferroni threshold pre-registered at 0.003125. Not significant. | inconclusive |
| H6 | 2 | hypothesis | At least one frequency-change target has a nonzero conditional phase-difference sine component beyond the linear phase and all other current-state terms in the validation recordings. · predicts: For at least one of five Δw targets, the four coefficients on sin(phi_j-phi_i), j≠i (with phi1=0), jointl | inconclusive |
| T6 | 2 | test | tests H6 with `test_sine_terms.py`: Target-wise joint HAC Wald p-values (four sine terms each): w1 0.181356; w2 0.474246; w3 0.215923; w4 0.017770; w5 0.000001961. Registered maximum p=0.474246, exceeding 0.01. | inconclusive |
| D3 | 2 | decision | H6 has a preregistration mismatch: its claim is 'at least one' target, but the registered maximum of the five target-wise p-values can only support an all-target claim. Do not use H6's inconclusive result to claim absence. I will make a transparent corrected secondary family test from the already-re | inconclusive |
| H7 | 2 | hypothesis | At least one frequency target has a nonzero joint conditional association with its four current sine phase-difference terms, beyond the linear current-state controls, on validation. · predicts: The minimum of the five target-wise HAC joint p-values is below 0.002 (Bonferroni familywise 0.01 across f | inconclusive |
| T7 | 2 | test | tests H7 with `test_sine_terms.py`: Minimum target-wise HAC joint Wald p=1.961162057976175e-06 (w5; joint statistic 31.9473, 4 df), below Bonferroni threshold 0.002. Other target-wise p values: 0.181356, 0.474246, 0.215923, 0.017770. | supported |
| D4 | 2 | decision | Model decision: retain the existing linear conditional derivative VAR for submission. The training-only check reports 1-step change R² 0.580, 10-step R² 0.860, and bounded 10-step 1SD/3SD pushes (0.69/1.04 data ranges), with no instability flag. It compares favorably with persistence (0) and the rep | inconclusive |

Sessions: [s01](20261204-152000-study-grid-structured-0.4-72092-m001-g1c2-r0/s01.md) · [s02](20261204-152000-study-grid-structured-0.4-72092-m001-g1c2-r0/s02.md)

## The agent's notes at the end

```
gave rollout change R² 0.580 at 1 step, 0.860 at 10 steps; push response largest move 0.69 and 1.04 data ranges at 1SD/3SD over 10 steps. Equations include 90 terms; assess whether a more mechanistic sparse model is possible. Graph excludes self-pairs (72 nonself ordered pairs).

## Next episode agenda
1. Explicitly revisit the untested direct topology branch: pre-register candidate phase-pair/sine coupling hypotheses; fit conditional torque models Δwi ~ damping wi + sum_j Kij sin(phij-phii), with phi1=0, and test pairwise links using familywise/HAC or recording-heldout confirmation. Do not claim unselected pairs absent.
2. Investigate alternative common load/noise forcing and recording-heldout robustness; use a rival model and validation only for confirmation.
3. Compare mechanistic sine model to current linear derivative model for validation prediction and rollout/push stability. Preserve H1, H2/H4 and H3 meanings when reconciling.

## Episode 2 / final ledger
- Continued from the episode-1 findings; no repeated data report (O1 already reproducible).
- H5/T5: tested the 12 remaining off-anchor frequency→phase pairs jointly as a family on validation, controlling all current states and recording, HAC lag 20. Minimum p=0.05943 > 0.003125; **inconclusive**, not absence. H5's initial text said 16, corrected before test: exactly 12 are enumerated in `about`.
- H6/T6: tested the four sine angle-difference coefficients per frequency target on validation. Its registered maximum-p statistic did not fit the “at least one” claim; verdict remains **inconclusive** (max p=0.4742), not evidence of absence.
- H7/T7 is a transparent correction of H6 aggregation: min of five joint p-values=1.96e-6 < 0.002 Bonferroni threshold. Supports at least one target's sine-term group, apparently w5 only; this was corrected after inspecting validation outputs, so analysis flexibility remains. No individual phase→frequency edge established.
- Final graph contains all 72 nonself ordered pairs. H1's eight kinematic conditional edges ranked highest. Phase→frequency pairs provisionally ranked high from H2/H4 group results and screening, not all asserted as individually verified. H3 rejects only the target-wide “every frequency target has a nonself-frequency effect” group claim; no individual frequency pair ruled out. Remaining pairs are provisional, not absences.
- Retained linear conditional derivative equations/model (90 terms), not altered based on post-inspection nonlinear finding. Training-only check: change R² 0.580 (1 step), 0.860 (10 steps); push moves 0.69/1.04 data ranges for 1/3 SD. Submission 1 achieved validation one-step R² 0.5880, matching VAR reference. This validates prediction only, not graph or pushed causal responses.
- Remaining unresolved: individual phase→frequency topology and bus connectivity; individual/nonlinear pair effects; absence of off-anchor frequency→phase effects; common unobserved forcing/interventions. Do not describe them as decided absences.
```
