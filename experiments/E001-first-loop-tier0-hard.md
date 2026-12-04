# E001: First loop run on `tier0-hard`

**Status:** done (exploratory) · **Date:** 2026-12-03 · **Runs:** `20261203-175551-tier0-hard` · **Config:** `configs/tier0-hard.toml`
**Trace:** [results/traces/20261203-175551-tier0-hard.md](../results/traces/20261203-175551-tier0-hard.md) · **Assessment:** [results/assessments/20261203-175551-tier0-hard.md](../results/assessments/20261203-175551-tier0-hard.md)

## Question

Does the minimal loop, with gpt-6-luna, improve on its seed (conditional Granger) on the textbook systems of `tier0-hard`, and does any improvement carry over to held-out systems?

## Hypothesis (written before the run)

**None was written down.** This card was written after the run, so treat the run as exploratory: it tested the harness end to end, not a claim.

## Prediction

None recorded.

## Setup

- First loop run. Seed: `programs/granger.py`. 12 episodes, budget $0.25, gpt-6-luna, selection `greedy` 0.7 over the `top_k` 4.
- Search: 6 system types × 8 seeds. Held-out: the same 6 types × 8 other seeds.
- Command: `uv run csd loop --config configs/tier0-hard.toml --episodes 12 --budget 0.25`
- Prompts and replies were **not** recorded; episode recording was added afterwards.

## Intermediate results (from the trace)

- **All 12 programs passed every check**, including column-order invariance and the time-shuffle control.
- **#1, a reverse-direction penalty, was the first gain** (+0.012). It discounts an edge when the reverse direction predicts about as well. On search systems it raised front-door (+0.062) and back-door (+0.042), but it also raised the chain trap rate (0.375 → 0.625).
- **#2, blocked cross-validation instead of in-sample fit, was the worst** (−0.091). The collider trap rate jumped from 0.25 to 0.875.
- **The run branched.** #5 (a relative two-hop "mediation discount", from #1 via #4) reached the held-out peak, 0.859. The final best, #12, comes from another branch from #1: a time-reversal placebo (#9), circular-shift placebos (#10), then contemporaneous third-party series as nuisance variables (#12).
- **#12's gain is all front-door** (+0.047 on search). Its explanation (a mediator "carries an effect within the target time step") does not fit these systems, which have no same-step effects. The evaluator rewarded the edit; the stated reason is not why it worked.

## Result

| Program | Search | Held-out |
|---|---|---|
| Seed, conditional Granger | 0.848 | 0.839 |
| Best by search, #12 | 0.881 | 0.843 |
| Held-out peak on the improvement path, #5 | 0.866 | 0.859 |

**Verdict (assessment): inconclusive.** Paired held-out difference, best − seed: +0.004, 95% interval [−0.033, +0.040] over 48 systems. On identifiable systems the loop closed −4% of the gap the seed closes with long series (T=2000).
**Theory check:** with long series the seed reaches 1.000 on all five identifiable systems, so their gaps at T=150 are finite-sample. On front-door it stays at 0.719: that gap comes from the hidden confounder, as the structure predicts. The best program reaches 0.797 on front-door with long series, beyond the seed's ceiling.

Cost $0.0195 for 12 episodes. Held-out trap rates, seed → #12: chain 0.125 → 0.625, collider 0.50 → 0.75, fork 0.25 → 0.375, front-door 0.875 → 0.875.
Figures: [progress](../results/figures/20261203-175551-tier0-hard-progress.svg) · [graphs along the path](../results/figures/20261203-175551-tier0-hard-graphs.svg) · [by system](../results/figures/20261203-175551-tier0-hard-motifs.svg)

## Interpretation

- **Selecting by search score over-fits within 12 episodes.** Held-out improved for the first two steps (#1, #5) and fell back on the branch the search score preferred. The 48 search systems are too few to choose between programs whose scores differ by about 0.01.
- **The loop recombines known ideas.** Reverse-direction penalties, path discounts and placebo or shift baselines are all known techniques, as AutoDiscoLS also reported.
- **The LLM's explanation is a hypothesis, not evidence.** The evaluator decides; the stated reason can be wrong (#12).
- **No discovery happened on the closable part.** Every closable gap is finite-sample error, and the loop did not reduce it on held-out systems.
- **The one hint is on the part the seed's assumptions cannot reach.** #12 conditions on same-step values of the other series and beats the seed's long-series ceiling on front-door (0.797 vs 0.719). That changes assumptions; it does not estimate better. It is a hypothesis for a later experiment, not a result.
- **Still unknown:** whether any of this exceeds run-to-run noise. One run cannot tell.

## Next

- E002: measure run-to-run variance before comparing anything else.
- Then select the best program on a separate validation split rather than the search score, and show the proposer a budget and episode meter (FreeHand's idea).
