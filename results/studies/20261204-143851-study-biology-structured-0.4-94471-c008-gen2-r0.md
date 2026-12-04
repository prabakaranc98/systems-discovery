# Study: biology · `20261204-143851-study-biology-structured-0.4-94471-c008-gen2-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0581 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.609 | – | -0.004 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | -0.053 | -0.870 | 0.609 | – | The train data support one selected out-of-recording predictive association (G1(t) improves forecasting ΔG5 beyond G5(t) in recording 2, after pair selection on recordings 0 and 1; H2). This does not establish a causal e |
| 2 (chosen) | 2 | -0.004 | -0.004 | 0.609 | – | Only limited predictive evidence is supported: training-selected G1→G5 improved ΔG5 prediction in one training recording confirmation (H2), but this is not causal identification; validation’s independent conditional test |

## Discovery trace (lab notebook)

2 observations, 6 hypotheses (1 supported, 2 refuted, 3 inconclusive), 6 tests, 3 decisions; 181 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report: train has 63 rows, 3 recordings, 10 normalized-expression variables, 50-unit intervals, no missing values; validation has 21 rows, 1 recording, same variables/interval, no missing values. Exact ranges, lag-1 autocorrelations, top lagged cross-correlations and change ranges are printed b | inconclusive |
| H1 | 1 | hypothesis | At least one of the 18 candidate current-state inputs G1..G10 except the target improves one-step change prediction for G3 or G8 beyond the target's own current expression, in a held-out training recording. This is a prediction claim, not an edge or causal claim. · predicts: After selecting one sour | inconclusive |
| T1 | 1 | test | tests H1 with `screen.py`: 18 candidates; selected G5→G8; discovery reductions 0.009497 and 0.257157; discovery mean 0.133327; recording-2 confirmation fractional SSE reduction 0.043514. | refuted |
| H2 | 1 | hypothesis | At least one of the 90 directed cross-gene pairs improves one-step expression-change prediction beyond target autoregression in a held-out training recording; this is a broad predictive screen, not evidence that any edge is causal. · predicts: Selecting the pair with the largest mean fractional SSE  | inconclusive |
| T2 | 1 | test | tests H2 with `broad_screen.py`: 90 pairs; selected G1→G5; discovery reductions 0.496644 and 0.309104; mean 0.402874; recording-2 confirmation reduction 0.710795. | supported |
| H3 | 1 | hypothesis | For the preselected pair G1→G5, the G1(t) coefficient in a linear model of ΔG5 conditional on the other nine genes' current values is nonzero in training recording 2. This is conditional association evidence under a linear specification, not identified causation. · predicts: In recording 2, adding G | inconclusive |
| T3 | 1 | test | tests H3 with `conditional.py`: n=20, 11 parameters; coefficient G1 −0.31826116; HAC(2) SE 0.13485443; absolute t=2.360035; controls intercept and G2–G10. | inconclusive |
| O2 | 1 | observation | Exploratory leave-one-recording-out change-prediction diagnostic: ridge α=100 had held-out per-recording Δ R² 0.073030, 0.030404, −0.033325 (mean 0.023370); less shrinkage performed substantially worse. Own-target OLS mean Δ R² −0.354074 (recording scores 0.167274, −0.429465, −0.800032). Not preregi | inconclusive |
| D1 | 1 | decision | No pair is identified as causal. Pair-status ledger: G1→G5 is prediction-only supported (H2), while its conditional effect under controls G2–G10 in recording 2 is inconclusive (H3; /HAC t/=2.360035); H1's specifically selected G5→G8 predictive claim was refuted at its 0.05 usefulness threshold. The  | inconclusive |
| H4 | 2 | hypothesis | In the independent validation recording, G1 has a nonzero linear conditional association with ΔG5 given all nine other current expression values (including G5); this is conditional-effect evidence, not identified direct causation. · predicts: Adding G1 to the linear regression of ΔG5 on an intercept | inconclusive |
| H5 | 2 | hypothesis | In the independent validation recording, G8 has a nonzero linear conditional association with ΔG6 given all nine other current expression values (including G6); this is conditional-effect evidence, not identified direct causation. · predicts: Adding G8 to the linear regression of ΔG6 on an intercept | inconclusive |
| T4 | 2 | test | tests H4 with `confirm.py`: G1→G5 coefficient 0.00241988, HAC2 SE 0.04533183, /t/ 0.053381; n=20, parameters=11. Validation independent conditional test; threshold 3.5 not met. | inconclusive |
| T5 | 2 | test | tests H5 with `confirm.py`: G8→G6 coefficient 0.40385070, HAC2 SE 0.19855205, /t/ 2.033979; n=20, parameters=11. Validation independent conditional test; threshold 3.5 not met. | inconclusive |
| H6 | 2 | hypothesis | The training-discovered pair G1→G5 improves one-step ΔG5 prediction beyond current G5 alone in the independent validation recording, replicating the predictive result (not proving a causal edge). · predicts: The validation fractional SSE reduction from adding current G1 to an intercept-plus-G5 model | inconclusive |
| T6 | 2 | test | tests H6 with `replicate.py`: n=20, baseline SSE=0.0079009383, augmented SSE=0.0072488310, fractional SSE reduction=0.082535. The pre-registered 0.10 usefulness threshold was not met. | refuted |
| D2 | 2 | decision | Episode 2 strategy: investigate unresolved branches rather than tune predictors. Independent validation conditional regressions (H4 G1→G5, H5 G8→G6) are inconclusive at the pre-registered multiplicity-conservative threshold, and validation prediction replication H6 refutes the >0.10 usefulness thres | inconclusive |
| D3 | 2 | decision | Final check led to retaining the conservative baseline. Persistence gives training one-step change R² −0.001 (check display), 10-step rollout change R² −0.250, and zero displacement under 1- and 3-SD pushes; the long-horizon deficiency is explicit and not repaired because data do not justify a more  | inconclusive |

Sessions: [s01](20261204-143851-study-biology-structured-0.4-94471-c008-gen2-r0/s01.md) · [s02](20261204-143851-study-biology-structured-0.4-94471-c008-gen2-r0/s02.md)

## The agent's notes at the end

```
upported in training only by H2 (selected predictive screen, independent training recording confirmation fractional SSE reduction 0.710795); not an identified causal effect. H3 training conditional regression inconclusive (|HAC t|=2.360035). H4 validation conditional test inconclusive (|HAC2 t|=0.053381). H6 validation predictive improvement 0.082535, refutes only the registered usefulness claim >0.10, not absence.
- G8→G6: validation conditional test H5 inconclusive (|HAC2 t|=2.033979).
- H1 target-focused candidate screen was refuted as a useful prediction claim (threshold); it did not test gene-edge existence.
- Remaining 88/90 pairs untested individually (G1→G5 and G8→G6 individually investigated); no absence tests passed. All 90 pairs included in graph and ranked ordinally by training discovery screening stat. No edge identified causal.
- Drivers/branches explored: target-focused G3/G8 predictions, broad directed pair screen, and selected individual G1→G5 / G8→G6 conditional tests. Rival explanations include shared perturbation response, unobserved regulators, temporal trend/autocorrelation, selection, and nonlinear/lagged regulation.

## Model
Dense ridge model from episode 1 had 110 terms, training check rollout 10-step change R² 0.455 and 3-SD push 1.19× data range; validation submission #1 R² −0.0526. Final model is persistence (0 terms beyond 10 constants), equations all zero. Final check: one-step training change R² −0.001; 10-step rollout change R² −0.250; push movement 0 at 1 and 3 SD. Poor long rollout is a known failure, not hidden. Persistence is chosen because richer equations/causal structure are weakly supported and prediction CV was weak. The equations are not asserted as gene laws.

## Submission audit
Graph includes every cross-gene pair; scores only ordinal. Highest rank G1→G5 reflects screening and predictive H2, not an edge verdict. No absent pairs. Supported hypothesis cited: H2 only (prediction claim). H3/H4/H5/H6 are inconclusive/refuted for stated criteria, never recast as causal findings.

## Episode-end submission update
Submission #2 persistence validation one-step R² = −0.0041 (near stipulated persistence 0; better than submission #1 at −0.0526 and far better than the stated VAR(1) baseline −1.8144). It does not repair the failed 10-step training rollout change R² (−0.250); zero-push stability remains. No inference about graph or equations follows from validation score. Next: obtain more independent perturbation recordings, use perturbation annotations/known interventions to stratify or model inputs, preselect a very small number of pairs on discovery recordings, then test each pair on multiple independent perturbations with an adequate conditional model and multiplicity control; only claim direct causation from intervention/identification evidence. Explore lagged/nonlinear models only with enough data and held-out perturbation replicates. Keep explicit pair-status ledger and disclose both rollout and push checks.
```
