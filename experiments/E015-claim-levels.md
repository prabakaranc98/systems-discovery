# E015: Does separating predictive from direct claims stop the hidden-variable trap?

**Status:** planned · **Date:** 2026-12-05 · **Campaign:** `configs/campaigns/c011-direct.toml` · **Model:** gpt-6-luna · **Budget:** about $0.64, worst case $1.44 (within the $2.88 left)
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

_To fill._
