# Study: fhn2 · `20261204-151333-study-fhn2-structured-0.4-42348-m001-gen-3-sel-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0284 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1997185, Requested 23611. Please try again in 624ms. Visit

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

1 observations, 2 hypotheses (2 supported), 2 tests, 1 decisions; 99 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Exact output from report.py:
[train] source=CSV; native-file cleaning=not applicable; columns=['recording', 't', 'a1', 'b1', 'a2', 'b2']; units=dimensionless; declared dt=0.1 time units
rows=9000 recordings=3 missing_by_column={'recording': 0, 't': 0, 'a1': 0, 'b1': 0, 'a2': 0, 'b2': 0}
lengths= {'0 | inconclusive |
| H1 | 1 | hypothesis | At least one cross-unit state variable provides a useful conditional predictive association with a target's one-step derivative beyond the target unit's local cubic/linear state terms; this is a predictive group claim, not causal identification. Candidate pairs are the eight directed cross-unit edge | inconclusive |
| T1 | 1 | test | tests H1 with `group_screen.py`: Local-only pooled heldout SSE=644.6992016887046; with cross-unit linear terms SSE=572.2592912065855; relative reduction=0.11236233935511675. Per-target heldout reduction: a1 rec1 0.2145668765, rec2 0.2375226786; b1 rec1 -0.0062358999, rec2 -0.0004634907; a2 rec1 0.17 | supported |
| H2 | 1 | hypothesis | Both fast cross-unit pairings a2→one-step derivative of a1 and a1→one-step derivative of a2 add predictive value conditional on each target's own cubic and within-unit companion state. These are conditional predictive associations, not identified causal effects. This confirmation follows H1's group  | inconclusive |
| T2 | 1 | test | tests H2 with `pair_confirm.py`: For a2→a1 derivative: coefficient +0.3066663; pooled heldout baseline SSE 175.7415729805238 vs added-pair SSE 135.98540552274787, reduction 0.22621948115931478 (recordings 1 and 2 reductions .2145535988 and .2375232914). For a1→a2 derivative: coefficient +0.2955324;  | supported |
| D1 | 1 | decision | H1's group result localizes the useful cross-unit predictive signal to the fast a variables; the individually tested reciprocal fast pair H2 has strong repeated held-out prediction gains but remains selected observational evidence, not intervention causality. I built a sparse Euler candidate using F | inconclusive |

Sessions: [s01](20261204-151333-study-fhn2-structured-0.4-42348-m001-gen-3-sel-r0/s01.md)

## The agent's notes at the end

```
# Notes
```
