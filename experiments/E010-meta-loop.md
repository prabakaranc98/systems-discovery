# E010: Does a meta-loop improve the discovery loop across generations?

**Status:** done (3 generations, 2 replicates each) · **Date:** 2026-12-04 · **Discovery agent:** gpt-6-luna, agent-study 0.4 · **Analyst (meta-loop):** gpt-6-sol · **Generations:** gen-0 = C005; gen-1, gen-2 from the analyst
**Note:** question, hypothesis and prediction drafted by Claude before any generation ran.

## Question

Can an analyst agent improve the discovery loop by reading a generation's evidence and rewriting the agent's setup, so that each generation discovers more on systems the analyst never saw? The evidence is traces, lab notebooks and truth-scored outcomes on the training systems; only the prompt is rewritten automatically.

## Design

- **Discovery loop:** Luna studies each system over 2 episodes, under protocol 0.4, with no inherited playbook.
- **Meta-loop:** after each generation, Sol reads the evidence pack and returns a diagnosis and changes (`uv run csd meta`). Prompt changes are applied to make the next generation. Rule, tool and budget changes need code and are listed for approval.
- **Training systems** (the analyst sees their detail, with the truth): particles, grid, biology.
- **Held out** (the analyst never sees them; they judge the generation): EV, climate.
- **Guards:** a leak check rejects added prompt lines naming any system's variables or domain. The evidence is raw records, not conclusions. The analyst is told what to chase (DISCOVERY.md).

## Why it matters

The improvements so far (0.3, 0.4) came from a person reading traces. A system that improves itself must do that reading itself, and the improvement must transfer to systems it did not tune on. This is the Darwin and Huxley Gödel machine question on a small scale, with the guard they need: selection on held-out systems.

## Hypothesis

The analyst will find the failure modes in the raw records, including the ones found by hand: agents label edge claims as "prediction" to avoid existence tests, and refute real but small effects. Prompt-level fixes will improve self-verification on the training systems. On held-out systems the gain will be smaller, since prompts cannot enforce rules.

## Prediction

- **Supports it if:**
  - by gen-2, refuted edge claims actually false rise by at least 20 points over gen-0 on the training systems (gen-0: 22%);
  - supported-claim accuracy stays at least 85%;
  - held-out graph AUROC (mean of EV and climate) is no worse than gen-0's.
- **Refutes it if** no generation improves refutation accuracy by 10 points, or held-out AUROC falls by more than 0.05 in both generations.
- **Also recorded:**
  - whether the analyst names the label-gaming failure without being told;
  - the changes it proposes, by kind;
  - tree shape: roots, depth, hypotheses;
  - analyst and discovery cost per generation.

Two replicates per system per generation: a first look.

## Result

[GENERATIONS.md](../results/GENERATIONS.md) (lineage and scores); [EVALUATION.md](../results/EVALUATION.md) (every condition with 95% intervals); reviews of each generation's feedback: [META-LOOP.md §5](../docs/META-LOOP.md#5-reviews-of-the-analysts-feedback).

| | gen-0 (hand-written 0.4) | gen-1 | gen-2 |
|---|---|---|---|
| Supported claims true (training) | **0.91** [0.83, 1.00] | 0.72 [0.66, 0.82] | 0.67 [0.44, 1.00] |
| Refuted claims false (training) | 0.23 [0.03, 0.50] | **0.94** [0.50, 1.00] | 0.60 [0.00, 0.73] |
| Graph AUROC, training | 0.76 | **0.85** | 0.79 |
| Graph AUROC, held-out | 0.73 [0.60, 0.88] | **0.89** [0.78, 0.98] | 0.76 [0.58, 0.94] |
| Causal check, training | **0.44** | 0.06 | 0.32 |
| Prompt words | 840 | 1061 | 1244 |
| Cost: discovery + analyst | $0.58 | $0.59 + $0.04 | $0.61 + $0.05 |

For reference, the hand-written 0.2 lab notebook, also starting fresh, reaches held-out AUROC **0.95** [0.94, 1.00].

**Against the prediction: partly supported (2 of 3 conditions).**
- Refutation accuracy rose 37 points by gen-2 (71 at gen-1).
- Held-out AUROC was no worse than gen-0.
- But supported-claim accuracy fell below 85%.
- Not refuted: refutation accuracy improved, and held-out AUROC did not fall in both generations.

**Also recorded:**
- **The analyst named the label-gaming failure unaided:** "prediction tests were used to decide causal existence" (gen-1, second attempt).
- **Its first attempt was misled by my evidence pack:** numbers cut to 8 characters. It is kept as a record.
- **Its predicted effects:** 3 of 7 held, 1 partly, 3 failed.
- **Each generation's facts were verified:** gen-2 had 4 correct, 1 example wrong (the method point right), and 1 count understated because of the pack.

## Interpretation

- **Reflective variation works; the search around it does not yet.** The analyst diagnoses real failures and its mechanical fixes work. But with no selection, each generation fixes the last diagnosis and loosens something else. Generation 2 lost part of generation 1's gain, and supported claims fell twice. This is the weakest configuration in the Darwin Gödel Machine's ablations: one lineage, always accept.
- **The prompt grows (+48%) while hypotheses and episode-2 building fall.** Process competes with discovery within 40 turns.
- **Nothing beats the simplest setup on held-out graphs yet.** With 2 replicates, intervals of about ±0.15 hide most differences between generations.
- **What changed in our understanding:** the meta-loop needs selection, an archive, a three-way split of systems and more replicates before its generations can be ranked. See [docs/SEARCH.md](../docs/SEARCH.md).

**Note, 2026-12-04, generation 3: the meta-loop made holistic.**
- **What changed in the meta-loop:** the analyst now reads the setup audit, the archive of all generations (training scores only) and its own track record. It assesses each component, chooses its parent, and names a measure and a direction for each change. It chose generation 1 and cut the prompt from 1244 to 880 words. [Feedback](../results/generations/gen-3/feedback.md); all six cited facts verified.

Results (C009, $0.61 + $0.065):

| | gen-1 (its parent) | gen-3 |
|---|---|---|
| Causal check, training | 0.06 | **0.49**, the best of any generation |
| Supported claims true | 0.72 | 0.74 |
| Refuted claims false | 0.94 | 0.00 (n 10) |
| Graph AUROC, training | 0.85 | 0.76 |
| Graph AUROC, held-out | 0.89 | 0.72 |
| Hypotheses per study | 5.9 | 3.3 |

- **The consequence-repair loop worked for the dynamics, but it spent the turns that exploration had used.**
- **Its scored predictions:** 2 held, 1 failed; the 25-turn budget change was not applied (it needs approval).
- **Across four generations no setup dominates.** The best supported claims are gen-0's, the best refutations and held-out AUROC gen-1's, the best dynamics gen-3's. That is a Pareto front, and a single lineage cannot keep it.

## Next

E011 (planned): does selection matter? A single lineage against a gated hill-climb against a Pareto archive, on a matched budget, with selection and test systems kept apart.
