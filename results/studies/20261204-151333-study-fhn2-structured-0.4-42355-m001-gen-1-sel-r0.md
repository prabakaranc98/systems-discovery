# Study: fhn2 · `20261204-151333-study-fhn2-structured-0.4-42355-m001-gen-1-sel-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0243 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1988089, Requested 19737. Please try again in 235ms. Visit

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| agent | no valid submission | – | – |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.312 |
| SINDy (equations, model) | – | 69% / 17% | 0.546 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (3 open, 1 supported), 1 tests, 0 decisions; 97 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training: 3 independent recordings ×3000 samples; validation 2×3000; dt exactly 0.1; variables dimensionless, no missing. Ranges a1/a2 about [-2.06,2.0], b1/b2 about [-0.49,1.61]. Within-run lag-1 state autocorrelations ~0.9995. Consistently a1,a2 correlate positively with next-step changes in b1,b2 | inconclusive |
| H1 | 1 | hypothesis | All four direct conditional effects a1→b1, a1→b2, a2→b1, a2→b2 are positive in the sampled-state derivative, conditional on the other current variables and a full cubic polynomial state basis. · predicts: In pooled within-recording regression of Δb/dt on all monomials of four current states through  | inconclusive |
| H2 | 1 | hypothesis | Under an additive cubic conditional-response model, every a1/a2→b1/b2 direct linear conditional effect is positive after controlling the current values and square/cube terms of all four state variables. · predicts: All four coefficients are positive and the maximum one-sided HAC p-value (Newey–West  | inconclusive |
| H3 | 1 | hypothesis | The matched within-pair conditional effects b1→a1 and b2→a2 are both negative in sampled-state derivatives, controlling all current variables via additive cubic terms. · predicts: In additive-cubic derivative regressions, both matched b coefficients are negative with one-sided lower-tail HAC p<.025  | inconclusive |
| T1 | 1 | test | tests H3 with `test_b_to_a.py`: b1-> a1 coef=-0.9824692708 se=0.02282092459 t=-43.05124742 lower_p=0; run=0 coef=-0.984633982; run=1 coef=-0.952010444; run=2 coef=-1.03012043. b2-> a2 coef=-1.024490121 se=0.02159725816 t=-47.43611957 lower_p=0; run=0 coef=-0.933682759; run=1 coef=-1.046389; run=2 co | supported |
| H4 | 1 | hypothesis | The cross-state conditional effects a2→a1 and a1→a2 are both positive in additive-cubic derivative equations, controlling all current state values and their marginal squares/cubes. · predicts: Each cross linear coefficient has a one-sided Newey–West HAC p<.025 in pooled training data; signs reproduc | inconclusive |

Sessions: [s01](20261204-151333-study-fhn2-structured-0.4-42355-m001-gen-1-sel-r0/s01.md)

## The agent's notes at the end

```
# Notes
```
