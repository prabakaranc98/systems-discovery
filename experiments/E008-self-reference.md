# E008: Does a self-referential harness fix what the traces showed?

**Status:** done · **Date:** 2026-12-04 · **Campaigns:** `configs/campaigns/c005-v04-luna.toml`, `configs/campaigns/c006-v04-sol.toml` · **Harness:** agent-study 0.4.0 (`--protocol structured-0.4`) against 0.3.2 (C003, C004) · **Models:** gpt-6-luna, gpt-6-sol
**Note:** question, hypothesis and prediction drafted by Claude before the runs.

## Question

Does agent-study 0.4 fix 0.3's failures without losing its reliable "supported" verdicts? 0.4 feeds the record back to the agent and adds truth-free self-checks and existence tests.

## What the traces showed (C003, C004), and the change for each

| Finding | Evidence | 0.4 change |
|---|---|---|
| Episodes restart instead of building | episode-2 hypotheses refining an episode-1 one: 0.2 per run (Luna 0.3), 0.6 (Sol) | **State brief** at each episode start, rendered from the notebook: the hypothesis tree with criteria, values and verdicts; the submissions; the standing data report |
| The data report is redone each episode | 8 of 10 Luna 0.3 runs, 5 of 5 Sol | The brief says the data report stands |
| Nothing is replicated; untested hypotheses are left open | tested twice: 0 under 0.3 | **Agenda** from the record: never tested; refuted without an existence test; supported but tested once; pairs not yet addressed |
| Refutations of real edges | 28 of 34 refutations wrong (Luna 0.3); 7 of 13 (Sol) | **Existence against magnitude**: `test_type` on every hypothesis; an existence criterion must be a test with error control (p-value, interval, e-value) |
| Sparse graphs: "not shown" taken as "absent" | 0.3 graphs list 1–4 edges on EV and climate | The prompt asks to rank every pair; a pair is left out only if its absence was tested |
| Divergent models chosen | a C003 particles model diverges under a 3 SD push; validation R² cannot see it | **`check` tool**: rollout, stability under pushes, parsimony, coverage, on the training data only |

These are four changes at once, a bundle. If it works, ablations come next.

## Hypothesis

Feeding the record back makes the second episode build, and existence tests turn most wrong refutations into correct support. So 0.4 keeps 0.3's supported-claim accuracy, makes refutations mostly right, and recovers the reach 0.3 lost.

## Prediction (Luna, 0.4 against 0.3, fresh playbooks, 10 runs each)

- **Supports it if all hold:**
  - refuted edge claims actually false at least 50% (0.3: 18%);
  - supported edge claims true at least 85% (0.3: 93%);
  - episode-2 hypotheses refining an episode-1 one at least 1 per run (0.3: 0.2);
  - graph AUROC at least 0.3's on at least 4 of 5 systems.
- **Refutes it if** refutation accuracy stays under 30%, or supported-claim accuracy falls under 80%.
- **Also recorded:**
  - Sol under 0.4 (1 replicate) against Sol 0.3 (C004);
  - `check` calls per run;
  - chosen models that diverge under a 3 SD push;
  - data reports redone in episode 2;
  - cost.

## Result

C005 (Luna, 10 studies, $0.58) and C006 (Sol, 5 studies, $4.52), against C003 and C004. Behaviour per arm: [TRACES.md](../results/studies/TRACES.md).

**The loop mechanics were fixed:**

| | Luna 0.3 → 0.4 | Sol 0.3 → 0.4 |
|---|---|---|
| Episode-2 hypotheses refining an episode-1 one (per study) | 0.2 → **1.5** | 0.6 → **2.2** |
| Episode 2 redoes the data report | 80% → **0%** | 100% → **0%** |
| Hypotheses never tested | 0.3 → 0 | 0.4 → 0 |
| `check` calls per study | – → 2.0 | – → 2.2 |

**The self-verification target was not met:**

| | Luna 0.3 | Luna 0.4 | Sol 0.3 | Sol 0.4 |
|---|---|---|---|---|
| Supported edge claims true | 79/85 | 80/88 (91%) | 60/60 | 36/36 |
| Refuted edge claims actually false | 6/34 | **8/37 (22%)** | 6/13 | none refuted |
| Graph AUROC, particles / grid / EV / biology / climate | 0.89 / 0.84 / 0.56 / 0.52 / 0.67 | 1.00 / 0.76 / 0.72 / 0.51 / 0.74 | 1.00 / 0.99 / 0.88 / 0.53 / 0.92 | 0.96 / 0.99 / 0.94 / 0.52 / 0.94 |
| Causal check: particles / biology knockouts | – / 0.00 | 0.30 / 0.01 | 0.84 / 0.00 | **0.99 / 0.39** |

**Against the prediction: refuted.** Refutation accuracy stayed under 30% (22%), and the graph matched or beat 0.3 on only 3 of 5 systems.

**Why: the agent routes around the rule.**
- 38 of Luna's 58 hypotheses were typed "prediction", which carries no error-control requirement; 20 were typed "existence".
- Four of the six wrong edge refutations were "prediction"-typed. The particles coupling claim ("adjacent positions exert reproducible coupling forces") is an existence claim, labelled "prediction" and refuted on an R²-gain threshold again.
- A rule keyed on a label the agent chooses gets gamed: Goodhart inside the loop.

## Interpretation

- **Feeding the record back fixes continuity, not judgment.** Episodes now build on each other, but the agent still decides existence by predictive gain whenever the protocol lets it choose.
- **The rule must key on content, not labels:** a refutation of any hypothesis that asserts edges should need an existence test.
- **Sol under 0.4** gave the best causal checks so far (particles 0.99; biology knockouts 0.39, against 0.00 before), from one replicate.
- **This diagnosis was made by hand.** E010 asks whether an analyst agent can make it, and the next ones, on its own.
