# Study: chain3 · `20261204-151345-study-chain3-structured-0.4-42352-m001-root-sel-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0389 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1987347, Requested 14939. Please try again in 69ms. Visit 

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 38% / 25% | 0.165 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.165 |
| SINDy (equations, model) | – | 100% / 14% | 0.168 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.164 | 0.165 | 1.000 | 38% / 25% | The system's one-step increments show strong conditional reciprocal coupling between s1 and s2 and between s2 and s3: s2 negatively predicts Δs1, s1 positively predicts Δs2, s3 negatively predicts Δs2, and s2 positively  |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (1 open, 3 supported, 2 refuted, 2 inconclusive), 7 tests, 1 decisions; 140 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train: three independent 2500-row recordings; validation: two 2500-row recordings. Dimensionless s1,s2,s3, dt=0.1, no missing values. Train ranges s1 1.070–3.763, s2 0.0763–2.410, s3 0.658–2.685; validation ranges s1 0.0792–5.033, s2 0.001–3.861, s3 0.001–2.690. Training lag-1 autocorrelations are . | inconclusive |
| H1 | 1 | hypothesis | A model Δs_i = dt*s_i*(r_i + Σ_j A_ij s_j), fit on two recordings, predicts the held-out third recording better than a linear VAR(1) in changes. · predicts: Mean held-out per-variable R² improvement of GLV over linear VAR(1) exceeds 0.02 across leave-one-recording-out folds. | inconclusive |
| T1 | 1 | test | Leave-one-recording-out prediction comparison on train yielded gains 0.00669, 0.00342, 0.01607; mean gain 0.00873. The pre-registered >0.02 criterion failed, so the GLV population-style form was not supported as materially better than VAR(1). | refuted |
| H2 | 1 | hypothesis | A shrinkage-regularized degree-3 polynomial transition model yields mean leave-one-recording-out per-variable R² at least 0.02 higher than linear VAR(1). · predicts: Mean held-out R² gain >0.02, computed with ridge alpha=0.01 on standardized features. | inconclusive |
| T2 | 1 | test | Degree-3 polynomial ridge with standardized features produced mean whole-record holdout gain 0.00707 over linear VAR (per folds 0.00567, 0.00263, 0.01291), below the preregistered 0.02 threshold. | refuted |
| H3 | 1 | hypothesis | In pooled training transitions, the coefficient of s2 in Δs1 regressed on an intercept and current (s1,s2,s3) is negative and nonzero after autocorrelation-robust inference. · predicts: Newey–West two-sided p-value for the s2 coefficient is below 0.01, with a negative coefficient. | inconclusive |
| T3 | 1 | test | Pooled Δs1-on-current-state regression estimates s2 coefficient −0.11325 with HAC SE 0.002531, t=−44.75, two-sided p numerically 0. The criterion p<0.01 and negative sign holds. | supported |
| H4 | 1 | hypothesis | HAC-robust coefficient tests in conditional regressions of Δs2 and Δs3 on current s1,s2,s3 detect the three prespecified directional effects with signs (+,−,+). · predicts: Each of the three signed coefficient tests has two-sided HAC p<0.01. | inconclusive |
| T4 | 1 | test | The three expected effects were s1→Δs2 +0.05061 (p=1.92e−145), s3→Δs2 −0.03782 (p=1.44e−65), and s2→Δs3 +0.04825 (p=4.10e−109); max p=1.44e−65, so criterion holds. | supported |
| H5 | 2 | hypothesis | The four directional effects in H3/H4 are reproducible conditional linear associations, rather than artifacts of the three training recordings. · predicts: When fitting pooled conditional linear increment regressions separately on validation recordings with within-record HAC lag 20, all four signed  | inconclusive |
| H6 | 2 | hypothesis | Both remaining cross-variable ordered pairs are positive conditional increment effects. · predicts: For pooled train conditional linear regressions with within-record HAC lag 20, each prespecified coefficient is positive and its two-sided HAC p-value is below 0.01. | inconclusive |
| T5 | 2 | test | All four prespecified effects replicated in validation with expected signs: s2→s1 −0.08585, s1→s2 +0.04443, s3→s2 −0.02856, s2→s3 +0.02601; maximum HAC p=7.63e−10. | supported |
| T6 | 2 | test | s3→s1 is positive and significant (0.004909, p=0.00444); s1→s3 is tiny (0.001354) and not significant (p=0.374). Thus H6's joint pre-registered criterion fails, but lack of significance does not establish absence of either effect. | inconclusive |
| H7 | 2 | hypothesis | s3 has a positive conditional linear increment effect on s1 beyond s1 and s2. · predicts: In validation, the coefficient of s3 in Δs1 conditional on intercept,s1,s2 is positive and two-sided within-record HAC p<0.01. · refines H6 | inconclusive |
| T7 | 2 | test | Validation coefficient for s3→Δs1 is positive (+0.00498) but not statistically distinguishable from zero by the prespecified HAC criterion (p=0.121); replication is inconclusive. | inconclusive |
| D1 | 2 | decision | Prioritize a robust, interpretable affine transition for the final model: nonlinear GLV and cubic alternatives did not clear the prespecified LOORO gain, and the held-out validation data replicated the four strongest conditional edges. I will run the mandated truth-free stability/rollout check befor | inconclusive |
| H8 | 2 | hypothesis | Current s1 contributes negative conditional linear feedback to its own increment, beyond the effects of s2 and s3. · predicts: The s1 coefficient in the pooled training Δs1 regression is negative and has a two-sided HAC p-value below 0.01. | inconclusive |

Sessions: [s01](20261204-151345-study-chain3-structured-0.4-42352-m001-root-sel-r1/s01.md) · [s02](20261204-151345-study-chain3-structured-0.4-42352-m001-root-sel-r1/s02.md)

## The agent's notes at the end

```
Episode 1 summary (chain3): Data are three train recordings and two validation recordings, each 2500 points; dimensionless positive s1,s2,s3 at dt=0.1, no missing values. Very high lag-1 autocorrelation means raw level correlation is misleading. Whole-record LOORO CV found GLV and cubic polynomial changes models improved over linear VAR by only 0.0087 and 0.0071 mean R² respectively (< preregistered 0.02), so neither was supported as a material predictive gain. Conditional linear increments with HAC lag 20 showed strong effects: s2→Δs1 negative; s1→Δs2 positive; s3→Δs2 negative; s2→Δs3 positive. These are observational and linear, not definitive intervention effects. s3→Δs1 was small positive but statistically detectable (p=.0044); s1→Δs3 and self terms s2,s3 were not individually significant under this screening. Submitted affine one-step model scored validation R² 0.1639, equal to reported VAR reference. No truth-free check was possible before episode submission due to the step limit. Next: use remaining submission if useful; check stability/rollouts first, test derivatives with smoothing and nonlinear terms on whole-run CV, and probe edge stability by recording/subset and HAC bandwidth.
```
