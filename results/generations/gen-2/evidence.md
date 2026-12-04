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

Spent $0.064; 2 submissions; refusals: [observation] Protocol: re-running data_report.py (exit 0) did not reproduce the numbers you recorded. R; [observation] Protocol: re-running data_report.py (exit 0) did not reproduce the numbers you recorded. R; [observation] Protocol: re-running data_report.py (exit 0) did not reproduce the numbers you recorded. R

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

Spent $0.054; 0 submissions; refusals: [hypothesis] Protocol: an existence claim needs a test with error control. Make the statistic a p-value; [test] Protocol: re-running test_h1.py (exit 0) did not reproduce the numbers you recorded. Recor; [test] Protocol: re-running test_h1.py (exit 0) did not reproduce the numbers you recorded. Recor; [test] Protocol: re-running test_h1.py (exit 0) did not reproduce the numbers you recorded. Recor; [test] Protocol: re-running test_h1.py (exit 0) did not reproduce the numbers you recorded. Recor; [test] Protocol: re-running test_h1.py (exit 0) did not reproduce the numbers you recorded. Recor

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | existence | Every listed frequency-to-phase edge is a direct conditional effect: w1 and the local bus frequency each contribute to the derivat | maximum two-sided normal-reference HAC p-value across 8 pre-specified  < 0.00625 | – | open | – |
| H2 | 2 |  | existence | At least one relative phase coordinate phi2..phi5 has a nonzero direct conditional linear-in-sine effect on at least one bus frequ | minimum two-sided normal-reference HAC p-value among 20 phase-sine coe < 0.0025 | – | open | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|

## grid, replicate 1 (`20261204-143248-study-grid-structured-0.4-67357-c007-gen1-r1`)

Tree: 5 hypotheses, 4 roots, max depth 1; calls: 40 (19 bash, 2 check, 2 submit).

Spent $0.068; 2 submissions; refusals: [observation] Protocol: re-running report.py (exit 0) did not reproduce the numbers you recorded. Record; [observation] Protocol: re-running report.py (exit 0) did not reproduce the numbers you recorded. Record; [test] Protocol: re-running test_kinematics.py (exit 0) did not reproduce the numbers you recorde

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

Spent $0.066; 1 submissions; refusals: [test] Protocol: re-running test_controlled_classes.py (exit 0) did not reproduce the numbers you; [test] Protocol: re-running test_controlled_classes.py (exit 0) did not reproduce the numbers you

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

Spent $0.059; 1 submissions; refusals: [test] Protocol: re-running test_adjacent_confirm.py (exit 0) did not reproduce the numbers you r; [test] Protocol: re-running test_adjacent_pair.py (exit 0) did not reproduce the numbers you reco; [test] Protocol: re-running test_kinematics.py (exit 0) did not reproduce the numbers you recorde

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
