# Design

What the system is, how it is built, how its results are judged, and what comes next. ✅ = built · ◻ = planned.

| § | Section | § | Section |
|---|---|---|---|
| 1 | [Purpose and principles](#1-purpose-and-principles) | 7 | [Evaluation](#7-evaluation) |
| 2 | [Overview](#2-overview) | 8 | [Confinement](#8-confinement) |
| 3 | [Components](#3-components) | 9 | [Outputs and versioning](#9-outputs-and-versioning) |
| 4 | [One episode](#4-one-episode) | 10 | [Extending](#10-extending) |
| 5 | [Feedback and boundaries](#5-feedback-and-boundaries) | 11 | [Roadmap](#11-roadmap) |
| 6 | [Hypotheses and the gate](#6-hypotheses-and-the-gate) | 12 | [Reference architectures](#12-reference-architectures) |

## 1. Purpose and principles

**Goal:** an LLM discovers causal discovery programs for lagged time-series systems. They are judged against known causal graphs, and must beat strong baselines on systems they never saw.

| # | Principle | How it is enforced |
|---|---|---|
| 1 | Only the evaluator decides | Checks and statistics with no LLM accept or reject (§6, §7) |
| 2 | Three data splits, three jobs | Search screens, validation accepts, held-out only reports and never flows back (§6) |
| 3 | Climb only on evidence | A program is accepted only if its validation gain beats noise (§6) |
| 4 | Untrusted code stays confined | Five sandbox layers, each tested by an escape attempt (§8) |
| 5 | Every number is traceable | Version stamps, traces, assessments and an append-only record (§9) |

## 2. Overview

![One episode of the discovery loop](figures/loop.svg)

A **proposer** (an LLM) writes a candidate program: `discover(X, max_lag) → S`, where `S[i, j]` scores "series i causes series j".

- The **screen** runs it in the sandbox on the search systems.
- If it beats its parent there, the **gate** tests it on separate validation systems.
- The program and its verdict join the **archive**. Only accepted programs can be parents.
- After the last episode, the best accepted program and the seed are scored once on **held-out** systems and **assessed** on four dimensions.

There are two proposers (harnesses):

| | Program-edit 0.2 (`csd loop`) ✅ | Agent-bash 0.3 (`csd agent`) ✅ |
|---|---|---|
| Proposer | One LLM call per proposal; no tools | Several turns per episode with tools, inspired by FreeHand |
| Tools | None | `bash` in the sandbox; `submit(program, parent, hypothesis, prediction)` |
| Memory | Prompt history | `notes.md`, updated in a reflection turn; `results.jsonl` |

## 3. Components

| Module (`src/csd/`) | Responsibility |
|---|---|
| `config`, `motifs`, `simulate`, `tasks` | Load a config; simulate the systems; build search, validation and held-out tasks |
| `sandbox` | Static check; run candidate programs and the agent's shell under confinement |
| `evaluate`, `metrics` | Hard checks; AUROC; traps; discovered graphs; per-task scores |
| `accept` | The gate; hypothesis statuses; tree measures |
| `loop` | Program-edit harness |
| `agent`, `llm` | Agent harness; LLM client (Responses API for tools, Chat Completions for OpenRouter); budget guard |
| `properties`, `assess` | Theory, verifiability and explainability properties; the four-dimension assessment |
| `tune` | Grid-tuned Granger baseline |
| `report`, `trace`, `figures` | Record; RESULTS.md and COMPARE.md; traces; SVG figures |
| `data`, `version`, `cli` | Frozen datasets; version stamps; the `csd` command |

## 4. One episode

Both harnesses share steps 0 and 3–6; step 2 differs.

| Step | What happens | Code | Status |
|---|---|---|---|
| 0. Setup | Simulate the tasks; score the seed on search and validation | `tasks.make_tasks`, `accept.Gate.validate` | ✅ |
| 1. Select | Program-edit: best accepted program by validation with probability `greedy`, else one of the `top_k`. Agent: names its parent, which must be accepted | `loop.select_parent`, `agent.Agent._submit` | ✅ |
| 2a. Propose, program-edit | Fill the prompt; budget guard; one call; extract the code | `loop.Prompts`, `llm.LLM.complete` | ✅ |
| 2b. Propose, agent | Turns of `bash` and `submit` with a meter; reflection into notes at the end | `agent.Agent.episode`, `llm.ToolSession`, `sandbox.run_shell` | ✅ |
| 2c. Propose K hypotheses first, then implement the best | Separate hypothesis records before code | — | ◻ |
| 3. Screen | Hard checks on four input variants; search AUROC; must beat the parent | `evaluate.evaluate_code`, `accept.Gate.judge` | ✅ |
| 4. Gate | Paired validation gain over the parent; accept if the one-sided lower bound at `alpha` is above 0 | `accept.Gate.judge` | ✅ |
| 5. Record | Program, status, hypothesis, prediction check, cost | `loop.run`, `agent.Agent._record` | ✅ |
| 6. End | Best accepted by validation; held-out for seed and best; graph snapshots; tree measures | `loop.run`, `agent.run_agent`, `accept.tree_stats` | ✅ |

## 5. Feedback and boundaries

| What the proposer receives | Program-edit | Agent |
|---|---|---|
| At the start | Task family, parent code, its search scores and trap rates, last 6 attempts with verdicts | Task family, best accepted program, its scores and trap rates |
| During | — | Each `bash` result (output cut in the middle when long) and the meter |
| After a proposal | Its verdict, in the next prompt's history | `submit` reply: score against the parent, scores by type, predictions true or not, the gate's verdict with validation gain |
| **Never** | Data, true graphs, held-out results, evaluator code | True graphs, held-out results, evaluator code (it does see the search series) |

| Boundary | Carries | Never carries |
|---|---|---|
| Tasks → sandbox | Series `X`: standardized, anonymized, columns shuffled for one check | True graphs, traps, names |
| Sandbox → evaluator | Score matrices `S`, error messages | — |
| Held-out → record | Scores and graphs at the end of a run | Anything back into the loop |

## 6. Hypotheses and the gate

Every proposal is a hypothesis ("this change improves discovery"), tested at four levels:

| Level | Question | Data | Rule | Status |
|---|---|---|---|---|
| a. Prediction | Did the predicted change by system type happen? | Search | Each claim: moved that way by more than 0.005 | ✅ agent |
| b. Screen | Worth confirming? | Search | Passes hard checks and beats the parent | ✅ |
| c. Gate | Is the gain real? | Validation | Paired bootstrap, one-sided lower bound at `alpha` (0.2) above 0 | ✅ |
| d. Establish | Does it hold up? | Held-out, at least 3 runs | Assessment verdict SUPPORTED, and ties or beats the tuned baseline | ✅ per run; ◻ across runs |

**Statuses:**
- `accepted`: passed the gate; can be a parent.
- `rejected: screen`: no search gain over the parent.
- `rejected: validation`: not distinguishable from the parent on validation.
- `invalid`: failed a hard check.

**Tree measures per run** ✅:
- hypotheses, accepted, acceptance rate;
- parents used, mean children, maximum depth;
- prediction accuracy, first accepted episode.

**Planned:**
- ◻ Branching policy: UCB over accepted nodes with progressive widening.
- ◻ e-values accumulated across rounds (POPPER).
- ◻ Pareto guardrails: no regression on theory or verifiability.

## 7. Evaluation

| Level | When | Data | Measures | Status |
|---|---|---|---|---|
| Submission | Every program | Search | Hard checks; AUROC by system type; traps; prediction check | ✅ |
| Acceptance | Screened programs | Validation | Paired gain with lower bound | ✅ |
| Run | End of run | Held-out | Four-dimension scorecard; tree measures; cost | ✅ |
| Experiment | At least 3 runs | Held-out | Mean and range; against baselines and other harness versions (`csd compare`) | ✅ table; ◻ pooled intervals |
| Capability | Across experiments | Held-out, tiers | Gain against budget; share of the closable gap closed; transfer | ◻ |

The run scorecard ([assessments](../results/assessments/)) ✅:

| Dimension | Measures |
|---|---|
| Accuracy | Held-out AUROC with 95% interval; paired difference against the seed and against the tuned baseline; edge errors at k |
| Theory | Identifiability from the system's definition; the seed's ceiling on long series (finite-sample gap vs assumption gap); consistency; sign invariance; null intrusion and robustness |
| Verifiability | Stability across half-series; predictive regret; whether the truth-free check tracks true errors |
| Explainability | Lag and sign of found edges; how often the agent's predictions came true |

**Baselines on `tier0-hard`, held-out:** tuned Granger 0.849 (the bar) · seed 0.839 · pairwise Granger 0.837 · PCMCI-style 0.806 · lagged cross-correlation 0.792 · Lasso-Granger 0.789 ✅. Pass bars live in [EVAL.md](../EVAL.md).

## 8. Confinement

LLM-written code is untrusted (D-008). Each layer is enforced in `sandbox.py` and tested by an escape attempt in `tests/test_confinement.py` ✅.

| Layer | What it does |
|---|---|
| Static check | Only numpy, scipy, math, itertools, functools, collections; no `open`, `exec`, `eval`, `__import__`; no dunder attributes |
| Data boundary | The child process gets series only; truth stays in the parent |
| Clean process | Isolated Python; no API keys in its environment; a fresh folder; one thread; CPU, file-size and time limits |
| OS sandbox (macOS seatbelt) | No network, no system services such as the keychain, no signals to other processes; writes only in its own folder; no reads under `/Users` except that folder, Python and the virtualenv. Fails closed |
| Candidate vs agent shell | Candidate programs may not start processes; the agent's `bash` may, inside the same walls, with a timeout and output cap |

## 9. Outputs and versioning

| Where | What | In git |
|---|---|---|
| `runs/<id>/` | Raw run: programs, prompts and replies or session transcripts, workspace, archive, summary | No |
| `results/runs.jsonl` | One line per run, with its version stamp: the source of everything below | Yes |
| `results/RESULTS.md`, `COMPARE.md`, `figures/` | Tables and figures, generated | Yes |
| `results/traces/`, `assessments/` | Readable story of each run; four-dimension assessment | Yes |
| `experiments/E00N-*.md` | Question, hypothesis written first, result, interpretation | Yes |
| `data/synthetic/<config>/` | Frozen tasks and a checksum manifest | Manifest only |

| What is versioned | How |
|---|---|
| Harness | `HARNESS` in `version.py`; [CHANGELOG.md](../CHANGELOG.md) says what changed, why, and which experiment measured it ✅ |
| Code, config, systems, prompts, model | Content hashes in every run's stamp ✅; git with one commit per harness version ◻ |
| Programs | Parent, diff and hypothesis in the archive ✅; content hash and ablation of winners ◻ |

## 10. Extending

| To… | Change | Then |
|---|---|---|
| Add or change a system | `configs/motifs/*.toml` | `csd diagram`, `csd data` |
| Add a setting | Copy a config; change `[data]` | Log it in DECISIONS.md before any loop run on it |
| Add a baseline | A module with `discover()` in `programs/` | `csd baselines` |
| Change prompts, loop or gate settings | `prompts/*.md`; `[loop]`, `[agent]`, `[accept]` in the config | Bump the harness version and add a CHANGELOG entry |
| Add a real dataset | A loader that returns `Task`s; `data/external/<name>/` with provenance | A new config |

## 11. Roadmap

| Priority | Item | Status |
|---|---|---|
| P0 | Validation gate; statuses and tree measures; reflection; `csd compare`; stronger baselines with the tuned one as the bar | ✅ |
| P1 | Separate hypothesis records (K per episode); branching policy; Pareto guardrails; ablation of winning programs; a simulator library in the agent's workspace | ◻ |
| P2 | PCMCI and VARLiNGAM reference implementations; parallel sessions; containers on Linux | ◻ |

| Tier | Data | Status |
|---|---|---|
| 0 | Textbook linear motifs (`tier0`, `tier0-hard`) | ✅ E001–E003 |
| 1 | Nonlinear links, mixed lags, missing values, stronger hidden confounding | ◻ next |
| 2–3 | CausalRivers: Bavaria for search, eastern Germany for transfer | ◻ |
| 4 | Causal Chambers, real interventions | ◻ |

**Later: a hypothesis-driven loop for one system** ◻. The agent proposes typed claims about one system's graph (`edge`, `no_edge`, `mediated`, `confounded`) and tests them on an explore slice of the data. A fixed validator re-tests them on a confirm slice, with e-values. Accepted claims grow an insight graph, which is scored against the truth every round. Pieces already built: the agent's tools, the gate, notes.

Open choices: D-003 (metric: AUROC, AUPRC or SHD), D-004 (real-data subgraph types and sizes).

## 12. Reference architectures

What each source contributes. Details and caveats in [prior-art.md](prior-art.md).

| System | Shape | We take |
|---|---|---|
| FunSearch, AlphaEvolve, ShinkaEvolve | Evolve programs against an automatic evaluator | Program archive, parent selection ✅ |
| AutoDiscoLS (Sakana) | Specialize a solver to one recurring workload | The overall pattern; a tuned baseline as the bar ✅ |
| AIDE ([arXiv:2502.13138](https://arxiv.org/abs/2502.13138)) | Tree search over code | Hypothesis tree ✅ |
| AI co-scientist ([arXiv:2502.18864](https://arxiv.org/abs/2502.18864)) | Generate, rank by tournament, evolve | Cheap ranking before testing ◻ |
| AutoDiscovery ([arXiv:2507.00310](https://arxiv.org/abs/2507.00310)) | MCTS over hypotheses; Bayesian surprise | Branching policy ◻ |
| POPPER ([arXiv:2502.09858](https://arxiv.org/abs/2502.09858)) | Sequential falsification with e-values | Acceptance with error control (gate ✅, e-values ◻) |
| Kosmos ([arXiv:2511.02824](https://arxiv.org/abs/2511.02824)) | A world model steers each cycle | Notes with provenance ✅; insight graph ◻ |
| FreeHand ([arXiv:2612.02442](https://arxiv.org/abs/2612.02442)) | Shell, memory, meter; decide little | Agent harness ✅, inside our sandbox |
