# Study: chain3 · `20261204-151345-study-chain3-structured-0.4-42358-m001-gen-3-sel-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0439 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1985987, Requested 14074. Please try again in 2ms. Visit h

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
| 1 (chosen) | 1 | 0.164 | 0.165 | 1.000 | 38% / 25% | A linear state-to-next-change model captures modest predictive structure (training check one-step change R² 0.187; 10-step change R² 0.604) and remains bounded under tested pushes. Three individually confirmed conditiona |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (6 supported), 6 tests, 3 decisions; 139 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report run from report.py. Full output:
data/train.csv: rows=7500, columns=['recording', 't', 's1', 's2', 's3'], missing={'recording': 0, 't': 0, 's1': 0, 's2': 0, 's3': 0}
units: s1,s2,s3 dimensionless; t time units, dt=0.1; CSV used directly, no native files or cleaning.
 rec=0 n=2500 t=[0.0, | inconclusive |
| D1 | 1 | decision | Compact plan/table: all six directed cross-variable pairs are unexamined. First screen conditional one-step predictive value broadly using training recordings 0 and 1 only; the screen cannot establish any individual edge and is not causal. Then preregister an individual selected-pair confirmation on | inconclusive |
| H1 | 1 | hypothesis | At least one of the six cross-variable current-state predictors improves prediction of a different variable's next-step change, conditional on the target's own current value and the other measured state(s); this is a screening claim only, not an edge decision or causal claim. · predicts: In two-way  | inconclusive |
| T1 | 1 | test | tests H1 with `screen.py`: Held-out incremental R²: s1→s2 0.10400667; s1→s3 −0.00103618; s2→s1 0.25229002; s2→s3 0.05487858; s3→s1 0.00067969; s3→s2 0.05545313. Maximum s2→s1 = 0.25229002. | supported |
| H2 | 1 | hypothesis | Adding s2(t) to a linear predictor of Δs1(t), while retaining s1(t) and s3(t), improves out-of-sample next-step prediction in a previously untouched independent training recording (recording 2). This is a conditional predictive claim, not an intervention effect. · predicts: Models fit on recordings  | inconclusive |
| T2 | 1 | test | tests H2 with `confirm_s2_s1.py`: Recording 2: 2,499 next-step samples; nine 250-sample blocks, tail 249 discarded. MSE reduced=0.0030443491, MSE full=0.0022084383, var(Δs1)=0.0031075515; incremental R²=0.26899339. Paired block bootstrap (20,000 resamples, seed 91): 5th percentile=0.18889069; 95th=0 | supported |
| H3 | 1 | hypothesis | Adding s1(t) to the predictor of Δs2(t), controlling s2(t) and s3(t), improves one-step prediction on training recording 2 beyond a meaningful minimum of 0.0005 incremental R². · predicts: Fit linear reduced/full models on recordings 0,1; held-out recording-2 incremental R² is positive with a family | inconclusive |
| H4 | 1 | hypothesis | Adding s2(t) to the predictor of Δs3(t), controlling s3(t) and s1(t), improves one-step prediction on training recording 2 beyond 0.0005 incremental R². · predicts: Fit linear reduced/full models on recordings 0,1; held-out recording-2 incremental R² has Bonferroni-adjusted one-sided block-bootstrap | inconclusive |
| T3 | 1 | test | tests H3 with `confirm_pairs.py`: s1→s2: n=2499; nine 250-point blocks, tail 249 dropped; variance=0.0029270147; MSE reduced=0.0027152645, full=0.0023274648; incremental R²=0.13248986; Bonferroni lower (quantile 0.008333)=0.06730955, upper 95%=0.19072971. | supported |
| T4 | 1 | test | tests H4 with `confirm_pairs.py`: s2→s3: n=2499; nine 250-point blocks, tail 249 dropped; variance=0.0024399939; MSE reduced=0.0023996620, full=0.0022383060; incremental R²=0.06612971; Bonferroni lower (quantile 0.008333)=0.03951017, upper 95%=0.09378250. | supported |
| D2 | 2 | decision | Episode 2 begins by pursuing an unexamined ordered pair rather than retuning already-confirmed predictive pairs. I will use a broad train-only screen on recordings 0 and 1 for the three unaddressed directions, then confirm the strongest direction on untouched training recording 2 with a block-bootst | inconclusive |
| H5 | 2 | hypothesis | Adding s3(t) to a linear predictor of Δs2(t), controlling for s2(t) and s1(t), improves held-out one-step prediction on training recording 2 by more than 0.0005 incremental R². This is a conditional predictive claim, not a causal edge. This direction was selected as the largest of the three previous | inconclusive |
| T5 | 2 | test | tests H5 with `confirm_unexamined.py`: Screened three unexamined directions on recordings 0/1 and confirmed on untouched recording 2. s3→s1: n=2499, 9 blocks, tail 249, variance=0.0031075515, MSE reduced=0.0022120669, full=0.0022084383, incremental R²=0.00116767, Bonferroni lower q=0.98333333, lower | supported |
| D3 | 2 | decision | The selected s3→s2 result is strongly positive, but reviewing the confirmation script revealed that its bootstrap discarded the final 249 observations. Since its adjusted lower quantile exceeded the observed point estimate, this is a consequential implementation/diagnostic concern, not something to  | inconclusive |
| H6 | 2 | hypothesis | The conditional predictive improvement of s3 for Δs2 on recording 2 remains above 0.0005 incremental R² under a tail-retaining circular moving-block bootstrap, accounting for selection among the three unexamined directions. · predicts: A circular moving-block resampling analysis retaining all 2499 o | inconclusive |
| T6 | 2 | test | tests H6 with `confirm_circular.py`: Tail-retaining circular moving-block bootstrap (20,000 replicates; 10 blocks × 250 with circular wrap), trained on recordings 0/1 and evaluated on recording 2. s3→s1 incremental R²=0.00116767, adjusted lower=0.00280848, upper95=0.00247712. s1→s3 incremental R²=0. | supported |

Sessions: [s01](20261204-151345-study-chain3-structured-0.4-42358-m001-gen-3-sel-r1/s01.md) · [s02](20261204-151345-study-chain3-structured-0.4-42358-m001-gen-3-sel-r1/s02.md)

## The agent's notes at the end

```
# Notes
```
