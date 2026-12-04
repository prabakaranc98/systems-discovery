# E013: Can meta-search improve the setup when the selection systems have headroom?

**Status:** done · **Date:** 2026-12-04 · **Run:** `configs/metasearch/m002.toml` · **Discovery and analyst:** gpt-6-luna (D-018) · **Budget:** $5 approved by you (about $2.0 expected, $4.35 worst case)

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

M002: 30 studies, **$1.53** ($1.52 discovery, $0.005 analyst). [Report](../results/metasearch/m002/REPORT.md).

| Node | From | Selection: graph AUROC · supported true · refuted false | Front |
|---|---|---|---|
| root (0.4) | seed | 0.74 · 0.39 · 0.86 | yes |
| m001-g2c2 | seed (M001's front) | 0.75 · 0.33 · 0.82 | no (dominated by g1c2) |
| g1c1 | root + "cover distinct, unexamined explanations" | 0.62 · 0.38 · 0.89 | no |
| g1c2 | root + "use check results to revise and re-check the model" | 0.75 · **0.50** · 0.75 | yes |

**Test systems** (lorenz3, EV, climate; 1 replicate, a sanity check): graph AUROC root 0.97, g1c2 0.90; intervals overlap.

**Against the predictions:**

| | Predicted | Result |
|---|---|---|
| Spread | setups differ by more than 0.06 | **yes:** 0.62 to 0.75 (M001: all at 1.00) |
| Trap | at least half the chain4-hidden studies support the spurious u1–u2 edge | **yes, 11 of 12** |
| Improvement | at most 1 of 2 children beats its parent beyond noise | 0 of 2. g1c2 trades: supported claims +0.11, refutations −0.11 |
| Analyst | facts at least 90%; predictions mostly undetermined | facts 16 of 16 (Luna, $0.005); one prediction not scoreable, one with no data |
| Cost | under $2.5 | $1.53 |

## Interpretation

- **Headroom works.** With hidden-variable selection systems, setups differ, and selection has something to choose on.
- **The finding that matters most is the trap.** In 11 of 12 studies the agent declared a direct link that exists only through a hidden variable. On fully observed systems its supported claims are 91–100% true; here, 33–50%. This is the main target of track A: knowing when an unobserved variable could explain a dependence.
- **A Luna analyst matches Sol's fact accuracy at about 1/15 of the cost.**
- **New gap: measures the search cannot score.** The analyst predicted on "causal check" (unavailable when variables are hidden) and "roots per study" (not tracked). Fix: offer the analyst only the measures available on the selection systems, and track tree breadth.
