# How an experiment is run: free checks first, then a deliberate, budgeted run

The first $19 bought real findings, but about half of it bought little:
- **10 gpt-6-sol studies at about $0.88 each (46% of all spend)**, one replicate per system: anecdotes;
- **M001 ($3.85)**, whose main finding (selection systems at the ceiling) was visible for free before it ran: Granger scored 1.00 on both;
- **arms of 10 studies**, which cannot resolve differences below about 0.13, so many comparisons were bound to come out "undetermined".

This procedure makes each dollar a decision.

## 1. The budget is a cap, set by you

`configs/budgets.toml` holds a **project cap** (all models) and per-model caps. Every paid command checks the cap before it starts: `study`, `campaign`, `meta`, `metasearch`. It counts actual spend in every record so far plus the worst case of the new run, and refuses if either would exceed a cap. A cap is raised deliberately, in that file, for a named experiment.

Today: **$19.03 spent of a $20.00 cap.** `uv run csd cost` shows spend by experiment and model, what is left, and estimates.

## 2. The lifecycle of an experiment

| Step | Cost | What | Stop if |
|---|---|---|---|
| 1. Card | free | Question, hypothesis, prediction, **and the budget**, written before anything runs (`experiments/E0NN-*.md`) | the question is not one the field asks, or the result would not change a decision |
| 2. Power | free | `csd cost` gives studies per arm: graph AUROC differences of 0.2 / 0.15 / 0.1 / 0.05 need 5 / 8 / 18 / 71 studies per arm (per-study SD 0.106, measured) | the effect of interest needs more studies than the budget allows: rescope |
| 3. Headroom | free | `csd cost --headroom <systems>`: if the baselines already score at the ceiling, a run cannot tell setups apart (metasearch refuses such selection systems) | systems at the ceiling |
| 4. Mechanics | free | `pytest` (including the scripted-model loop test), `csd task lint`, `csd campaign --dry-run`, and the estimate (`csd cost --estimate <config>`) | anything fails |
| 5. Pilot | ≈ $0.05–0.30 | 1 system × 1 replicate with Luna. Check the trace and audit by reading them | the pilot shows a harness problem (C001 found two) |
| 6. Run | budgeted | The design from steps 2 and 3, within the card's budget. Reuse earlier runs where the setup is unchanged | – |
| 7. Record | free | Fill in the card against its prediction; rebuild the pages; one commit per experiment | – |

## 3. Standing rules

- **Luna for both loops (D-018).** A Luna study costs about $0.055 and a Luna analyst call about $0.003. Sol (about 16× per study; $0.07 per analyst call) only where model capacity is the question, with its own card and budget line.
- **Paired designs before more replicates.** The same systems and seeds across arms remove between-system variance. The intervals then come from the differences, which needs fewer studies than independent arms.
- **No arm smaller than the power check says.** An underpowered comparison is not run; it is rescoped (a larger effect, fewer arms, or more studies on fewer systems).
- **Free analysis first.** Re-reading records (`csd traces`, `csd harness-audit`, `csd evaluate`, `csd solutions`) costs nothing and answered most of the questions about the loop so far.
- **No method library per task (D-017).** General affordances only, which also keeps prompts, and therefore tokens, short.

## 4. What the next dollar is for (proposed; your decision)

Estimates from `csd metasearch` and `csd cost`, at Luna's measured cost per study ($0.055 mean, $0.11 max; per-study cap $0.12). Luna runs both loops (D-018).

| Experiment | Design from the free checks | Studies | Expected | Worst case |
|---|---|---|---|---|
| **M002**: meta-search on a selection set with headroom | selection chain4-hidden (Granger 0.62) and common-cause (0.80); seeds root, minimal, m001-g2c2; 1 generation × 2 children; 3 replicates (2 on test); Luna analyst | ≤ 60 | **≈ $3.3** | $7.2 |
| M002, trimmed | the same with 2 replicates (1 on test): detects only differences of about 0.2 | ≈ 35 | ≈ $1.9 | $4.2 |
| Method cards on or off (D-017 ablation) | paired, 3 training systems × 6 replicates per arm = 18 per arm (detects 0.1) | 36 | ≈ $2.0 | $4.3 |
| The approved code changes (25 turns, per-kind tools) | paired against 0.4, 18 per arm | 36 | ≈ $2.5 | $5.4 |

To run one: raise `[project] total` in `configs/budgets.toml` by its worst case, then run it. The cap stops anything else.
