# E003: Does an agent with tools discover better than a program editor without them?

**Status:** done · **Date:** 2026-12-04 · **Harness:** agent-bash 0.3 · **Config:** `configs/tier0-hard.toml`
**Note:** hypothesis and prediction drafted by Claude and not rewritten by you before the run.

## Question

Given a shell in the sandbox, its own notes and a meter (FreeHand-style), does the agent find better causal discovery programs than the program-edit harness under the same gate?

## Hypothesis (written before the run)

With bash, the agent can analyze the search data and pre-test ideas on systems it simulates itself, with known truth. So its proposals pass the validation gate more often, and its best program gains more over the seed on held-out systems than E002's.

## Prediction

- Supports it if: the agent's acceptance rate is higher than E002's, and its mean held-out gain over the seed is larger by more than 0.01.
- Refutes it if: both are lower than E002's.
- Also recorded: prediction accuracy of its stated hypotheses, and cost per accepted program.

## Setup

- 2 runs: `uv run csd agent --config configs/tier0-hard.toml --exp E003 --episodes 4 --budget 0.40`
- 4 episodes × 2 submissions = up to 8 proposals per run, against E002's 12 proposals per run. The agent's cost per proposal is higher, so cost per accepted program is reported.

## Intermediate results (from the traces and session transcripts)

Runs: `20261204-110620-tier0-hard-agent` (run 1) and `20261204-110933-tier0-hard-agent` (run 2). Traces with the session transcripts: [run 1](../results/traces/20261204-110620-tier0-hard-agent.md), [run 2](../results/traces/20261204-110933-tier0-hard-agent.md).

- **Run 1: 0 of 8 accepted.** The proposals were small changes: a two-step path discount, and penalties on same-step residual correlation. Search gains were 0.000 to −0.005. The one with a search gain (+0.0003) was rejected on validation (−0.012), which is the gate working. Its notes ended with "keep modifications conservative", and its sessions stayed short (5–7 steps of 16).
- **Run 2: 1 of 7 accepted, on the first proposal.**
  - **The change:** score = max(0, GC(i→j) − 0.5·GC(j→i)), a **reverse-direction penalty**. Search 0.848 → 0.880; validation gain +0.045.
  - **Five later proposals** varied it; none passed the screen. A two-step path penalty helped chain traps but hurt mediation. Same-step residual correlation gave front-door +0.014 and nothing elsewhere. A weaker penalty (0.25) hurt chain. Lag-1-only scoring hurt fork.
  - **Notes as memory.** Each of these lessons was written to `notes.md` with numbers, and the agent cited them in later episodes ("the 0.5 coefficient is preferable; don't repeat generic weaker reverse subtraction").
- **The same idea was found twice.** E001's first gain (#1, a program-edit run without tools) was also a reverse-direction penalty, and it was E001's held-out peak. Two runs from different harnesses converged on it.
- **Predictions came true** 5 of 27 times in run 1 (19%) and 13 of 27 in run 2 (48%).
- **Cost:** $0.0285 per run, under a tenth of the $0.40 budget.

## Result

| | run 1 | run 2 |
|---|---|---|
| Accepted / proposed | 0 / 8 | 1 / 7 |
| Held-out AUROC, seed → best | 0.839 → 0.839 (best = seed) | 0.839 → **0.867** |
| Best − seed, paired [95%] | 0 | **+0.028 [+0.004, +0.052]: SUPPORTED** |
| Best − tuned baseline (0.849) [95%] | – | +0.018 [−0.012, +0.048]: ties |
| Gap closed on identifiable systems | 0% | 20% |
| Other dimensions, seed → best | – | edge errors 1.21 → 1.00 (better); null intrusion 0.54 → 0.58, lag accuracy 0.93 → 0.91, truth-free check 0.03 → −0.12 (worse) |
| Spent | $0.0285 | $0.0285 |

Assessments: [run 1](../results/assessments/20261204-110620-tier0-hard-agent.md), [run 2](../results/assessments/20261204-110933-tier0-hard-agent.md). Side by side: [COMPARE.md](../results/COMPARE.md).

## Comparison with E002 (the prediction)

| | E002, program-edit 0.2, 3 runs | E003, agent-bash 0.3, 2 runs |
|---|---|---|
| Accepted / proposed | 6 / 36 (17%) | 1 / 15 (7%) |
| Mean best − seed, held-out | +0.016 (range +0.009 … +0.026) | +0.014 (range +0.000 … +0.028) |
| Runs SUPPORTED | 0 / 3 | 1 / 2 |
| Cost per run | $0.020 | $0.029 |

**Against the prediction: refuted, on weak evidence (2 runs).** The agent's acceptance rate was lower, not higher, and its mean gain was not larger by more than 0.01.

## Interpretation

- **Tools did not help this cheap model on this tier.** Its sessions were short (4–11 of 16 steps), it used under a tenth of its budget, and in run 1 it settled on cautious changes that never beat the seed. The one thing the agent did that the program editor cannot: it kept careful notes of what each falsified prediction taught it. Its predictions came true only 19% and 48% of the time.
- **The same idea won again.** Run 2's accepted program is the reverse-direction penalty that E001 and all three E002 runs also found. On this tier the idea, not the harness, decides the result.
- **FreeHand's own caveat may apply.** Minimal harnesses favor frontier models; weaker models do better with structure. gpt-6-luna is a cheap model.
- **Still unknown:** whether a stronger model, more episodes, or a harder tier (where the seed is far from the ceiling) changes the comparison.

## Next

- Repeat E003 with a stronger model as one arm, at equal budget: is the limit the harness or the model?
- Give the agent a small simulator library in its workspace (DESIGN §11, P1), so pre-testing against known truth is one call away.
- Compare on tier 1, where the seed is far from the ceiling and there is more to discover.
