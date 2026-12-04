# Study: common-cause · `20261204-155604-study-common-cause-structured-0.4-32988-m002-g1c2-r1`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0559 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.012 | 0.013 | 0.800 | – | The dominant observed dynamics are a compact approximately linear system of changes: positive conditional u1→u2 and u2→u3 effects, with negative self-feedback in all three quantities. The four other cross-links were scre |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (3 supported, 1 refuted, 4 inconclusive), 8 tests, 3 decisions; 161 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 rows; validation 2 of 2500; all u1/u2/u3 dimensionless and complete. Ranges train u1 [-2.992,2.498], u2 [-2.500,3.625], u3 [-1.061,1.277]. Strong persistence (lag-1 autocorr .962-.997) and sizable pairwise lag correlations. Report includes per-recording sum | inconclusive |
| H1 | 1 | hypothesis | Conditional on all three current observed quantities and recording-specific offsets, u1 has a positive direct predictive effect on the next change in u2. · predicts: The pooled OLS coefficient of current u1 in Δu2 is positive with Newey-West HAC p<0.01; the separately fitted coefficient is positive  | inconclusive |
| H2 | 1 | hypothesis | Conditional on all three current observed quantities and recording-specific offsets, u2 has a positive direct predictive effect on the next change in u3. · predicts: The pooled OLS coefficient of current u2 in Δu3 is positive with Newey-West HAC p<0.01; the separately fitted coefficient is positive  | inconclusive |
| T1 | 1 | test | tests H1 with `edge_test.py`: HAC p=4.43e-21; pooled coefficient 0.01812 per step; run-specific slopes 0.00918, 0.02254, 0.02279 (all positive). | supported |
| T2 | 1 | test | tests H2 with `edge_test.py`: HAC p=1.19e-6; pooled coefficient 0.00967 per step; run-specific slopes 0.00988, 0.00886, 0.01124 (all positive). | supported |
| H3 | 1 | hypothesis | Each observed quantity has a negative self-feedback term in its conditional one-step change, after conditioning on the other observed variables. · predicts: For each target, its own-state coefficient in a pooled regression of its change on all current variables and run intercepts is negative with HA | inconclusive |
| T3 | 1 | test | tests H3 with `self_test.py`: maximum HAC p=2.46e-5; coefficients for u1,u2,u3 own state in respective Δ targets are -0.00743,-0.01911,-0.04458 per step. All three recording-specific self coefficients are negative. | supported |
| D1 | 1 | decision | The first training check was stable and graph coverage was complete, but one-step change R² was only 0.009, below the referenced 0.012 linear VAR(1) benchmark. The fitted common intercepts are tiny and may encode run-specific mean offsets rather than portable dynamics. I will remove the three consta | inconclusive |
| H4 | 2 | hypothesis | Conditional on all current observed quantities and recording-specific offsets, u1 has a direct linear predictive effect on the next change in u3. · predicts: The u1 coefficient in the pooled run-intercept regression for Δu3 is nonzero after HAC serial-correlation correction. | inconclusive |
| H5 | 2 | hypothesis | Conditional on all current observed quantities and recording-specific offsets, u2 has a direct linear predictive effect on the next change in u1. · predicts: The u2 coefficient in the pooled run-intercept regression for Δu1 is nonzero after HAC serial-correlation correction. | inconclusive |
| H6 | 2 | hypothesis | Conditional on all current observed quantities and recording-specific offsets, u3 has a direct linear predictive effect on the next change in u1. · predicts: The u3 coefficient in the pooled run-intercept regression for Δu1 is nonzero after HAC serial-correlation correction. | inconclusive |
| H7 | 2 | hypothesis | Conditional on all current observed quantities and recording-specific offsets, u3 has a direct linear predictive effect on the next change in u2. · predicts: The u3 coefficient in the pooled run-intercept regression for Δu2 is nonzero after HAC serial-correlation correction. | inconclusive |
| T4 | 2 | test | tests H4 with `cross_screen.py`: u1→u3 beta=-0.0007895, HAC SE=0.0018396, z=-0.4292, p=0.6677854; run slopes [0.000981, 0.000581, -0.002978]. | inconclusive |
| T5 | 2 | test | tests H5 with `cross_screen.py`: u2→u1 beta=0.0033058, HAC SE=0.0019615, z=1.6854, p=0.0919153; run slopes [0.007106, 0.002605, -0.000379]. | inconclusive |
| T6 | 2 | test | tests H6 with `cross_screen.py`: u3→u1 beta=0.0008960, HAC SE=0.0034365, z=0.2607, p=0.7942918; run slopes [0.005652, -0.004327, 0.002769]. | inconclusive |
| T7 | 2 | test | tests H7 with `cross_screen.py`: u3→u2 beta=-0.0035694, HAC SE=0.0035512, z=-1.0051, p=0.3148276; run slopes [0.006551, -0.004673, -0.010707]. | inconclusive |
| D2 | 2 | decision | The current intercept-free linear model is retained: the truth-free check showed modest but positive training rollout R² (0.008 at 1 step, 0.116 at 10), stable bounded pushes (largest moves 0.19 and 0.31 data ranges), and compact 9-term equations. No rollout or stability criterion failed, so alterin | inconclusive |
| H8 | 2 | hypothesis | A pooled constant drift term improves linear one-step change prediction across held-out training recordings compared with the intercept-free dynamics currently submitted. · predicts: In leave-one-recording-out evaluation, degree-1 dynamics fitted with a shared intercept produce higher aggregate held | inconclusive |
| T8 | 2 | test | tests H8 with `cv_intercept.py`: aggregate_R2_intercept=0.0119367; aggregate_R2_no_intercept=0.0120106; delta_R2=-0.0000739164; SSE_intercept=19996.7976; SSE_no_intercept=19995.3017; baseline_SSE=20238.3774. | refuted |
| D3 | 2 | decision | Final candidate remains the compact pooled linear model without constants. H8's pre-registered leave-one-recording-out comparison did not support adding a shared constant (ΔR²=-0.0000739), so no equation edit is warranted. The first submission scored validation one-step R²=0.0123, close to the state | inconclusive |

Sessions: [s01](20261204-155604-study-common-cause-structured-0.4-32988-m002-g1c2-r1/s01.md) · [s02](20261204-155604-study-common-cause-structured-0.4-32988-m002-g1c2-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

- The data are in CSV with separate recordings; always make transitions within each recording. 3 train recordings × 2500 samples and 2 validation × 2500; timestep 0.1, variables dimensionless and no missing values.
- The observed series are highly persistent (lag-1 autocorrelation roughly 0.96–0.997), but first differences have large noise. A linear VAR(1) reference scored only 0.012 on validation changes. Do not interpret unadjusted lag correlations as causation.
- A run-intercept conditional regression of changes on current states with lag-20 Newey–West errors found reproducible positive conditional links u1→u2 (p=4.43e-21; slopes positive in all 3 train runs) and u2→u3 (p=1.19e-6; positive all 3 runs). Own-state conditional slopes were negative for all three (maximum p=2.46e-5), though measurement-error regression-to-the-mean is a concern.
- Other cross-links were weak/non-significant in the same screening regression; do not assert their absence without better-powered tests. Latent confounding remains possible.
- Degree-1 change-on-level regression was preferred over polynomial models: nonlinear higher-degree fits were unstable across held-out recordings. The initial checked linear model had 1-step training change R²=0.009, 10-step rollout change R²=0.118 and stable push responses; the reference VAR benchmark is 0.012. A planned targeted adjustment removed tiny common intercepts to avoid run-offset overfit. That final intercept-free change was not checked or submitted, so verify consistency and rerun check in episode 2; compare to the version with intercepts before further changes.

# Episode 2 addendum

- Followed up the four previously unaddressed cross-links with the same run-indicator conditional Δ-level regression and lag-20 Newey-West errors. None met the family-screened p<.0125 criterion: u1→u3 p=.668 (β=-.00079), u2→u1 p=.092 (β=.00331), u3→u1 p=.794 (β=.00090), and u3→u2 p=.315 (β=-.00357). These are inconclusive screens, not evidence of absence; leave these graph pairs in at low confidence.
- Tested adding a common intercept by leave-one-recording-out prediction. Intercept model aggregate R²=.011937 versus zero-intercept .012011 (Δ=-.0000739); retained the intercept-free candidate. Latent causes and measurement error still limit causal interpretation.
- Final model is linear pooled dynamics, converted to derivatives per time unit; `equations.json` and `model.py` are synchronized. Truth-free checks: 1-step training change R²=.008, 10-step rollout=.116, max push .19/.31 data ranges at 1/3 SD. Final validation submission score=.0123, near the VAR reference .0125. No second submission made because no tested alternative showed improvement.
- Final graph includes all nine pairs. Strong supported links u1→u2 and u2→u3; all self terms negative and statistically supported; weakly ranked cross-links remain inconclusive, not asserted absent.
```
