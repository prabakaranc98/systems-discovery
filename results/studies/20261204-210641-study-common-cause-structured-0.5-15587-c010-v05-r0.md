# Study: common-cause · `20261204-210641-study-common-cause-structured-0.5-15587-c010-v05-r0`

Experiment E014 · harness agent-study 0.5.0 · model `gpt-6-luna` · 2 episodes · $0.0439 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.013 | 0.013 | 0.800 | – | The data support positive conditional drift contributions u1→u2 and u2→u3 (H1, H2). The learned equation model is a sparse-order linear conditional drift fit; only those two graph edges are treated as supported, while th |
| 2 | 2 | 0.013 | 0.013 | 0.800 | – | The time series support a positive direct u1→u2 contribution to Δu2 and a positive direct u2→u3 contribution to Δu3, conditional on the other current observed variables (H1, H2). Evidence for the other four directions is |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (2 supported, 4 inconclusive), 6 tests, 1 decisions; 1577 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 rows and validation 2 of 2500; dt=0.1. Three variables are complete, ranges train u1 [-2.992,2.498], u2 [-2.500,3.625], u3 [-1.061,1.277]; validation ranges comparable, no missing values. Autocorrelation is high: u1/u2 ~0.99 and u3 ~0.96-0.97. Simple raw st | inconclusive |
| H1 | 1 | hypothesis | u1 directly drives u2 with a positive linear contribution to its one-step change, conditional on current u2 and u3. · predicts: In the pooled training recordings, the coefficient of u1 in a linear regression of Δu2 on an intercept and current u1,u2,u3 is positive and has Newey–West HAC p<0.01 using  | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: u1 coefficient=0.01812, HAC SE=0.00186, z=9.746, two-sided p=1.93e-22; separate-recording coefficients=0.00918, 0.02254, 0.02279. | supported |
| H2 | 1 | hypothesis | u2 directly drives u3 with a positive linear contribution to its one-step change, conditional on current u1 and u3. · predicts: The training-data coefficient of u2 in Δu3 is positive with segment-aware Newey–West HAC two-sided p<0.01 at lag 50. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: u2 coefficient=0.0096673, HAC SE=0.0018641, z=5.1860, two-sided p=2.1482e-7; full conditional per-record u2 coefficients=0.0098757, 0.0088594, 0.0112449. | supported |
| H3 | 2 | hypothesis | u1 directly drives u3 with a positive linear contribution to its one-step change, conditional on current u2 and u3. · predicts: A pooled training regression of Δu3 on recording intercepts and current u1,u2,u3 gives a positive u1 coefficient with segment-aware Newey–West HAC two-sided p<0.01 (lag 50) | inconclusive |
| T3 | 2 | test | tests H3 with `test_h3.py`: u1 coefficient=-0.0007895, HAC SE=0.0017670, z=-0.447, two-sided p=0.6550; per-recording coefficients=0.000981, 0.000581, -0.002978. | inconclusive |
| H4 | 2 | hypothesis | u2 directly drives u1 through a nonzero linear contribution to its one-step change, conditional on current u1 and u3. · predicts: The pooled training coefficient of u2 in Δu1, controlling for recording intercepts and current u1,u3, has a segment-aware Newey–West HAC two-sided p<0.01 (lag 50). | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: u2 coefficient=0.003306, HAC SE=0.002052, z=1.611, two-sided p=0.1073; per-recording marginal coefficients for u2 in Δu1=-0.01247, -0.00713, -0.00313. | inconclusive |
| H5 | 2 | hypothesis | u3 directly drives u1 through a nonzero linear contribution to its one-step change, conditional on current u1 and u2. · predicts: The pooled training coefficient of u3 in Δu1, controlling for recording intercepts and current u1,u2, has a segment-aware Newey–West HAC two-sided p<0.01 (lag 50). | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: u3 coefficient=0.0008960, HAC SE=0.0036864, z=0.243, two-sided p=0.8080. The script’s auxiliary per-recording output is the u1 coefficient, not the tested u3 coefficient; the primary pooled HAC statistic is correctly indexed. | inconclusive |
| H6 | 2 | hypothesis | u3 directly drives u2 through a nonzero linear contribution to its one-step change, conditional on current u1 and u2. · predicts: The pooled training coefficient of u3 in Δu2, controlling for recording intercepts and current u1,u2, has a segment-aware Newey–West HAC two-sided p<0.01 (lag 50). | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: u3 coefficient=-0.003569, HAC SE=0.003516, z=-1.015, two-sided p=0.3101. The script’s auxiliary per-recording output reports the u1 coefficient rather than u3; the pooled primary coefficient is indexed correctly. | inconclusive |
| D1 | 2 | decision | The four remaining directed pairs produced no confirmed conditional effects at the pre-registered level; those tests are underpowered for absence and therefore remain unconfirmed rather than being omitted. I retained the two supported edges from episode 1 and the compact linear drift model (one-step | inconclusive |

Sessions: [s01](20261204-210641-study-common-cause-structured-0.5-15587-c010-v05-r0/s01.md) · [s02](20261204-210641-study-common-cause-structured-0.5-15587-c010-v05-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

- Continued from episode 1 without repeating O1. The system has three long independent recordings per split and strongly autocorrelated states; this makes raw state/change correlations unreliable and justifies conditional models and segment-aware uncertainty estimates.
- H1 (u1→u2, positive conditional linear contribution) and H2 (u2→u3, positive conditional linear contribution) remained the only supported direct-edge claims. Their episode-1 HAC tests gave p=1.93e-22 and 2.15e-7, respectively. H1 also had positive separate-recording coefficients 0.00918, 0.02254, 0.02279. Episode 2 did not add a replicate test of these claims.
- Screened four other directed pairs with conditional linear-change regressions and segment-aware Newey–West HAC, lag 50: u1→u3 p=0.655; u2→u1 p=0.107; u3→u1 p=0.808; u3→u2 p=0.310. All were inconclusive, not evidence of absence. Several helper outputs mislabeled/per-run reported the wrong coefficient, but the reported pooled tested coefficients, HAC p-values and test indices were correct; fix output labels before relying on auxiliary summaries.
- Linear one-step drift remained the selected compact model. The polynomial screen (up to cubic / interaction features) only added modest training fit. check reported 1-step change R² 0.009, 10-step rollout change R² 0.118, and modest bounded moves under 1 and 3 SD pushes. Submission #2 validation one-step R²=0.0125, the same as episode 1 and the stated VAR(1) reference; predictive performance is very weak.
- Next: prioritize a genuinely independent replication or an alternative controlled test for H1/H2; test absence only with pre-registered equivalence bounds/power, never infer it from nonsignificance. For model improvement, compare regularized candidate function classes by recording-held-out validation, preserving recording boundaries and not selecting a large polynomial on training fit alone. Ensure scripts print the exact tested coefficient and every auxiliary coefficient's name/index.
```
