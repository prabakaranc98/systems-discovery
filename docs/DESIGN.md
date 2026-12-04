# Design of CD²

CD² (causal discovery × dynamics discovery) is a workbench for LLM-guided discovery in causal inference and system dynamics. This page covers what it is, how it is built, how its results are judged, and what comes next. ✅ = built · ◻ = planned.

| § | Section | § | Section |
|---|---|---|---|
| 1 | [Purpose and principles](#1-purpose-and-principles) | 7 | [Evaluation](#7-evaluation) |
| 2 | [Two targets](#2-two-targets-on-one-system) · [Overview](#2b-overview) | 8 | [Confinement](#8-confinement) |
| 3 | [Components](#3-components) | 9 | [Outputs and versioning](#9-outputs-and-versioning) |
| 4 | [One episode](#4-one-episode) | 10 | [Extending](#10-extending) |
| 5 | [Feedback and boundaries](#5-feedback-and-boundaries) | 11 | [Roadmap](#11-roadmap) |
| 6 | [Hypotheses and the gate](#6-hypotheses-and-the-gate) | 12 | [Reference architectures](#12-reference-architectures) |
| | | 13 | [Improving over time](#13-improving-over-time) |
| | | 14 | [Concepts covered](#14-concepts-covered) |

## 1. Purpose and principles

**Goal: a systems-discovery workbench for science (D-012).** An LLM discovers programs that recover how a system works, from its time series. There are two targets on the same systems:
- **causal:** which variables drive which;
- **dynamical:** the equations that drive them.

Results are judged against the known truth and must beat strong baselines on systems never seen (D-010).

| # | Principle | How it is enforced |
|---|---|---|
| 1 | Only the evaluator decides | Checks and statistics with no LLM accept or reject (§6, §7) |
| 2 | Three data splits, three jobs | Search screens, validation accepts, held-out only reports and never flows back (§6) |
| 3 | Climb only on evidence | A program is accepted only if its validation gain beats noise (§6) |
| 4 | Untrusted code stays confined | Five sandbox layers, each tested by an escape attempt (§8) |
| 5 | Every number is traceable | Version stamps, traces, assessments and an append-only record (§9) |

## 2. Two targets on one system

A system is x_{t+1} = f(x_t) + noise, observed fully or partly.

| | Causal discovery ✅ | Dynamical discovery ◻ next |
|---|---|---|
| Recovers | The dependency graph of f: does i drive j? | f itself: equations and behavior |
| Program returns | `discover(X, max_lag) → S` | `forecast(X, dt, x0, steps) → trajectory`, from a new initial condition |
| Checked against | The known graph: AUROC, edge errors, traps | Known trajectories from **unseen initial conditions** (short-horizon error, valid prediction time); known equations; later, interventions |
| Theory | Identifiability (hidden confounders) | Identifiability (partial observation); consistency as data grows; invariances (time shift, scaling) |
| Baselines | Granger family, PCMCI-style, tuned Granger | Persistence, linear VAR, SINDy (sparse regression on a term library), the true model as a ceiling |

**Both targets apply on every tier (D-011).**
- Tier 0's systems are linear dynamical systems, x_t = Σ A_l x_{t−l} + e_t. Dynamical discovery there means recovering the coefficients (lag, sign, size) and forecasting from new initial conditions, with the true model as the ceiling.
- Tier 1 adds nonlinear systems.

**The link:** the graph is the sparsity pattern of f. A program that recovers f also recovers the graph, so scoring both on the same systems shows whether they agree. The overlap is itself a result.

## 2b. Overview

![One episode of the discovery loop](figures/loop.svg)

A **proposer** (an LLM) writes a candidate program: `discover(X, max_lag) → S`, where `S[i, j]` scores "series i causes series j".

- The **screen** runs it in the sandbox on the search systems.
- If it beats its parent there, the **gate** tests it on separate validation systems.
- The program and its verdict join the **archive**. Only accepted programs can be parents.
- After the last episode, the best accepted program and the seed are scored once on **held-out** systems and **assessed** on four dimensions.

There are two proposers (harnesses):

| | Program-edit 0.2 (`csd loop`) ✅ | Agent-bash 0.3 (`csd agent`) ✅ | Agent-study 0.1 (`csd study`) ✅ |
|---|---|---|---|
| Discovers | A causal discovery **method** for a family of systems | The same, with tools | **One system's** graph and dynamics |
| Proposer | One LLM call per proposal; no tools | Several turns per episode with tools, inspired by FreeHand | Same as agent-bash |
| Tools | None | `bash` in the sandbox; `submit(program, parent, hypothesis, prediction)` | `bash`; `submit(hypothesis)` for `graph.json`, `equations.json`, `model.py` |
| Feedback | Search scores and gate verdicts | Search scores, gate verdict, predictions | **Truth-free only:** validation one-step R² |
| Memory | Prompt history | `notes.md`, updated in a reflection turn; `results.jsonl` | `notes.md` with a reflection turn |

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
| 2c. Propose K hypotheses first, then implement the best | Separate hypothesis records before code | – | ◻ |
| 3. Screen | Hard checks on four input variants; search AUROC; must beat the parent | `evaluate.evaluate_code`, `accept.Gate.judge` | ✅ |
| 4. Gate | Paired validation gain over the parent; accept if the one-sided lower bound at `alpha` is above 0 | `accept.Gate.judge` | ✅ |
| 5. Record | Program, status, hypothesis, prediction check, cost | `loop.run`, `agent.Agent._record` | ✅ |
| 6. End | Best accepted by validation; held-out for seed and best; graph snapshots; tree measures | `loop.run`, `agent.run_agent`, `accept.tree_stats` | ✅ |

## 4b. The study protocol: structured, not vibe coding (agent-study 0.3)

A study hands one system's data and a task to the harness. The agent works in a sandboxed workbench by a protocol, and every step is a recorded, traceable entry. Rows marked 0.3 are the reasoning checks added after the E006 audit: the protocol now enforces *how* claims are made and verified, not only that they are recorded.

| Step | The agent | Recorded as | Enforced by the harness |
|---|---|---|---|
| Observe | Reads, cleans and summarizes the data with its own scripts | `O#` observation; the script is copied | 0.3: the first observation is a **data report**: a script that runs and prints lengths, ranges, missing values and lagged correlations. No hypothesis before it |
| Hypothesize | States a claim, a measurable prediction, a test plan; may refine a `parent` or compete with a `rival`; may list the edges it asserts (`about`) | `H#`, status open | Claim, prediction, test plan. 0.3: the **pre-registered criterion**: statistic, `>` or `<`, threshold |
| Test | Writes and runs a script; records the result, the `value` and a verdict | `T#`; the script is copied | The script exists; the hypothesis exists. 0.3: **re-run on record** (the value and numbers must be printed by the script); the **verdict must follow from the criterion**; "supported" needs **alternatives**: what else could produce the result |
| Decide | Changes strategy, with a reason | `D#` | – |
| Submit | Graph, equations, model, citing hypotheses | Submission, with validation R² as the only feedback | Refused before any test; cited ids must exist. 0.3: **only supported** hypotheses may be cited |
| Reflect | Updates notes and the **playbook** for this system | `results/playbooks/<system>.md`, every version kept | A reflection turn at the end of each episode |

Every refused entry is logged with its reason (`summary.refusals`). How often the agent tries to call a claim supported against its own criterion is itself a measure of its reasoning. `csd audit` reads the lab notebook against the truth:
- pre-registration;
- rivals, and refinements after a failure;
- replication;
- alternatives named;
- refusals by reason;
- **self-verification accuracy**: are the edge claims of supported hypotheses true?

**0.4: a self-referential loop** (`--protocol structured-0.4`, E008). The traces showed the loop forgetting itself between episodes: each episode is a fresh model session, so it restarted, redid its data report and left claims untested. In 0.4 the harness reads its own record and hands it back:

| The harness reads | It hands back | Where |
|---|---|---|
| lab notebook and submissions | the state of the study: the standing data report, the hypothesis tree with criteria, values and verdicts, the submissions and their scores | the brief of every episode after the first (`selfref.state_brief`) |
| the same record | an agenda: never tested; refuted without an existence test; supported but tested once; pairs not yet addressed | the same brief |
| the agent's current files | truth-free checks: rollout, stability under pushes, parsimony, graph coverage, on training data | the `check` tool (`selfref.self_check`) |
| the audits of earlier runs (planned) | lessons about the agent's own errors, e.g. "refutes small real effects" | the playbook's Strategy section |
| campaign results (planned) | proposed changes to the harness itself | the Gödel-machine-style meta-loop ([AUTONOMY.md](AUTONOMY.md) §5) |

**Resources in the workbench:**
- data;
- method cards in `refs/`: methods only, no domain equations;
- the playbook;
- notes;
- no web.

**What one run records:**
- `progress.json`: steps, cost, hypotheses by status, tests, decisions;
- `lab.jsonl`;
- session transcripts;
- the report's discovery trace.

**Truth-free throughout:** the agent never sees the graph or the equations. Selection is by validation R², and scoring against the truth happens only afterwards.

## 5. Feedback and boundaries

| What the proposer receives | Program-edit | Agent |
|---|---|---|
| At the start | Task family, parent code, its search scores and trap rates, last 6 attempts with verdicts | Task family, best accepted program, its scores and trap rates |
| During | – | Each `bash` result (output cut in the middle when long) and the meter |
| After a proposal | Its verdict, in the next prompt's history | `submit` reply: score against the parent, scores by type, predictions true or not, the gate's verdict with validation gain |
| **Never** | Data, true graphs, held-out results, evaluator code | True graphs, held-out results, evaluator code (it does see the search series) |

| Boundary | Carries | Never carries |
|---|---|---|
| Tasks → sandbox | Series `X`: standardized, anonymized, columns shuffled for one check | True graphs, traps, names |
| Sandbox → evaluator | Score matrices `S`, error messages | – |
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
| `results/RESULTS.md`, `COMPARE.md`, `figures/` | Tables and figures, generated. Figures follow the pracha.me house style (`figures.py`, after `prabakaranc98.github.io/figures/FIGURES.md`): pencil for construction, ink for what is true, at most one wash and one accent point, labels beside what they name with a paper halo, square corners, night values | Yes |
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
| P2 | PCMCI and VARLiNGAM reference implementations; containers on Linux | ◻ |
| ✅ | Parallel studies (`csd campaign`); reasoning audit; interventions and knockouts (`csd implications`); dashboard | done 2026-12-04 |
| P0 (studies) | **Existence tests with error control** for edge claims (interval, p-value or e-value), magnitude reported separately: C002 showed real but weak edges refuted on effect-size thresholds | ◻ |
| P0 (studies) | **Anonymized twins** of climate and biology (recall control); **task files and `csd task lint`** ([TASKS.md](TASKS.md)) | ◻ |
| P1 (studies) | Identifiability cards computed per system; scores split into identifiable and not; `identifiability.json` from the agent (0.4) ([IDENTIFIABILITY.md](IDENTIFIABILITY.md)) | ◻ |
| P1 (studies) | A reference searcher (a fixed pipeline; random program edits) so search quality has a bar ([DISCOVERY.md](DISCOVERY.md), level 2) | ◻ |
| P1 | Per-step tools or a LangGraph phase-graph arm (D-015, proposed); a Gödel-machine-style meta-loop over harness variants ([AUTONOMY.md](AUTONOMY.md) §5) | ◻ |
| Frontier | One candidate from [DISCOVERY.md](DISCOVERY.md) (F1–F4), chosen by you, with a pre-declared criterion against the best known reference | ◻ your choice |

| Tier | Data | Status |
|---|---|---|
| 0 | Textbook linear motifs (`tier0`, `tier0-hard`). Causal target ✅ E001–E003; dynamical target (coefficients, forecasts from new initial conditions) | ◻ next |
| 1 | Three systems, both targets: particles in double wells, a swing-equation grid (simulated, full truth), real EV drives (VED, partial truth) | ✅ baselines (E004); ◻ LLM discovery (E005) |
| 1b | More nonlinear systems with known equations (Lotka–Volterra, Lorenz, SIR, FitzHugh–Nagumo), fully and partly observed | ◻ |
| later | Synthetic priors: simulation-generated training data for discovery | ◻ deferred |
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
| SINDy (Brunton et al., PNAS 2016) | Sparse regression over a library of candidate terms | Dynamical baseline ◻ |
| LLM-SR ([arXiv:2404.18400](https://arxiv.org/abs/2404.18400)), LLM-SRBench ([arXiv:2504.10415](https://arxiv.org/abs/2504.10415)) | LLM proposes equation skeletons; a benchmark separating recall from discovery | Equation track; recall controls (renamed or transformed systems) ◻ |
| Code world models (CWMB, [arXiv:2405.15383](https://arxiv.org/abs/2405.15383)) | LLM writes a simulator as code | `forecast` as a runnable model ◻ |

## 13. Improving over time

The system should get better run by run and version by version, and show it with evidence, not claims. Improvement happens in loops at six time scales:

| Time scale | What improves | Mechanism | Evidence that it improved | Status |
|---|---|---|---|---|
| Within a run | The program | The gate: only validated gains become parents | The accepted chain; held-out at the end | ✅ |
| Across episodes | The agent's knowledge | `notes.md`, updated in a reflection turn | Lessons cited in later episodes; prediction accuracy rising over episodes | ✅ |
| Across runs | The starting point | **Champion ratchet:** an *established* program becomes the next seed, with its provenance in `programs/champions/`. Established means SUPPORTED on held-out across at least 3 runs, and at least tied with the tuned baseline | Later runs start higher; `csd compare` shows the step | ◻ |
| Across runs | Reusable techniques | **Skills library:** established ideas (e.g. the reverse-direction penalty) recorded with their evidence and offered to later runs | Higher acceptance rate; fewer episodes to the first acceptance | ◻ |
| Across harness versions | The harness itself | One change per version; CHANGELOG; a **fixed benchmark suite** rerun before and after (`tier0-hard`, 3 runs per harness) | `csd compare` by version: a change is kept only if it helps without regressions | ✅ versions and compare; ◻ the suite command |
| Across tiers | What can be discovered | **Curriculum:** a tier is passed when its champion beats the tuned baseline; then the next, harder tier | A capability table: per tier, the champion against the bar | ◻ |

**Rules:**
- Change one thing at a time, and give every change an experiment card.
- Nothing is kept on search scores alone.
- A regression on theory or verifiability counts as a failure.
- The record is append-only, so results from months apart stay comparable.

## 14. Concepts covered

The project is also a way to learn three fields on the same systems. Each concept below is either already exercised by a built part or attached to a planned one.

| Field | Concept | Where it shows up | Status |
|---|---|---|---|
| Causal inference | Granger causality and its assumptions (no hidden confounders, lagged effects) | Seed and baselines; identifiability in the assessment | ✅ |
| | Chains, forks, colliders; back-door and front-door structures | The six tier-0 systems and their traps | ✅ |
| | Hidden confounding and identifiability | Front-door system; the seed's ceiling and the gap from its assumptions | ✅ |
| | Conditional independence testing | PCMCI-style baseline (partial correlation) | ✅ |
| | Interventions and counterfactuals: do(x), and predicting behavior under them | Dynamical target, then Causal Chambers | ◻ |
| System dynamics | Vector autoregression; stability (spectral radius of the companion matrix) | `simulate.py` | ✅ |
| | Lags, signs and effect sizes of couplings | Explainability (lag and sign of found edges); coefficient recovery in the dynamical target | ✅ partly; ◻ |
| | Forecasting from new initial conditions; how long a prediction stays valid | Dynamical target | ◻ |
| | Nonlinear dynamics: limit cycles, chaos, partial observation | Tier 1 | ◻ |
| | Equation discovery from a term library | SINDy baseline | ◻ |
| Statistics | F-tests, partial correlation, p-values | Seed, tuned and PCMCI-style programs | ✅ |
| | Overfitting and data splits (search, validation, held-out) | The gate; E001 against E002 | ✅ |
| | Bootstrap intervals; paired comparisons | Gate and assessment | ✅ |
| | AUROC, ranking metrics, edge errors | Evaluator | ✅ |
| | Sparse regression (Lasso), model selection (lag choice) | Lasso-Granger; tuned baseline | ✅ |
| | Multiple testing, false discoveries; e-values | Gate across many proposals; POPPER-style validation | ◻ |
| | Consistency as data grows; invariances | Theory dimension of the assessment | ✅ |


## 15. Frameworks: where LangChain and LangGraph would fit

The harness is hand-built: direct Responses API calls, tool-level guards, our sandbox, our evaluator. The question is not "framework or not" but which structure a framework would make better, and whether that is measurable.

| Need | Today | With LangChain / LangGraph | Worth it? |
|---|---|---|---|
| Per-step structured output | One `record` tool with a `kind` switch. C001 shows the model filling every field whatever the kind | Pydantic models per step (`Observation`, `Hypothesis`, `Test`, `Decision`) via `with_structured_output`, with required fields | Yes, but four separate tools do the same without a framework |
| The loop as an explicit graph | The protocol lives in the prompt plus refusals; the agent orders its own steps | A `StateGraph`: observe → hypothesize → test → decide → submit as nodes; conditional edges (refuted → refine; supported → seek a rival or a control; budget → submit). The graph *is* the loop, inspectable and drawable | **An experiment, not a refactor:** forced phases against guards on a free agent is an open harness question (minimal harnesses such as FreeHand against workflows) |
| Branching hypotheses | One agent, one thread | `Send` fan-out: rival hypotheses tested by parallel sub-agents, results merged | Later, with the branching policy (P1) |
| Resume and replay | A crashed study restarts | Checkpointers: resume a study; replay from a step with a different next action (ablations from the same state) | Useful for campaigns |
| Several providers | OpenAI Responses API; OpenRouter via Chat Completions | `init_chat_model` across OpenAI, OpenRouter, Anthropic | Useful for model comparisons |
| Prompt and playbook optimization | Playbooks promoted by validation R² | GEPA- or DSPy-style optimization of prompts and playbooks against campaign scores: the meta-loop | Yes, with the guard below |

**Not taken from a framework:**
- the sandbox, the evaluator, identifiability, task specs and audits stay ours;
- traces stay local JSONL, not LangSmith, since they contain data and must not go to an outside service by default;
- exact cost metering and reasoning items, which a wrapper can hide (reasoning with tools worked only on the Responses API for gpt-6-luna).

**The guard for optimization:** prompts and playbooks are tuned on training systems or tasks. They are reported on systems held out from tuning, never on the truth used for the reported scores.

**Proposal (D-015, yours to decide):** build the phase-graph harness in LangGraph as one arm, agent-study 0.4-graph, with per-step structured outputs. Keep 0.3 (guards) as the control. Compare them in a campaign on the reasoning measures: self-verification accuracy, refusals, alternatives, interventional accuracy. Adopt the framework if the graph arm is at least as good with simpler loop logic; do not port the evaluator or the sandbox.
