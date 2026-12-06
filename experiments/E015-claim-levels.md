# E015: Does separating predictive from direct claims stop the hidden-variable trap?

**Status:** done · **Date:** 2026-12-05 · **Campaign:** `configs/campaigns/c011-direct.toml` · **Model:** gpt-6-luna · **Budget:** about $0.64, worst case $1.44 (within the $2.88 left)
**Note:** prediction written before the pilot and the run.

## Question

The agent supports spurious links through hidden variables (31 of 33 studies) while writing that an unobserved cause could explain them (#1). It records *predictive* support as an edge. If the setup separates predictive from direct claims, does the trap shrink?

## Change (one, at the level of goals; no method named)

`prompts/study_structured_0.4_direct.md` is the 0.4 prompt with three sentences changed:
- the two claims are defined;
- the graph is about direct edges, ranked above predictive links an unobserved cause could explain;
- a direct claim is supported only if its test addresses unobserved common causes.

Method terms per 1000 words: unchanged.

## Design

- **New arm:** chain4-hidden × 4, common-cause × 4, particles × 4 (no harm on a fully observed system). About $0.64, worst case $1.44.
- **0.4 arm (reused):** M002 root (chain4-hidden × 3, common-cause × 3), C005 particles × 2.
- Fresh playbooks, method cards off, Luna. A pilot first.
- **Guard against Goodhart:** the main measure is the submitted graph, not the verdict labels. Relabelling claims as predictive cannot improve it alone.

## Predictions

| Measure (hidden-variable tasks unless stated) | 0.4 | Prediction |
|---|---|---|
| Graph AUROC | 0.74 | **higher**, beyond 0.06 |
| Studies whose graph ranks the spurious pair above every true edge | 4 of 6 | fewer than half |
| Studies with a *supported* claim of the spurious edge | 5 of 6 (M002 root) | fewer than half |
| Supported claims true | 0.39 | higher |
| Particles graph AUROC | 1.00 | not lower |

**Refuted if** graph AUROC does not rise beyond noise, even if the supported-claim labels change.

## Result

C011: 12 studies, $0.63, 6.6 min (the API timeout fix holds). Pilot: one correct run ($0.06), plus one that ran the standard prompt by mistake (no `--prompt` option yet; it counts as an extra 0.4 replicate). [Report](../results/campaigns/c011-direct.md).

| Measure (hidden-variable tasks) | 0.4 | Claim levels | Difference [95%] | Prediction |
|---|---|---|---|---|
| Graph AUROC | 0.74 | **0.83** | +0.09 [−0.01, +0.19] | higher by more than 0.06: point estimate yes, **not established** |
| Graph ranks the spurious pair above every true edge | 4 of 6 | 4 of 8 | – | fewer than half: **not met** (exactly half) |
| A supported claim of the spurious edge | 5 of 6 | 6 of 8 | – | fewer than half: **failed** |
| Supported claims true | 0.39 | 0.50 | +0.11 [−0.04, +0.28] | higher: point estimate yes, not established |
| Refuted claims false | 0.86 | 0.86 | – | – |
| Particles graph AUROC | 1.00 | 0.96 | – | not lower: slightly lower |

**Labels:** 42 hypotheses were labelled "predictive" in the new arm.

## Interpretation

- **The agent took up the vocabulary, not the problem.** It labels claims "predictive only", and its graphs and supported claims improve somewhat (+0.09 AUROC, +0.11 supported true; neither established). But 6 of 8 studies still support the spurious edge.
- **Defining the claim level is not enough without a way to test it.** The agent says a hidden cause could explain the link and has no procedure to find out. The guard against Goodhart (score the graph, not the labels) was needed: the labels moved more than the graph did.
- **What changed in our understanding:** the hidden-variable trap is not a prompt problem. Tier 2 needs either more capacity (a stronger model, more turns), or an agent that works out its own test for unobserved causes, which a method recipe would short-circuit (D-017). Before choosing, measure what a method built for latent confounders achieves on these data (#21, LPCMCI), after reading it (#15).
