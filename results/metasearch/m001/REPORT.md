# Meta-search m001

Training (the analyst sees them): particles, grid, biology. Selection (only the algorithm sees them): chain3, fhn2. Test (once, at the end): lorenz3, ev, climate. 2 replicates; 2 single-change children per generation; analyst `gpt-6-sol`. Noise margins: graph AUROC ±0.06, supported claims true ±0.05, refuted claims false ±0.1, causal check ±0.1. Wall time 25 min.

## Archive

| node | parent | change | words | method terms /1000 | front | selection: graph AUROC | selection: supported claims true | selection: refuted claims false | selection: causal check | predicted | outcome | $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| root | – | root | 840 | 7.1 | **yes** | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | – [–, –] | 0.98 [0.95, 1.00] | –  | – | 1.04 |
| minimal | – | root | 777 | 3.9 | no | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.67 [0.00, 1.00] | 0.98 [0.98, 0.99] | –  | – | 0.41 |
| gen-1 | – | root | 1061 | 6.6 | **yes** | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | – [–, –] | 0.98 [0.98, 0.98] | –  | – | 1.06 |
| gen-3 | – | root | 880 | 10.2 | no | 1.00 [1.00, 1.00] | 0.65 [0.40, 1.00] | – [–, –] | 0.97 [0.95, 0.98] | –  | – | 0.76 |
| g1c1 | gen-1 | Replace the single sentence about group results with an explicit boundary on when an indiv | 1081 | 6.5 | no | 0.96 [0.88, 1.00] | 0.80 [0.65, 1.00] | – [–, –] | 0.49 [-0.50, 0.98] | supported claims true up | undetermined [-0.47, +0.14] | 0.57 |
| g1c2 | gen-1 | Replace the deficiency-handling sentence in Decide so failed behavioral checks count again | 1078 | 6.5 | no | 1.00 [1.00, 1.00] | 0.91 [0.75, 1.00] | 0.00 [0.00, 0.00] | 0.75 [0.42, 0.96] | causal check, training up | undetermined [-0.23, +1.02] | 0.54 |
| g2c1 | minimal | Replace the graph-claim sentence in Hypothesize with a boundary between joint results and  | 799 | 3.8 | no | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.75 [0.50, 1.00] | 0.99 [0.98, 0.99] | refuted claims false up | undetermined [-0.33, +0.92] | 0.49 |
| g2c2 | minimal | Replace the first Submit instruction with an instruction to reserve time for a runnable, e | 793 | 3.8 | **yes** | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.98 [0.96, 0.98] | submissions per study up | not scoreable (measure not tracked by the search) | 0.77 |

## Test systems (never used for selection)

| node | graph AUROC | supported claims true | refuted claims false | causal check |
|---|---|---|---|---|
| root | 0.84 [0.72, 0.96] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] |
| gen-1 | 0.82 [0.72, 0.93] | 0.94 [0.84, 1.00] | 0.00 [0.00, 0.00] | 0.83 [0.83, 0.83] |
| g2c2 | 0.84 [0.69, 0.99] | 0.88 [0.84, 1.00] | 0.00 [0.00, 0.00] | 0.95 [0.95, 0.95] |

Property checks against [META-LOOP-SPEC.md](../../../docs/META-LOOP-SPEC.md) are written by hand from these tables.
