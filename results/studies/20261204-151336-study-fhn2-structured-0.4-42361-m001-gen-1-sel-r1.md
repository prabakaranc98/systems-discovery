# Study: fhn2 · `20261204-151336-study-fhn2-structured-0.4-42361-m001-gen-1-sel-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0204 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1983529, Requested 17166. Please try again in 21ms. Visit 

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

1 observations, 3 hypotheses (1 open, 2 supported), 2 tests, 0 decisions; 95 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Initial data report reproduced: train 3 recordings × 3000 and validation 2 × 3000, all values present; dimensionless at dt=.1. Variables range roughly a1,a2 [-2.06,2.02], b1,b2 [-.49,1.61]. Lag-1 autocorrelation is ~.9995-.9996. Lagged correlations are very high among same-type a1/a2 (~.98) and b1/b | inconclusive |
| H1 | 1 | hypothesis | In the sampled dynamical law, each of the six cross-variable additive effects is nonzero when conditioning on all four current states and a target-specific cubic self term: b1→a1, a2→a1, a1→b1, a1→a2, b2→a2, and a2→b2. This asserts every listed edge under this specific conditional-linear/cubic model | inconclusive |
| T1 | 1 | test | tests H1 with `test_H1.py`: Validation confirmation coefficients (HAC SE): b1→a1 -0.97351 (0.01676), a2→a1 0.29357 (0.00915), a1→b1 0.09016 (0.01002), a1→a2 0.30334 (0.00762), b2→a2 -0.99037 (0.01756), a2→b2 0.08943 (0.00821); max two-sided HAC p=2.97173575571e-19. | supported |
| H2 | 1 | hypothesis | The six remaining cross-variable linear conditional effects are all practically small in the measured state range, with absolute derivative coefficient <0.06 after conditioning on every current state and the target's cubic self term: b2→a1, a2→b1, b2→b1, b1→a2, a1→b2, and b1→b2. This is an equivalen | inconclusive |
| H3 | 1 | hypothesis | Each variable has a nonzero additive self-state effect on its instantaneous derivative, conditional on the other three current variables and its own cubic term: a1→a1, b1→b1, a2→a2, b2→b2. All four are asserted, not an at-least-one group. · predicts: All four preselected self-linear coefficients in  | inconclusive |
| T2 | 1 | test | tests H3 with `test_H3.py`: Printed validation coefficients: a1->a1 coef=0.70894571, HAC_SE=0.01101373, t=64.36928, p=0; b1->b1 coef=-0.04932314, HAC_SE=0.01820729, t=-2.70898, p=0.00676828252; a2->a2 coef=0.69579155, HAC_SE=0.00806909, t=86.22929, p=0; b2->b2 coef=-0.05664027, HAC_SE=0.01866386, t= | supported |

Sessions: [s01](20261204-151336-study-fhn2-structured-0.4-42361-m001-gen-1-sel-r1/s01.md)

## The agent's notes at the end

```
# Notes
```
