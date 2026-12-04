# Causal systems discovery

An LLM writes causal discovery programs for **time-series systems**, where causes act with a lag. A sandboxed evaluator with no LLM scores each program against systems whose causal graph is known. A validation gate keeps only real improvements, and every result is checked on held-out systems against strong baselines.
The pattern follows Sakana's AutoDiscoLS: specialize to one kind of system, check hard, report on held-out data.

**Status, 2026-12-04:**
- Tier 0 is done: E001–E003, six runs, $0.14 in total.
- One idea was found in 5 of 6 runs. Nothing yet beats the tuned baseline.
- Next: tier 1 (nonlinear systems).

![One episode of the discovery loop](docs/figures/loop.svg)

## At a glance

| Question | Answer so far |
|---|---|
| What gets discovered? | A program `discover(X, max_lag) → S` that ranks which series cause which |
| How is it judged? | Held-out AUROC with 95% intervals, against the seed and a grid-tuned baseline, plus theory, verifiability and explainability ([DESIGN §7](docs/DESIGN.md#7-evaluation)) |
| What was found? | **Subtract the reverse-direction Granger score.** Found independently in 5 of 6 runs. Held-out +0.009 to +0.028 over the seed. It ties the tuned baseline and lets unrelated series into the graph more often |
| Does the gate work? | Yes. Without it (E001): +0.004. With it (E002): every run +0.009 or more, and 8 search-only gains rejected on validation |
| Do tools help? | Not yet. The agent with bash (E003) got fewer proposals accepted (7% vs 17%) and gained about the same, at 1.5× the cost, with a cheap model |

## Results

<!-- RESULTS:START -->
Held-out AUROC on `tier0-hard`: seed 0.839, **tuned Granger 0.849 (the bar)**. Every run side by side: [results/COMPARE.md](results/COMPARE.md).

| Experiment | Harness | Runs | Accepted / proposed | Best − seed, held-out | Against the tuned baseline | Verdict |
|---|---|---|---|---|---|---|
| [E001](experiments/E001-first-loop-tier0-hard.md) | program-edit 0.1, no gate | 1 | – | +0.004 | ties | Inconclusive; over-fitted to search |
| [E002](experiments/E002-repeatability.md) | program-edit 0.2, gate | 3 | 6 / 36 | +0.009, +0.012, +0.026 | all tie | Gate works; prediction supported |
| [E003](experiments/E003-agent-tools.md) | agent-bash 0.3, gate | 2 | 1 / 15 | +0.000, **+0.028 [+0.004, +0.052]** | all tie | Tools did not help; prediction refuted |

![E002 run 3: hypothesis tree](results/figures/20261204-111604-tier0-hard-tree.svg)
<!-- RESULTS:END -->

## Two harnesses, one gate

| | `csd loop`: program-edit 0.2 | `csd agent`: agent-bash 0.3 (FreeHand-inspired) |
|---|---|---|
| Proposer | One LLM call per proposal; no tools | Several turns per episode, with tools |
| Tools | None | `bash` in the sandbox; `submit(program, parent, hypothesis, prediction)` |
| Memory | Prompt history | `notes.md` (reflection turn) and `results.jsonl` |
| Accepted when | It beats its parent on search, then on validation (one-sided lower bound above 0) | Same gate; the verdict comes back in the `submit` reply |
| Never sees | True graphs, held-out results, evaluator code | Same |

## Baselines (`tier0-hard`, held-out)

| Program | Score |
|---|---|
| Tuned Granger, grid-searched (the bar) | 0.849 |
| Seed, conditional Granger | 0.839 |
| Pairwise Granger | 0.837 |
| PCMCI-style (our implementation) | 0.806 |
| Lagged cross-correlation | 0.792 |
| Lasso-Granger | 0.789 |
| Chance | 0.495 |

## Quick start

```bash
uv sync                                    # environment
cp .env.example .env                       # add OPENAI_API_KEY (or OPENROUTER_API_KEY)
uv run pytest -q                           # 25 tests: tasks, checks, gate, confinement escapes, figures
uv run csd baselines --config configs/tier0-hard.toml              # no LLM, no cost
uv run csd tune      --config configs/tier0-hard.toml              # the tuned baseline
uv run csd loop      --config configs/tier0-hard.toml --exp E00N   # program-edit harness
uv run csd agent     --config configs/tier0-hard.toml --exp E00N   # agent harness
uv run csd compare                                                 # every run side by side
```

Each run writes its record, trace, assessment and figures automatically. Other commands: `diagram`, `data`, `trace`, `assess`, `snapshots`, `report`.

## Project map

| Document | What it holds |
|---|---|
| [docs/DESIGN.md](docs/DESIGN.md) | The design: principles, components, one episode, feedback, the gate, evaluation, confinement, versioning, roadmap |
| [experiments/](experiments/) | One card per experiment: question, hypothesis written first, result, interpretation |
| [results/](results/) | `COMPARE.md` (all runs), `RESULTS.md`, `traces/` (episode by episode), `assessments/` (four dimensions), `figures/` |
| [DECISIONS.md](DECISIONS.md) · [CHANGELOG.md](CHANGELOG.md) · [EVAL.md](EVAL.md) | Decisions and why · harness versions · pass bars |
| [data/README.md](data/README.md) · [docs/prior-art.md](docs/prior-art.md) | Data and provenance · related work |

## Research frame

| Field | Content |
|---|---|
| Frontier question | Can LLM-guided search find a causal discovery method, specialized to one kind of system, that beats general-purpose methods and expert tuning on held-out systems, and does it transfer to a second source? |
| Path | Tier 0 (textbook, linear) ✅ → tier 1 (nonlinear, missing data) → CausalRivers Bavaria → eastern Germany (transfer) |
| The real problem, and who uses the output | _Yours to write._ |
| At scale | _Yours to write._ |
| Done when | Held-out and transfer numbers against the tuned baseline; the winning program read and every change ablated; post-mortem written |

## Sprint

| Phase | Plan | Status |
|---|---|---|
| Explore (~6h) | Read AutoCause, CausalRivers, AutoDiscoLS; harness; tier 0 | Harness and tier 0 done (E001–E003); reading not started |
| Understand (~14h) | Tier 1; guardrails; stronger-model arm; CausalRivers | Next |
| Distill (+2h) | Executive summary, figures | |
| Post-mortem (+1h) | | |

## Executive summary (your words, at the end of the sprint)

_Not yet._

## Post-mortem

_Not yet._

## Log

Newest first. Experiments have their own cards; this log records harness and documentation changes.

- **2026-12-04.** Restructured the docs:
  - Merged ARCHITECTURE.md into one design document with numbered sections, each item marked built or planned.
  - Rewrote this README as a front page.
  - Updated the loop diagram for both harnesses, the gate and the feedback path.
- **2026-12-04.** E002 and E003 done. The gate works; tools did not help a cheap model; the reverse-direction penalty was found in 5 of 6 runs.
- **2026-12-04.** Built the design's top-priority items:
  - the validation gate (program-edit 0.2, agent-bash 0.3), with statuses and tree measures;
  - a reflection turn for the agent;
  - `csd compare`;
  - stronger baselines, with the tuned one as the bar;
  - the four-dimension assessment;
  - the agent harness (D-009);
  - version stamps, the changelog and the design document.
- **2026-12-03.** Harness and tier 0:
  - config-driven tasks;
  - the sandboxed evaluator;
  - the minimal loop;
  - data repository, results record and figures.

  Tier 0 is solved by the seed, so `tier0-hard` was added before any loop run (D-007).
- **2026-12-03.** Scoped the sprint (D-001).
