# Study: chain3 · `20261204-152037-study-chain3-structured-0.4-72104-m001-g1c2-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0398 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1990705, Requested 13904. Please try again in 139ms. Visit

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 27% | 0.033 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.165 |
| SINDy (equations, model) | – | 100% / 14% | 0.168 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.050 | 0.033 | 1.000 | 100% / 27% | Observed-state analysis supports at least one nonzero conditional quadratic driver effect among the six possible cross-variable pairs (H1), but the group test does not settle which individual edge exists. Individual dire |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (1 open, 2 supported, 1 inconclusive), 3 tests, 2 decisions; 147 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Observed train and validation CSVs (columns recording,t,s1,s2,s3; dimensionless, sampled every 0.1 as given). Report script computes lengths, ranges, missingness, means/SDs, within-recording autocorrelations at lags 1/2/5/10 and lag-1 cross-correlations. Reproducibility is the exact script output. | inconclusive |
| O2 | 1 | observation | Ran observe.py successfully; output reported 2,500 rows per recording (3 train, 2 validation), no missing values. Training ranges: s1 1.06984–3.76316, s2 0.0762755–2.40953, s3 0.658411–2.68492. Lag-1 autocorrelations are very high (0.983–0.990); lagged correlations reflect strong negative s1/s2 and  | inconclusive |
| D1 | 1 | decision | Coverage ledger for episode 1: three possible directed pairs into each target (six cross-variable pairs), all currently unresolved. The brief lagged correlations are screening only and cannot distinguish direct effects from a shared state history. I will first test a group existence question: whethe | inconclusive |
| H1 | 1 | hypothesis | At least one of the six cross-variable pairs has a direct conditional effect on the target's instantaneous derivative that is nonzero in the specified quadratic state model, conditional on all other measured state coordinates. This group claim is at-least-one, not a claim that each listed pair exist | inconclusive |
| T1 | 1 | test | tests H1 with `test_group.py`: edge Wald chi-square_3 p-values: s2->s1 0 (Wald 3382.6793); s3->s1 0.238075 (5.5189); s1->s2 0 (1644.5340); s3->s2 1.71363e-132 (618.2793); s1->s3 0.501032 (3.3501); s2->s3 1.99914e-147 (687.2595). minimum p=0.0; threshold=0.00833333; maximum Wald=3382.6793; Bonferroni | supported |
| H2 | 1 | hypothesis | A quadratic one-step state model predicts held-out training recordings better than persistence, with mean per-variable held-out R² above 0.15. This is a prediction claim, not an edge-existence claim. · predicts: Leave-one-recording-out mean R² on the next-state change exceeds 0.15 across the three t | inconclusive |
| D2 | 2 | decision | Episode 2 carries forward all six instantaneous cross-variable pairs as individually unresolved: H1 supports only an omnibus claim that at least one quadratic conditional derivative effect exists, while its edge-specific Wald values are screens. Before tuning predictors, follow the episode-1 agenda  | inconclusive |
| H3 | 2 | hypothesis | At least one directed cross-variable prior-increment term has a nonzero conditional association with the target's current increment after controlling the full current state and all prior increments. · predicts: For at least one of six source-target directions, the HAC Wald p-value for its prior-incr | inconclusive |
| T2 | 2 | test | The preregistered six-direction prior-increment test did not cross the familywise threshold; the smallest p-value was 0.06638 (s1 prior increment -> s2 increment), above 0.008333. This does not establish absence of lagged effects. | inconclusive |
| T3 | 2 | test | The preregistered quadratic model's mean per-variable leave-one-recording-out R² was 0.188195, above the registered 0.15 criterion. Linear model mean was 0.179435 and persistence was 0 by definition; quadratic gains are modest, especially for s3. | supported |
| H4 | 2 | hypothesis | At least one of the six cross-variable edges has a nonzero conditional quadratic contribution to a target's centered finite-difference derivative in the validation recordings. · predicts: The smallest of six edge-specific three-degree-of-freedom HAC Wald p-values is below 0.05/6. · refines H1 | inconclusive |

Sessions: [s01](20261204-152037-study-chain3-structured-0.4-72104-m001-g1c2-r1/s01.md) · [s02](20261204-152037-study-chain3-structured-0.4-72104-m001-g1c2-r1/s02.md)

## The agent's notes at the end

```
on 0.983–0.990. Unadjusted lagged correlations are not causal evidence.
- H1/T1 (supported, existence): omnibus group test says **at least one** cross-variable driver has a nonzero conditional quadratic effect on derivative in the observed-state model. Model: centered finite difference, quadratic state terms, all three state coordinates controlled, recording-wise Newey-West HAC lag 20, Bonferroni across six directions. Min p printed as 0 (underflow); threshold .05/6=.008333. This is not an individual-edge conclusion and does not establish intervention causality.
- Individual edge Wald statistics were screenings within H1, not separate error-controlled confirmations: s2->s1 3382.68 (p underflow); s1->s2 1644.53 (p underflow); s2->s3 687.26 (p=2.0e-147); s3->s2 618.28 (p=1.71e-132); s3->s1 5.52 (p=.238); s1->s3 3.35 (p=.501). All six pairs remain individually unresolved; none is a verified absence. Top four are promising candidates, last two low-ranked only.
- H2 was preregistered for LO-recording prediction but **not entered as a test**. `cv_pred.py` exploration yielded quadratic mean held-out train R²=.1882 (linear .1794), but this remains exploratory and is not a supported hypothesis.
- Submitted #1: quadratic next-step model and equations; validation one-step change R²=.0495 versus VAR(1) reference .1639. This is a poor result; do not tune predictors further before testing additional structures/rivals. `check` was not run because the episode step budget expired. Rollout and push stability are entirely unverified.

## Files and scripts
- `observe.py`, `test_group.py`, `cv_pred.py`, `make_files.py` are in workspace. `graph.json` includes every possible cross-variable pair with provisional screening ranks; scores are not confirmed edge probabilities. Submitted equations/model are a quadratic OLS one-step fit, not a verified dynamical law.

## Episode 2 agenda
1. Explicitly retain all six pairs unresolved individually. Start with an unexamined driver class/rival before any predictor tuning: assess lagged conditional effects (e.g. VAR lags beyond current state) versus contemporaneous state effects, using recording-held-out or block-aware inference; alternatively use a nonparametric conditional test with controls. Account for multiple directions and recordings.
2. Confirm candidate direct effects on unused recordings if feasible; separate predictive association from direct conditional effect. Test apparent s1/s3 low rankings rather than calling them absent. Use tests designed to decide individual edges, not a group omnibus.
3. Only then refine equations. Compare simple persistence/VAR and low-order models on held-out recordings; fit dynamics and inspect whether state-space coverage supports the terms.
4. Run `check` before submitting: inspect multi-step rollout, 1/3 SD push stability, term count and graph coverage. Revise if pathological, otherwise report dynamics as unverified. Validation feedback alone cannot distinguish graph/equation correctness.
```
