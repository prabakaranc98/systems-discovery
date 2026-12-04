# Study: particles · `20261204-143248-study-particles-structured-0.4-67358-c007-gen1-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0591 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 82% / 25% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.523 | 0.522 | 1.000 | 82% / 25% | There is a conditional position contribution to acceleration (H1 omnibus), with the specific confirmed positive links x2→v1 and x1→v2 supported on the independent training recording (H3). All own velocity→position-rate l |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (4 supported, 1 inconclusive), 5 tests, 3 decisions; 214 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report from train (3 independent recordings × 4000; 12,000 rows) and validation (2 × 4000; 8,000 rows). Columns x1..x4 (positions, stated length units), v1..v4 (velocities, stated length/time units), dt=0.05 s; no missing values. Train ranges: x1 [-1.718,1.688], x2 [-1.840,1.706], x3 [-1.620,1. | inconclusive |
| H1 | 1 | hypothesis | At least one of the four current positions has a nonzero conditional linear effect on at least one next-step velocity increment (acceleration), jointly across targets, after controlling for all current velocities and an intercept. This is an omnibus existence claim, not a claim about every listed ed | inconclusive |
| T1 | 1 | test | tests H1 with `test_positions_omnibus.py`: Observed joint position addition reduced SSE by 46857.7448; 0/399 block-wild-bootstrap null draws reached it; p=0.0025. | supported |
| H2 | 1 | hypothesis | Each of the six adjacent-position-to-acceleration links in the four-particle chain has a positive conditional linear effect: x2→v1, x1→v2, x3→v2, x2→v3, x4→v3, x3→v4, conditional on all other current positions and velocities. All six are asserted, not merely at least one. · predicts: On the previous | inconclusive |
| T2 | 1 | test | tests H2 with `test_adjacent_confirm.py`: On recording 2, coefficients were all positive but adjusted bootstrap p-values were [0.003, 0.009, 0.213, 0.024, 0.045, 0.129] in the tested pair order; the largest (registered statistic) was 0.213. | inconclusive |
| H3 | 1 | hypothesis | On the independent confirmation recording, both adjacent links x2→v1 and x1→v2 have positive conditional linear effects on acceleration, given all other positions and velocities. · predicts: Each of the two one-sided effects survives familywise correction over all six adjacent links at adjusted p<0. | inconclusive |
| H4 | 1 | hypothesis | Each own velocity directly predicts positive position rate: v_i→x_i for i=1..4, conditional on all current positions and velocities. This asserts all four conditional linear kinematic links. · predicts: On confirmation recording 2, all four own-velocity coefficients in the position-rate regression a | inconclusive |
| D1 | 2 | decision | Episode 2 carry-forward: the unresolved adjacent position→acceleration branch is still not a claim that all six links exist (H2 inconclusive); H3 isolates the first two strong candidates. H4 is the unverified own-velocity→position-rate branch. Other driver classes, especially conditional velocity ef | inconclusive |
| T3 | 2 | test | tests H3 with `test_adjacent_confirm.py`: For the confirmation recording, x2→v1 coefficient 0.4392 (raw bootstrap p=0.0005, six-link-adjusted p=0.003) and x1→v2 coefficient 0.4135 (raw p=0.0015, adjusted p=0.009); max adjusted p=0.009. | supported |
| T4 | 2 | test | tests H4 with `test_kinematics.py`: Own velocity coefficients in position rates were [0.9924, 0.9894, 0.9865, 0.9890]; each raw bootstrap p=0.0005 and Bonferroni-adjusted p=0.002; maximum adjusted p=0.002. | supported |
| H5 | 2 | hypothesis | At least one current velocity has a nonzero conditional linear effect on at least one next-step velocity increment, jointly across four acceleration targets, conditional on all current positions and the other velocities. This group claim asserts at least one effect, not every velocity-target pair. · | inconclusive |
| T5 | 2 | test | tests H5 with `test_velocity_block.py`: Adding the four current velocities to the position-only acceleration model reduced SSE by 4051.3124; none of 1999 block-wild-bootstrap draws matched the observed statistic, giving p=0.000500. | supported |
| D2 | 2 | decision | Episode 2 extended coverage with H5, a conditional velocity→acceleration omnibus, and re-ran the formerly unverified H3/H4 scripts with the printed statistic now matching the notebook records. H3 supports the two specified position→acceleration links at familywise-adjusted bootstrap p≤0.009; H4 supp | inconclusive |
| D3 | 2 | decision | Built graph.json with all 56 off-diagonal ordered pairs, verified H3/H4 links scored highest, and remaining pairs ranked provisionally by absolute full-training conditional linear coefficients; no pair is omitted or described as a tested absence. equations.json/model.py are the full train-fitted lin | inconclusive |

Sessions: [s01](20261204-143248-study-particles-structured-0.4-67358-c007-gen1-r1/s01.md) · [s02](20261204-143248-study-particles-structured-0.4-67358-c007-gen1-r1/s02.md)

## The agent's notes at the end

```
eleration prediction conditional on velocities (block bootstrap p=.0025). This is a group result, not individual edges.
- H2/T2: inconclusive as a claim that all six adjacent position→acceleration links exist (largest six-family adjusted p=.213). In recording 2, individual adjusted p-values for x2→v1 and x1→v2 were .003 and .009, but that run also supplied the candidate screening; do not call this an independent confirmation.
- **Correction to T3/H3:** The initial `test_adjacent_confirm.py` mistakenly filtered `recording=='2'`, the same run as H2 screening, despite H3 preregistering an independent confirmation. It therefore does not meet H3's plan. A genuine rerun `test_adjacent_confirm_run0.py` used recording 0: x2→v1 adjusted p=.015, x1→v2 adjusted p=.003, maximum=.015, so H3's both-links-at-adjusted-p<.01 criterion is not met (inconclusive). Do not treat H3 as confirmed. The initial notebook's T3 supported label is erroneous and should be superseded.
- H4/T4: own v_i→x_i position-rate coefficients [.9924,.9894,.9865,.9890], four-way adjusted bootstrap p=.002 on recording 2. Positive conditional associations, but not tested across a second independent recording; plausible kinematic relation, not proof of all intervention effects.
- H5/T5: adding the velocity block to a position-only acceleration model on recording 2 gives block-bootstrap omnibus p=.0005. Supports at least one conditional group association only; no individual velocity→acceleration edges decided.
- All block bootstrap tests have residual dependence/model assumptions; nonlinear and unmeasured forcing remain limitations.

## Artifacts and score
- `graph.json` lists all 56 off-diagonal pairs. It ranks H4 own-velocity links and candidate position links high, but x2→v1/x1→v2 are not independently confirmed under H3. Treat untested pairs as provisional screen-ranked, not absent. No graph pair omitted.
- `equations.json`/`model.py`: full train-fit linear derivative and Euler dt=.05 state prediction (72 coefficients including constants). This is predictive, not causal validation of every coefficient.
- `check`: training rollout Δ-state R²=.534 at 1 step, .539 at 10; largest displacement .47× range for 1-SD pushes and .69× for 3-SD; 56/56 graph coverage.
- Submitted once, validation one-step Δ-state R²=.5231, matching the stated VAR(1) reference .5231. Do not claim a prediction improvement.

## Try next
- Correct the lab status for H3 if another episode is available, recording the run-0 result as inconclusive. Retest the leading position links on a truly unused recording with pre-fixed family and threshold. Recheck own-velocity position-rate effects independently.
- Test individual velocity→acceleration pairs, nonlinear force contributions, and remaining branches using recording-held-out confirmation and multiplicity control. Compare sparse/local-force models to the dense VAR in rollout, pushed-response stability and validation change-R². Keep graph screens provisional absent valid tests.
```
