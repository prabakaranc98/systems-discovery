# E009: Is the rigor–reach trade-off a limit of the model?

**Status:** done (1 Sol replicate) · **Date:** 2026-12-04 · **Campaign:** `configs/campaigns/c004-sol.toml` · **Harness:** agent-study 0.3.2, fresh playbooks · **Model:** gpt-6-sol against gpt-6-luna (C003)
**Note:** question, hypothesis and prediction drafted by Claude before any run.

## Question

Under the same reasoning checks, does a stronger model keep 0.3's reliable claims *and* recover what 0.2 recovers?

## Why it matters

E007 found that the checks made supported claims trustworthy (93% true) but cost reach: sparser graphs, missed nonlinearity, refutations of real edges. If that is a capacity limit, the harness is right and the model is the bottleneck. If a stronger model makes the same inference error (effect size taken for existence), the fix belongs in the method (E008), whatever the model.

## Hypothesis

A stronger model reaches further within the same steps, but makes the same refutation error, because the error is in how criteria are chosen, not in how much the model can do per step.

## Prediction

- **Supports it if:**
  - Sol's graph AUROC under 0.3 is at least Luna 0.2's (C003) on at least 3 of 5 systems, with supported-claim accuracy at least 85%;
  - **and** refuted claims are actually false in under 50% of cases.
- **Refutes it if:** Sol's refutations are right in more than 70% of cases. Then the error is capacity, and E008 matters less.
- **Also recorded:** cost per study; steps used; refusals by reason; whether any episode ends on budget rather than steps.

## Setup

- `uv run csd campaign --config configs/campaigns/c004-sol.toml` (5 studies, 1 replicate, $1.80 cap each, $9.00 in total). The cap was raised from $1.50 before the run: Luna's traced climate study would cost $1.15 in Sol tokens, before any extra reasoning. A ledger (`configs/budgets.toml`) refuses any Sol work that could take the total past $10.
- Luna comparison: the structured rows of C003 (2 replicates). One Sol replicate is a first look.
- Two replicates would cost about $10 and need `MAX_USD_PER_CAMPAIGN` raised.

## Result

C004: 5 studies, $4.27, 3.1 min. Every episode ended on the 20-step limit, not the budget. Comparison: C003 (Luna, 2 replicates per arm). [Report](../results/campaigns/c004-sol.md); [what it found](../results/solutions/c004-sol.md).

| System | Graph AUROC: Sol 0.3 / Luna 0.3 / Luna 0.2 | Terms P / R: Sol 0.3 / Luna 0.3 / Luna 0.2 | Causal check: Sol 0.3 / Luna 0.3 / Luna 0.2 |
|---|---|---|---|
| Particles | 1.00 / 0.89 / 1.00 | 0.73 / 1.00 · 0.47 / 0.77 · 0.82 / 1.00 | 0.84 / one diverges / 0.88 |
| Grid | **0.99** / 0.84 / 0.98 | **1.00 / 1.00** · 0.31 / 0.60 · 0.97 / 0.97 | 1.00 / 0.99 / 1.00 |
| EV | 0.88 / 0.56 / 0.94 | – | – |
| Biology | 0.53 / 0.52 / 0.51 | – | knockouts 0.00 / 0.00 / 0.14 |
| Climate | 0.92 / 0.67 / 0.97 | – | Niño lead-6 0.54 / 0.53 / 0.22; held-out R² **0.287** (VAR(1) 0.212) |

**Self-verification, Sol 0.3:** supported claims 60 of 60 true; refuted claims false 6 of 13 (46%).

**Against the prediction:**
- **Supported, narrowly.** Sol under 0.3 matched or beat Luna 0.2's graph on 3 of 5 systems, one of them biology at chance for all three.
- Supported claims 100% true.
- Refutations still wrong more often than right, at 46% (under 50%).

## Interpretation

- **Capacity buys back most of the reach the checks cost.** Sol recovers the grid's equations exactly and gives the best climate model so far, without loosening 0.3's checks.
- **The refutation error remains, at a lower rate,** so it lives in the method, not only in the model.
- **Biology fails for both models.** The data cannot identify the network, and validation R² rewards curve fits: Sol's model is per-gene relaxation plus thresholds, with no cross-gene structure.
- Sol costs about 16 times more per study.
