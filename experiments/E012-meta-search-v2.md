# E012: Does the meta-loop behave as specified once its gaps are fixed?

**Status:** running · **Date:** 2026-12-04 · **Run:** `configs/metasearch/m001.toml` (`uv run csd metasearch`) · **Discovery:** gpt-6-luna, protocol 0.4 · **Analyst:** gpt-6-sol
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

_To fill from `results/metasearch/m001/REPORT.md`._
