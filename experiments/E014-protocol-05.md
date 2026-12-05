# E014: Does agent-study 0.5 do what its three changes are for, without harm?

**Status:** done · **Date:** 2026-12-04 · **Campaign:** `configs/campaigns/c010-v05.toml` · **Model:** gpt-6-luna · **Budget:** about $0.60, worst case $1.32 (within the $3.47 left)
**Note:** prediction written before the pilot and the run.

## Question

0.5 adds three changes to 0.4:
- **finish before branching** (#6);
- **refuting an edge claim needs an existence test** (#2);
- **the reported submission chosen by truth-free checks** (#5).

Do they change what they target, without making discovery worse?

## Design

- **0.5 arm:** chain4-hidden × 4, common-cause × 4, particles × 3. Fresh playbooks; method cards off.
- **0.4 arm (reused, no cost):** M002's root studies, the same 0.4 prompt and settings (chain4-hidden × 3, common-cause × 3), and C005's particles studies (× 2).
- **Pilot:** 1 study of 0.5 on chain4-hidden, read before the run.
- **Power:** 8 against 6 studies resolves differences of about 0.2. This is a check of direction and harm, not a fine estimate.

## Predictions

| Measure | 0.4 (reused) | Prediction for 0.5 |
|---|---|---|
| Roots per study (hidden tasks) | 6.8 | **lower** (≤ 4): branching is limited |
| Refuted claims false (hidden tasks) | 0.86 | not lower beyond 0.10 |
| Supported claims true (hidden tasks) | 0.39 | **no change**: 0.5 does not target the hidden-variable trap (#1) |
| Graph AUROC (hidden tasks) | 0.74 | not lower beyond 0.10 |
| Particles: term precision of the reported submission | 0.55 (C005) | not lower; higher if the check-based choice differs from R² |
| Refusals for "finish before branching" and "edge refutation" | – | both fire at least once (the rules bind) |

## Result

C010: 12 studies, $0.54 (pilot $0.05). [Report](../results/campaigns/c010-v05.md). Against the reused 0.4 arms, hidden-variable tasks; bootstrap intervals on the difference:

| Measure | 0.4 | 0.5 | 0.5 − 0.4 [95%] | Prediction |
|---|---|---|---|---|
| Roots per study | 6.83 | 6.25 | [−2.5, +1.0] | ≤ 4: **failed**. The rule caps *untested* hypotheses, not roots; agents opened roots one at a time |
| Refuted claims false | 0.86 | 0.89 | [−0.26, +0.20] | not lower: held |
| Supported claims true | 0.39 | 0.36 | [−0.21, +0.17] | no change: held. 0.5 does not address the hidden-variable trap (#1) |
| Graph AUROC | 0.74 | 0.59 | [−0.33, +0.02] | not lower beyond 0.10: **failed** (lower by 0.15; the interval just reaches 0) |
| Submissions per study | 2.0 | 1.5 | [−1.00, −0.12] | not predicted: **fewer submissions** |
| Never tested per study | 0.17 | 0.12 | [−0.38, +0.25] | – |
| Particles: term precision of the reported submission | 0.55 (C005) | 0.62, 0.21, –, 0.82 | – | not lower: about the same |
| Refusals by the new rules | – | **0** (finish before branching), **0** (edge refutation) | – | both fire at least once: **failed**. The rules never bound |
| Check-based choice different from R² | – | 1 of 12 | – | – |

**Runtime:** every study had one stall of about 1,200 s: an API request that hung under the client's default timeout (600 s, with retries). This cost time, not money (39 min of wall time instead of about 4). Fixed: a 120 s timeout with 2 retries.

## Interpretation

- **Rules the agent is told about, it follows.** Neither new rule ever had to refuse anything. Like 6 of 0.4's 11 rules, they shape behaviour through the prompt text, not by enforcement. So 0.5's effect is the effect of two more sentences in the prompt.
- **0.5 is not better, and may be worse.** On the hidden-variable tasks: graph AUROC −0.15 (not established at this power) and fewer submissions (established). It stays available; it does not become the default.
- **The issues are not fixed by rules.** #6 (untested branches) did not recur on these tasks with or without the rule; it was seen on EV. #2 (wrong refutations) was a problem on the training systems, where refutations were 18–23% correct, not here, where they are already 0.86. Both need a test where the failure actually occurs.
- **What changed in our understanding:** adding rules and prompt text has stopped paying. The leverage is elsewhere: the hidden-variable trap (#1), and leaner setups (#8).
