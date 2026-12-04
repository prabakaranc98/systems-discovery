# Study: chain3 · `20261204-151344-study-chain3-structured-0.4-42351-m001-gen-1-sel-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0221 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1994009, Requested 17449. Please try again in 344ms. Visit

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| agent | no valid submission | – | – |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.165 |
| SINDy (equations, model) | – | 100% / 14% | 0.168 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (4 supported), 4 tests, 0 decisions; 85 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | FILE data/train.csv rows 7500 recordings 3 variables ['s1', 's2', 's3'] units: dimensionless; dt nominal 0.1
missing {'s1': 0, 's2': 0, 's3': 0} ranges {'s1': (1.06984, 3.76316), 's2': (0.0762755, 2.40953), 's3': (0.658411, 2.68492)}
recording 0 n 2500 t (np.float64(0.0), np.float64(249.9)) lag1 aut | inconclusive |
| H1 | 1 | hypothesis | s1 has a nonzero direct conditional predictive effect on the next-step change in s2, beyond the observed current s2 and s3 state, captured by a quadratic state-response model; this is an observational conditional-effect claim, not intervention proof. · predicts: Adding s1, s1², s1×s2, and s1×s3 term | inconclusive |
| T1 | 1 | test | tests H1 with `test_edges.py`: s1->s2 heldout MSE reduction 0.0013603004153; six-pair Bonferroni one-sided block-bootstrap lower bound 0.000710976363311. (Other pair estimates/lower bounds in script output.) | supported |
| H2 | 1 | hypothesis | s2 has a nonzero conditional predictive effect on the next-step change in s1 beyond current s1 and s3, represented by the source polynomial block; this is not by itself proof of an intervention-level causal arrow. · predicts: The quadratic model's held-out MSE reduction remains positive after family | inconclusive |
| H3 | 1 | hypothesis | s3 has a nonzero conditional predictive effect on the next-step change in s2 beyond current s2 and s1, captured by the source polynomial block. · predicts: A source block including s3 improves held-out next-step change prediction after familywise correction over all six directed pairs. | inconclusive |
| T2 | 1 | test | tests H2 with `test_s2s1.py`: Held-out MSE reduction 0.00147810697362; familywise lower bound 0.00106253424551. | supported |
| T3 | 1 | test | tests H3 with `test_s3s2.py`: Held-out MSE reduction 0.000434326195491; familywise lower bound 0.000276270693965. | supported |
| H4 | 1 | hypothesis | s2 contributes a conditional predictive effect on the next-step change in s3 beyond current s3 and s1, represented by a quadratic source block. · predicts: s2 source terms produce positive holdout MSE reduction after six-pair Bonferroni correction. | inconclusive |
| T4 | 1 | test | tests H4 with `test_s2s3.py`: Held-out MSE reduction 0.00028196609844; familywise lower bound 0.000197508050580. | supported |

Sessions: [s01](20261204-151344-study-chain3-structured-0.4-42351-m001-gen-1-sel-r1/s01.md)

## The agent's notes at the end

```
# Notes
```
