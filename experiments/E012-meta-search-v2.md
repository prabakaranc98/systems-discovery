# E012: Does the meta-loop behave as specified once its gaps are fixed?

**Status:** done · **Date:** 2026-12-04 · **Run:** `configs/metasearch/m001.toml` (`uv run csd metasearch`) · **Discovery:** gpt-6-luna, protocol 0.4 · **Analyst:** gpt-6-sol
**Note:** predictions drafted by Claude before the run.

## Question

Meta-search v2 fixes the gaps of v1 (see [META-LOOP-SPEC.md](../docs/META-LOOP-SPEC.md)):
- an archive;
- noise-aware Pareto selection on systems the analyst never sees;
- single-change children;
- guards: fact check, length, and "goals, not recipes";
- a test split used once.

Does it then have the properties a meta-loop should have?

## Design

- **Systems:** training particles, grid, biology; selection chain3, fhn2 (new, recall-free); test lorenz3 (new, recall-free), EV, climate.
- **Seeds:** the 0.4 prompt (root), a minimal prompt with method recipes removed, and the v1 meta-loop's gen-1 and gen-3.
- **Search:** 2 generations × 2 single-change children; parents drawn from the noise-aware Pareto front.
- **Test:** the root and the final front, once, on the test systems.

## Predictions (written before the run)

| Property | Prediction |
|---|---|
| P1 nothing is lost | holds by construction: the front never drops a setup that is not dominated beyond noise |
| P2 improvement beyond noise | uncertain: at least one child beats its parent beyond the noise margin on at least one selection measure without losing on another. Expected: no more than one of four children |
| P3 transfer | if a child improves on selection systems, its test-system scores do not fall below the root's beyond the intervals |
| P4 calibration | most predictions come out "undetermined": with 2 replicates the intervals of a difference are about ±0.15 |
| P5 faithful evidence | at least 90% of the numbers the analyst cites appear in its evidence pack |
| P6 parsimony | no accepted child is longer than its parent by more than 15%, by construction |
| P7 no bias drift | no accepted child is more prescriptive than its parent, by construction; at least one child removes prescriptions |
| P8 no leakage | no accepted child names a system's variables or domain |

## Result

M001: 25 min; 80 new studies ($3.85 discovery, $0.14 analyst). [Report](../results/metasearch/m001/REPORT.md).

**The archive (selection systems chain3 and fhn2):**

| Node | From | Selection: graph AUROC · supported true · refuted false · causal | Front |
|---|---|---|---|
| root (0.4) | seed | 1.00 · 1.00 · – · 0.98 | yes |
| minimal (recipes removed) | seed | 1.00 · 1.00 · 0.67 · 0.98 | no (dominated by its child) |
| gen-1 (v1) | seed | 1.00 · 1.00 · – · 0.98 | yes |
| gen-3 (v1) | seed | 1.00 · 0.65 · – · 0.97 | no |
| g1c1, g1c2 | gen-1, one change each | 0.96 · 0.80 · – · 0.49; 1.00 · 0.91 · 0.00 · 0.75 | no |
| g2c1, g2c2 | minimal, one change each | 1.00 · 1.00 · 0.75 · 0.99; 1.00 · 1.00 · **1.00** · 0.98 | g2c2 yes |

**Test systems** (lorenz3, EV, climate; once): graph AUROC root 0.84, gen-1 0.82, g2c2 0.84; intervals overlap.

**Against the predictions:**

| Property | Predicted | Result |
|---|---|---|
| P1 nothing lost | by construction | holds |
| P2 improvement beyond noise | at most 1 of 4 children | 1 of 4: g2c2 over minimal, on refutations only (few claims) |
| P3 transfer | no fall below the root on test | holds, but no gain either |
| P4 calibration | mostly undetermined | 3 undetermined, 1 not scoreable |
| P5 faithful evidence | at least 90% of cited numbers found | 14 of 14 |
| P6 parsimony | by construction | children +1% to +3% words |
| P7 no bias drift | by construction; at least one child removes prescriptions | holds: children 6.6 → 6.5 and 3.9 → 3.8 method terms per 1000 words; the search chose the minimal seed as a parent |
| P8 no leakage | by construction | holds |

## Interpretation

- **The fixed meta-loop behaves as specified,** but it could not improve anything, for a reason the run exposed: **the selection systems had no headroom.** Every seed scored graph AUROC 1.00 and causal checks of about 0.98 on chain3 and fhn2, so selection could only discriminate on refutations, where claims are few.
- **Gap G15 is confirmed:** selection systems must be hard enough that setups differ. That led to tasks as files and to chain4-hidden, a hidden mediator on which Granger scores 0.62.
- **Next:** rerun with chain4-hidden and fhn3-weak as the selection set, and 3 replicates.
