# Study: grid · `20261204-143248-study-grid-structured-0.4-67357-c007-gen1-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0682 · stop: episodes done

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
| 1 (chosen) | 1 | 0.588 | 0.575 | 1.000 | 60% / 20% | Kinematic phase derivatives have direct conditional dependence on bus-1 and local bus frequencies with stable approximately -1/+1 coefficients (H1). A joint set of phase-difference features predicts frequency increments  |
| 2 | 2 | 0.588 | 0.575 | 1.000 | 60% / 20% | Use a full-state linear VAR for approximate derivatives and one-step prediction. H1 supports the eight bus-frequency→relative-phase kinematic relations; H2 supports only the joint angle-difference predictive contribution |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (4 supported, 1 inconclusive), 5 tests, 3 decisions; 187 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | data/train.csv: rows=12000 recordings=3 lengths=[4000, 4000, 4000] missing=0
units: w=Hz deviation; phi=radian; dt=0.05 s
ranges:
 w1 -1.11880 1.20832 sd=0.34105
 w2 -1.23930 1.32307 sd=0.35827
 w3 -1.25130 1.44770 sd=0.33720
 w4 -1.50771 1.12357 sd=0.36956
 w5 -1.47451 1.07060 sd=0.34630
 phi2 -0.9 | inconclusive |
| H1 | 1 | hypothesis | For each relative angle phi2..phi5, its one-step derivative has a direct conditional dependence on its own bus frequency and bus 1 frequency, with coefficients near +1 and -1 respectively (state units Hz deviation and radians; finite difference per second); phases and all other frequencies are contr | inconclusive |
| T1 | 1 | test | tests H1 with `test_kinematics.py`: coefficients (recording, phi_index, w1, local_w):
0 2 -0.989596 0.988502
0 3 -0.992150 0.990925
0 4 -0.991936 0.992710
0 5 -0.992803 0.994574
1 2 -0.988862 0.987360
1 3 -0.991557 0.988142
1 4 -0.989438 0.993462
1 5 -0.989495 0.991923
2 2 -0.989917 0.992987
2 3 -0. | supported |
| H2 | 1 | hypothesis | The contemporaneous angle-difference feature set (all 10 sin(phi_i-phi_j), with phi1 fixed at zero) improves out-of-recording prediction of frequency increments beyond all five current frequencies; this is a predictive group claim, not a claim that every pair is a direct network edge. · predicts: Le | inconclusive |
| T2 | 1 | test | tests H2 with `test_angle_prediction.py`: heldout 0 target_gains 0.214778,0.309329,0.244516,0.316218,0.216189
heldout 1 target_gains 0.209953,0.312581,0.200464,0.326916,0.224660
heldout 2 target_gains 0.183367,0.282161,0.166213,0.296210,0.164840
mean_heldout_R2_gain 0.244560 | supported |
| D1 | 1 | decision | Prioritize a validated linear transition model over the exploratory nonlinear fit: full-state VAR has the known validation reference score (.588), while adding a 10-term sine basis did not improve validation performance. H1 establishes the strong local kinematic frequency-to-phase relation across al | inconclusive |
| D2 | 2 | decision | Episode 2 carries forward H1's supported kinematic frequency→phase magnitude claim and H2's joint phase-feature prediction claim, without treating either as proof of individual network links. The unresolved main branch is phase→frequency coupling; an unexamined class is cross-frequency→frequency cou | inconclusive |
| H3 | 2 | hypothesis | At least one relative phase phi2..phi5 has a nonzero instantaneous linear conditional effect on a frequency derivative w1..w5, controlling all nine current state variables and recording intercepts; this is a group claim, not all 20 edges. · predicts: The smallest two-sided HAC-robust normal p-value  | inconclusive |
| H4 | 2 | hypothesis | At least one cross-frequency variable w1..w5 has a nonzero instantaneous linear conditional effect on another frequency derivative, controlling all nine current state variables and recording intercepts; this group claim does not establish all listed links. · predicts: The smallest two-sided HAC-robu | inconclusive |
| T3 | 2 | test | tests H3 with `test_conditional_groups.py`: phase_to_frequency_min_p=0; top coefficients: phi2→w2 -5.6912 (t=-71.37), phi3→w3 -3.8274 (t=-54.55), phi4→w4 -5.6646 (t=-73.94), phi5→w5 -3.6329 (t=-53.37), phi3→w2 +2.0284 (t=30.75). This is a group result, not separate confirmation of all listed links. | supported |
| T4 | 2 | test | tests H4 with `test_conditional_groups.py`: frequency_to_frequency_min_p=0.0149909; next p-values .03984, .04028, .04946. Top coefficient w5→w4=+0.08470 (t=2.433). No coefficient passes the prespecified Bonferroni threshold; this does not establish absence. | inconclusive |
| H5 | 2 | hypothesis | The phase→frequency conditional-effect group from H3 replicates on the two unused validation recordings: at least one of the 20 full-state conditional linear coefficients is nonzero. · predicts: Minimum two-sided HAC p-value among validation phase→frequency coefficients is below 0.0025 (Bonferroni 0 | inconclusive |
| T5 | 2 | test | tests H5 with `test_validation_phase.py`: validation phase_to_frequency_min_p=0; top conditional effects phi2→w2=-5.9324 (t=-66.68), phi3→w3=-3.7577 (t=-51.89), phi4→w4=-5.7371 (t=-59.64), phi5→w5=-3.5079 (t=-44.57), phi3→w2=+1.9892 (t=24.89). Validation recordings independently reproduce the group  | supported |
| D3 | 2 | decision | H3's training-only conditional-effect group and H5's unused-validation replication both support that at least one phase→frequency linear conditional effect exists; the repeated local phase→own-frequency and cross-bus coefficients are strong, but the group tests do not certify every listed edge. H4's | inconclusive |

Sessions: [s01](20261204-143248-study-grid-structured-0.4-67357-c007-gen1-r1/s01.md) · [s02](20261204-143248-study-grid-structured-0.4-67357-c007-gen1-r1/s02.md)

## The agent's notes at the end

```
agnitude criterion and explicit multiple-testing control. Do not read H2 as evidence for all 10 phase pairs.
3. Investigate frequency→frequency and phase→frequency links separately; distinguish conditional direct effects from predictive associations. Rank all 72 non-self pairs, and only omit pairs if tested absent.
4. Consider smoothing/derivative noise and robust sparse or regularized fitting; compare against VAR. Preserve episode-separated recordings for confirmation. Avoid choosing a model on validation and interpreting coefficient terms as causality.
5. Re-run truth-free check after every equation/model edit; inspect multi-step rollouts and 1/3 SD pushes. Check files' equation schema as well as one-step scores.

# Episode 2 carry-forward / final state

## New tests
- H3: all-state conditional regression of frequency derivatives on all nine contemporaneous state variables, recording intercepts, within-recording HAC(20), Bonferroni over 20 phase→frequency candidates. Training minimum p printed as 0 (floating underflow), with very large t statistics on local-angle→local-frequency effects. Supports **at least one** conditional linear phase→frequency association, not all listed edges; latent forcing / non-interventional caveats remain.
- H4: the same conditional/HAC family for 20 cross-frequency→frequency pairs had minimum p=.0149909, above .0025. Inconclusive, not absence.
- H5: same phase→frequency family on two held-out validation recordings independently reproduced strong effects (minimum p printed 0; e.g. phi2→w2 coefficient -5.932, t=-66.68). Group replication supports at least one effect, not all 20 edges.
- Scripts: `test_conditional_groups.py` (training H3/H4) and `test_validation_phase.py` (validation H5). H1/H2 remain the episode-1 tests as summarized above.

## Files / coverage / limits
- `check` on corrected files: 90 terms / 9 equations; rollout change R² .580 (1 step), .860 (10); 1-SD and 3-SD pushes move at most .69 and 1.04 data ranges over 10 steps. Keep the full-state VAR; prior submission #1 scored .588 on validation, matching reference, and the sine-augmented model previously did not beat it.
- Keep every one of 72 ordered non-self pairs in graph.json. H1's eight frequency→phase links are magnitude-supported and top-ranked. H2 is joint sine-feature prediction, not individual edges. H3/H5 establish a phase→frequency group signal only. H4 did not establish cross-frequency links or their absence. Scores on other pairs remain provisional training-screen rankings.
- Unresolved branch: individual topology among the phase-difference terms and frequency pairs. If another episode existed, use physically motivated sine-difference regressions with held-out recordings and multiple-testing control, and test individual conditional effects/absences. Avoid treating model terms or group findings as per-edge causal decisions. Dense linear VAR equations remain approximate; stability/push checks are finite-horizon behavior, not causal validation.
```
