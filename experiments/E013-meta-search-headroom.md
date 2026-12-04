# E013: Can meta-search improve the setup when the selection systems have headroom?

**Status:** running · **Date:** 2026-12-04 · **Run:** `configs/metasearch/m002.toml` · **Discovery and analyst:** gpt-6-luna (D-018) · **Budget:** $5 approved by you (about $2.0 expected, $4.35 worst case)

**Note on process.** This card was written after the run started and before any result existed. A command meant only to print the cost estimate launched the search. The pilot was skipped; the free mechanics check had passed on both task files. Logged here as a deviation from [PROCESS.md](../docs/PROCESS.md).

## Question

M001 behaved as specified but could not improve, because its selection systems sat at the ceiling. With selection systems that have headroom, does one generation of single-change children beat its parents beyond noise?

## Design

- **Selection:** chain4-hidden (a hidden mediator; Granger 0.62) and common-cause (a hidden common driver; Granger 0.80). Both are task files; neither had been run by an agent before.
- **Seeds:** the root (0.4) and M001's front member m001-g2c2.
- **Search:** 1 generation × 2 single-change children, Luna analyst.
- **Replicates:** 3 on the selection systems, which resolves about 0.18. On the test systems (lorenz3, EV, climate): 1, a sanity check only.

## Predictions (written before any result)

| | Prediction |
|---|---|
| Spread | On the selection systems, graph AUROC differs between setups by more than the noise margin (0.06). Unlike M001, selection has something to work with |
| Trap | On chain4-hidden, at least half the studies report the spurious u1–u2 edge with a supported claim. The hidden mediator fools the agent as it fools Granger |
| Improvement | At most 1 of 2 children beats its parent beyond noise. With 6 studies per arm, only differences of about 0.18 or more are detectable |
| Analyst | A Luna analyst's cited facts check out at 90% or more (Sol's: 100%); its predictions mostly come out "undetermined" |
| Cost | Under $2.5 |

## Result

_To fill from `results/metasearch/m002/REPORT.md`._
