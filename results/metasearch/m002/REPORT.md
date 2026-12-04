# Meta-search m002

Training (the analyst sees them): particles, grid, biology. Selection (only the algorithm sees them): chain4-hidden, common-cause. Test (once, at the end): lorenz3, ev, climate. 3 replicates; 2 single-change children per generation; analyst `gpt-6-luna`. Noise margins: graph AUROC ±0.06, supported claims true ±0.05, refuted claims false ±0.1, causal check ±0.1. Wall time 22 min.

## Archive

| node | parent | change | words | method terms /1000 | front | selection: graph AUROC | selection: supported claims true | selection: refuted claims false | selection: causal check | predicted | outcome | $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| root | – | root | 840 | 7.1 | **yes** | 0.74 [0.66, 0.82] | 0.39 [0.25, 0.50] | 0.86 [0.80, 1.00] | – [–, –] | –  | – | 1.05 |
| m001-g2c2 | – | root | 793 | 3.8 | no | 0.75 [0.62, 0.86] | 0.33 [0.20, 0.46] | 0.82 [0.58, 1.00] | – [–, –] | –  | – | 0.78 |
| g1c1 | root | Replace the brief hypothesis-selection sentence with a compact goal to cover distinct, une | 859 | 7.0 | no | 0.62 [0.43, 0.77] | 0.38 [0.20, 0.52] | 0.89 [0.67, 1.00] | – [–, –] | roots per study up | not scoreable (measure not tracked by the search) | 0.26 |
| g1c2 | root | Replace the instruction to use check before submitting with an instruction to use its resu | 859 | 7.0 | **yes** | 0.75 [0.65, 0.83] | 0.50 [0.43, 0.57] | 0.75 [0.75, 0.75] | – [–, –] | causal check, training up | undetermined (no data) | 0.48 |

## Test systems (never used for selection)

| node | graph AUROC | supported claims true | refuted claims false | causal check |
|---|---|---|---|---|
| root | 0.97 [0.91, 1.00] | 1.00 [1.00, 1.00] | – [–, –] | 0.82 [0.82, 0.82] |
| g1c2 | 0.90 [0.69, 1.00] | 1.00 [1.00, 1.00] | 0.50 [0.00, 1.00] | 1.00 [1.00, 1.00] |

Property checks against [META-LOOP-SPEC.md](../../../docs/META-LOOP-SPEC.md) are written by hand from these tables.
