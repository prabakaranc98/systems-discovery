# Study: chain3 · `20261204-152033-study-chain3-structured-0.4-72089-m001-g1c2-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0468 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 27% | 0.160 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.165 |
| SINDy (equations, model) | – | 100% / 14% | 0.168 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.245 | 0.160 | 1.000 | 100% / 27% | Conditional derivative modeling supports s2→s1, s1→s2, s3→s2, and s2→s3 as direct effects under the observed-state quadratic dynamics assumption (H1). The two other directions had very small quadratic-model partial R² in |
| 2 | 2 | 0.245 | 0.160 | 1.000 | 100% / 27% | The contemporaneous measured-state conditional quadratic dynamics contain strongly supported s2→s1, s1→s2, s3→s2, and s2→s3 effects (H1, validation HAC tests after training screening). The two remaining directions, s3→s1 |

## Discovery trace (lab notebook)

1 observations, 3 hypotheses (2 supported, 1 inconclusive), 3 tests, 3 decisions; 154 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 2500-row recordings and validation 2×2500; dt=0.1, no missing values, dimensionless positive s1-s3. Strong own lag autocorrelation (~.978-.991 training); cross-lag correlations especially s1→s2 and s2→s1 negative. Validation has a second recording with much wider ranges and v | inconclusive |
| D1 | 1 | decision | Coverage ledger: screen suggests s2→s1, s1→s2, s3→s2, s2→s3 are sizable conditional derivative associations; s3→s1 and s1→s3 are near zero. This is screening only. First test the four prominent directions as a group of all-four effects using a preregistered nonlinear conditional derivative test on i | inconclusive |
| H1 | 1 | hypothesis | Each of s2→s1, s1→s2, s3→s2, and s2→s3 has a nonzero direct conditional effect on the target's instantaneous change, represented by linear and quadratic state terms, conditional on the other full-state polynomial terms of degree ≤2. · predicts: In the two unused validation recordings, each driver bl | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: s2→s1 Wald χ²(4)=3596.77, p underflow 0; s1→s2 χ²(4)=2859.32, p underflow 0; s3→s2 χ²(4)=694.08, p=6.67e-149; s2→s3 χ²(4)=507.93, p=1.29e-108; max p=1.28933e-108. | supported |
| H2 | 1 | hypothesis | The conditional predictive magnitude of the two screened weak directions s3→s1 and s1→s3, in the quadratic state-derivative model, is small on validation: each adds less than 1% of reduced-model derivative residual variance in each validation recording. · predicts: All four per-recording partial-R²  | inconclusive |
| D2 | 2 | decision | Carry forward episode-one unresolved weak directions s3→s1 and s1→s3; their low partial R² is only magnitude evidence and does not decide absence. Following handoff before any predictor tuning, test an unexamined driver class: lagged cross-variable changes as incremental predictors conditional on cu | inconclusive |
| H3 | 2 | hypothesis | At least one of the six lagged cross-variable directions adds a nonzero linear conditional predictive effect on next-step change in validation recordings, beyond current full quadratic state and the target's own one-step change history. · predicts: For at least one ordered pair driver != target, the | inconclusive |
| T2 | 2 | test | tests H3 with `test_h3.py`: s2→s1 p=0.142683910379; s3→s1 p=0.241992078865; s1→s2 p=0.666489889466; s3→s2 p=0.620421375834; s1→s3 p=0.871441899069; s2→s3 p=0.966778320273; minimum HAC p=0.142683910379. | inconclusive |
| T3 | 2 | test | tests H2 with `test_h2.py`: recording=0 s3→s1 partial_R2=0.00338129436; recording=0 s1→s3 partial_R2=0.00302473599; recording=1 s3→s1 partial_R2=0.000837424882; recording=1 s1→s3 partial_R2=0.000867826762; max_partial_R2=0.0033812943629680792. | supported |
| D3 | 2 | decision | H3's exploratory lagged-prediction group test was inconclusive (minimum HAC p=.143, not below .00833); do not interpret this as absence or revise H1, which concerns a different contemporaneous conditional effect. H2 is now supported as a magnitude result: the two directions s3→s1 and s1→s3 each have | inconclusive |

Sessions: [s01](20261204-152033-study-chain3-structured-0.4-72089-m001-g1c2-r0/s01.md) · [s02](20261204-152033-study-chain3-structured-0.4-72089-m001-g1c2-r0/s02.md)

## The agent's notes at the end

```
The equations are pooled polynomial central-difference fits (degree ≤2); no `check` was run due to episode step budget. Validation one-step R² submitted = 0.2449 (VAR reference .1639). Dynamics, stability and equations remain unverified.

## Carry-forward / next actions
1. Before more coefficient tuning, investigate another driver class/rival: lagged Granger / conditional lagged prediction, with recordings kept separate and controls for own past and the other variables. Interpret as prediction, not direct contemporaneous effect.
2. Revisit weak directions s3→s1 and s1→s3 with an error-controlled test and/or test alternative nonlinear/sinusoidal forms. Do not call them absent from low partial R².
3. Reproduce the report script, preserve independent recordings and report ranges. Use validation only for confirmation, not repeated tuning.
4. Run `check` on the current files immediately; inspect rollout and push stability. Repair the model and recheck if feasible before any second submission. Compare against persistence and simple linear VAR.
5. For any test record, make the script print a unique exact `STATISTIC ...` line at full precision, and ensure `result`, `value` exactly match that line; H2 recording was rejected despite rerunning, so resolve that protocol issue.

# Episode 2 completion (final)
- Followed the handoff before tuning: H3 tested lagged one-step changes of each driver conditional on current full quadratic state and all three previous changes. Validation HAC tests (lag 20), Bonferroni over six pairs: minimum p=.14268; group result inconclusive, not evidence of no lagged prediction.
- H2 was successfully recorded on rerun: max per-recording partial R² for s3→s1 and s1→s3 = .0033813 (<.01). This supports only the registered small-increment magnitude claim for these quadratic derivative comparisons. Neither edge is declared absent.
- H1 continues as supported: four strong conditional contemporaneous effects on validation with HAC multiple-test control; not randomized causation.
- Coverage ledger: s2→s1, s1→s2, s3→s2, s2→s3 are supported conditional effects; s3→s1 and s1→s3 have small tested quadratic predictive increments but remain unresolved as causal absences; six lagged predictive directions screened jointly with inconclusive outcome. Hidden drivers, nonlinear alternatives, and other lags remain unexamined.
- Checked the submitted model: training rollout change R² .186 at one step and .596 at ten steps; maximum 10-step displacement .39 data range for 1-SD pushes and .67 for 3-SD pushes. Term count 30; all six directed pairs are in graph. These are training diagnostics, not causal validation.
- Final submission #2 retained the episode-one pooled degree-2 central-difference model and graph ranking; validation one-step R²=.2449 (provided VAR benchmark .1639). No further submission needed. Residual limitations: only three training and two validation recordings, high autocorrelation, run range heterogeneity, and no intervention evidence.
```
