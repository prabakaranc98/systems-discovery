# CD²: a workbench for causal and dynamics discovery

**CD²** (causal discovery × dynamics discovery) is a **workbench, not a benchmark**. LLM agents work out how a system works from its time series: **which variables drive which** (a causal graph) and **the equations that drive them**. They are scored against a truth they never see. A **meta-loop** reads the agents' traces and improves their setup, generation by generation. Every step is an experiment with its prediction written first.

![How CD² got here](docs/figures/journey.svg)

Where it stands now: [Status](#status). How the agent's hypotheses are checked, and what that found: [How we check hypotheses](#how-we-check-hypotheses-generation-and-testing).

## What we are trying to do

| Term | Meaning here |
|---|---|
| **Discovery loop** | One agent studies one system in a sandbox: bash, Python, the data, and four actions (record a lab-notebook entry, check its own model, submit). Two episodes of 20 turns |
| **Causal graph** | Which variable's past changes which variable's future. Scored by AUROC against the true graph |
| **Equations** | Each variable's rate of change as a sum of terms (`x1^3`, `x1*x2`, `sin(a - b)`). Scored by which true terms were found and which spurious ones added |
| **Truth-free feedback** | The agent sees only validation R² (one-step prediction). The truth stays with the evaluator |
| **Self-verification** | The agent records hypotheses with pre-registered criteria and verdicts. We check whether its "supported" and "refuted" are actually true |
| **Causal checks** | Tests a model can fail even when it predicts well: push a variable and compare the response with the true system (interventions); predict gene knockouts (DREAM4); forecast six months ahead (ENSO) |
| **Identifiability** | Whether the data can decide the question at all. Some links are undecidable from the data given ([IDENTIFIABILITY.md](docs/IDENTIFIABILITY.md)) |
| **Meta-loop** | An analyst agent reads a generation's records and proposes changes to the agent's setup. Its own predictions are scored |
| **Training, selection and test systems** | The analyst learns from training systems; the search selects on selection systems; test systems are used once, at the end |
| **Discovery** | A new method or claim that beats the best *known* one on a criterion set in advance ([DISCOVERY.md](docs/DISCOVERY.md)). None yet |

## The systems

![The systems and their true graphs](results/systems/systems_graphs.svg)

| System | What | Truth | What makes it hard |
|---|---|---|---|
| particles | 4 particles in double wells, springs, noise (simulated) | full | the cubic restoring force |
| grid | 5-bus power network, swing equation (simulated) | full | sin(φ) ≈ φ for small swings: the nonlinearity is hard to identify |
| EV | real drives of 3 electric vehicles (VED) | physics labels | hidden drivers: road grade, wind, the driver |
| biology | DREAM4 10-gene network, 21 points per series | gold standard + knockouts | very little data |
| climate | El Niño from NOAA's original files | theory labels | monthly means; few events; the model may recall the theory |
| chain3, fhn2, lorenz3 | defined only by their equations, neutral names | full | recall-free by construction |
| chain4-hidden, fhn3-weak | **task files**, no code ([TASKS.md](docs/TASKS.md)) | full | a hidden mediator (Granger 0.62); weak couplings, short recordings |

## What the agents discovered

The graphs gpt-6-sol identified (C004), against the truth:

![Identified graphs](results/figures/graphs_c004-sol.svg)

The equations it wrote, against the true ones (selected rows; full tables in [results/solutions/](results/solutions/c004-sol.md)):

| System | Equation | Term | True | Found |
|---|---|---|---|---|
| particles | d v1/dt | x1³ | −4.0 | −3.93 |
| | | x1 | 3.7 | 3.61 |
| | | v1 (damping) | −0.5 | −0.55 |
| | | x2 (spring to the neighbour) | 0.3 | 0.32 |
| | | constant, x1² | – | 0.007, −0.017 (spurious, small) |
| grid | d w2/dt | constant (power) | −0.5 | −0.47 |
| | | w2 (damping) | −0.4 | −0.56 |
| | | sin(φ2), sin(φ2 − φ3), sin(φ2 − φ4) | −2.0 each | −1.97, −2.07, −1.87 |
| | d φ2/dt | w2, w1 | 1, −1 | 1, −1 |

The identified systems, simulated and scored against baselines:

![Identified systems simulated](results/figures/sims_c004-sol.svg)

- **particles:** the discovered model tracks the true dynamics (error 0.02 SD at 10 steps; VAR(1) 0.57);
- **grid:** right, but linear does almost as well: the identifiability limit;
- **climate:** equal to VAR(1) at every lead;
- **biology:** no knockout effect predicted at all (a curve fit, not a mechanism);
- **EV:** the one-step fit is mostly persistence.

## How we check hypotheses: generation and testing

A study is a chain of hypotheses, and it can go wrong in two places: the agent proposes the wrong hypotheses (**generation**), or its tests cannot tell right claims from wrong (**testing**). Both are scored from the lab notebook, replayed in the order it was written, at no cost ([results/HYPOTHESES.md](results/HYPOTHESES.md); `csd hypotheses`).

![How each hypothesis is checked](docs/figures/hypothesis_checks.svg)

| Question | Measure | Fully observed (197 studies) | Hidden variable (43) |
|---|---|---|---|
| Are the claims right before any test? | edge claims right, against chance | 76% (chance 37%) | 30% (chance 27%) |
| Are the true links proposed at all? | true links ever claimed | 54% | 92% |
| Is generation two-sided? | claims that a link is absent | 6% | 3% |
| Do the tests keep right claims? | right claims supported | 85% | 88% |
| Do the tests catch wrong claims? | wrong claims refuted | 30% | 34% |
| Does testing improve on the claims? | decisions right, minus the same claims untested | **−0.06** [−0.10, −0.01] | **+0.18** [+0.12, +0.25] |
| How much is wasted? | never tested · never decided · re-claims a settled pair | 6% · 8% · 13% | 3% · 22% · 10% |

![Does testing improve on the claims?](results/figures/hypothesis_testing.svg)

**What it shows:**
- **Generation is the stronger half, testing the weaker.** On fully observed systems, three in four claims are right before any test, twice chance. But the tests support 70% of the wrong claims and refute 15% of the right ones, so the decisions end up *less* accurate than the untested claims.
- **Why wrong claims pass.**
  - On fully observed systems, 58% are *indirect* links: x drives y only through another observed variable. The test asks whether x helps predict y, which is true; the claim is a direct link, which is false. The test answers a weaker question than the claim asks.
  - With a hidden variable, 96% of the wrongly supported links have no observed path at all: the hidden-cause trap ([#1](https://github.com/prabakaranc98/systems-discovery/issues/1)).
- **Generation is one-sided.** 94% of claims say a link exists.
  - Within systems, studies that also claim absence decide more accurately (+0.19 [+0.03, +0.31]).
  - The "rivals" the agent records do not help (−0.25), because they rarely compete on the same pair: only 1% of pairs are claimed both ways.
- **Setups differ mostly in their tests:**
  - **Sol** refutes 6 of 6 wrong claims, and 94% of its decisions are right.
  - **Meta-loop generation 1** is the one Luna setup where testing clearly helps (+0.10).
  - **0.3 and 0.4** lose 0.17–0.18 to their tests.
- **The gains come in the first 4–6 tests,** then flatten; the agent does not get more accurate as a study goes on.

**How to improve it** ([#23](https://github.com/prabakaranc98/systems-discovery/issues/23), [#24](https://github.com/prabakaranc98/systems-discovery/issues/24)). Each item is a candidate experiment. The references are known from memory and not yet re-read for this.

Evaluating generated hypotheses against a truth is still open in the field: most work on LLM hypothesis generation is judged by models or experts. With simulated truth, the two halves can be measured apart. Whether the fixes below work is our own question to test.

1. **A test must be able to fail the claim it decides** (strong inference: Platt 1964; Chamberlin 1890).
   - A direct-link claim records its competitors as hypotheses: "only through another variable", and "no link".
   - A test counts as deciding only if it could have supported either.
   - This is a goal for the interface, not a method. It targets the indirect links and the hidden-cause trap together ([#1](https://github.com/prabakaranc98/systems-discovery/issues/1), [#20](https://github.com/prabakaranc98/systems-discovery/issues/20)).
2. **Negative controls** (Lipsitch et al. 2010). Each test is also run where the answer is known to be "no". A test that supports everything then shows itself, with no truth needed, on any task.
3. **No re-deciding a settled pair** unless it is a declared replication. The `record` tool would flag these; today 13% of edge hypotheses do it, and studies that do decide less accurately (−0.18). Free to build ([#24](https://github.com/prabakaranc98/systems-discovery/issues/24)).
4. **The meta-loop sees this now:**
   - its evidence pack has a generation line and a test line for each training study;
   - it can predict four new tracked measures, and be scored on them: *claims right before testing*, *claims asserting absence*, *wrong claims refuted*, *testing adds*.

## How a study explores: hypothesis trees

Each study's hypotheses as a tree: the question at the top, refinements under their parent. Numbers are the order the agent made them; filled means supported, open means refuted, a square is episode 2, and a green ring means its edge claims were true.

![Hypothesis trees](results/figures/hypothesis_trees.svg)

- **EV:** 9 hypotheses in 5 independent roots, 4 never tested. The agent proposes combinations faster than it settles them.
- **Biology:** one deep chain of prediction hypotheses that never tests an edge.
- **Grid:** two roots, refined into tested claims that were true.

Without a defined traversal, cost grows with every branch. The policy (finish before branching, decide the most uncertain first, deepen only on surprise, a budget per branch; and successive halving for the meta-search) is in [docs/SEARCH.md §5](docs/SEARCH.md#5-traversal-how-to-spend-a-budget-on-a-tree).

## How far to trust it

| Check | What it tests | Result so far |
|---|---|---|
| Supported claims true | when the agent says "supported", is the edge real? | 91–100% (0.3, 0.4; guessing 29%) |
| Refuted claims false | when it says "refuted", is the edge absent? | 18–23% (0.3, 0.4); the meta-loop raised it to 94% in one generation, then lost it |
| Testing improves on the claims | are decisions more accurate than the same claims untested? | no on fully observed systems (−0.06 [−0.10, −0.01]); yes with a hidden variable (+0.18). Sol about even at 94% ([HYPOTHESES.md](results/HYPOTHESES.md)) |
| Scripts reproduce | the harness re-runs every recorded script | 100% under 0.3 and 0.4; 80% under 0.2 |
| Interventions | push a variable; compare the response with the true system | particles: 0.84–0.99 (VAR(1) 0.30); grid: linear is as good |
| Knockouts | predict DREAM4's measured knockout effects | 0.00–0.39: weak |
| Prediction against intervention | does validation R² pick the causally right model? | often not: 0.0001 R² apart, 0.10 apart under intervention |
| Leakage and recall | held-out data and answers kept out; recall-free systems | no leaks found ([HARNESS_AUDIT.md](results/HARNESS_AUDIT.md)) |
| Replicate noise | two runs of the same setup | differ by 0.12 graph AUROC on average: smaller differences are not claimed |

Every fresh-start setup on the same measures, with 95% intervals ([EVALUATION.md](results/EVALUATION.md)):

![Evaluation with intervals](results/figures/evaluation.svg)

## How it improves

Improvement happens at three levels, each measured:
1. **Within a study, episode by episode.** The agent's own notebook is rendered back as the state brief and agenda (0.4). Episodes now build on each other (0.2 → 1.5 refinements per study), but the best answer rarely changes after episode 1.
2. **Across generations (meta-loop v1).** An analyst rewrites the setup from the traces. It fixed real failures (refutations 23% → 94% correct), but without selection the gains were not kept: a frontier of trade-offs, not a ladder.
3. **Across a search (meta-search v2, E012).**
   - An archive with noise-aware Pareto selection; single-change children; training, selection and test systems kept apart; goals, not method recipes.
   - It now behaves as specified: nothing is lost, no child is longer or more prescriptive than its parent, and every cited fact checks out.
   - But it cannot improve yet, because its selection systems were too easy (every setup at the ceiling). The task files with headroom (chain4-hidden) are the next selection set.

![Generations](results/figures/generations.svg)

![The discovery loop inside the meta-loop](docs/figures/meta_loop.svg)

**How the two loops fit together.**
- **Discovery loop:** an agent (gpt-6-luna) studies one system in a sandbox, by a protocol, and sees only its workspace and validation R².
- **Meta-loop:** after each generation of studies, an analyst (gpt-6-sol) reads the training systems' records and rewrites the agent's setup. Held-out systems judge.
- **The table:** who can see which data. Details: [docs/META-LOOP.md](docs/META-LOOP.md).

## Where to look

| Page | What it shows | Rebuilt by |
|---|---|---|
| [results/HYPOTHESES.md](results/HYPOTHESES.md) | **How the agent generates and tests hypotheses:** each hypothesis scored when made (right before testing, one-sided or not, wasted or not) and each test on whether it separates right claims from wrong; direction over a study; which signals without truth track the truth | `csd hypotheses` |
| [results/EVALUATION.md](results/EVALUATION.md) | **Is it better than before?** Every fresh-start condition (0.2, 0.3, 0.4, meta-loop generations, Sol) on the same measures, with 95% intervals | `csd evaluate` |
| [results/HARNESS_AUDIT.md](results/HARNESS_AUDIT.md) | **The whole setup, audited:** task definitions (leakage, completeness), tools (use, failures), protocol rules (how often each fires), prompts (growth), runtime (turn budget, context growth, refusals), evaluation (truth, precision), and the meta-loop's own track record | `csd harness-audit` |
| [results/GENERATIONS.md](results/GENERATIONS.md) | **The meta-loop:** generation by generation, what the analyst (gpt-6-sol) changed and how the discovery agent (gpt-6-luna) did on training and held-out systems | `csd generations` |
| [results/DASHBOARD.md](results/DASHBOARD.md) | All studies: progress across conditions, outcomes against baselines, prediction against intervention, reasoning quality, episode over episode, one study turn by turn | `csd dashboard` |
| [results/solutions/](results/solutions/) | What a campaign found: the identified graphs against the truth, the identified systems simulated against baselines, each study's path through its hypothesis tree, every equation term | `csd solutions --campaign …` |
| [results/SYSTEMS.md](results/SYSTEMS.md) | The systems: definitions, true graphs, a first look at the data | `csd systems` |
| [results/OBSERVABILITY.md](results/OBSERVABILITY.md) | **Everything recorded, at every level:** one event log (about 15,700 events) from single tool calls through turns, studies, campaigns, analyst calls and search decisions, plus every study's raw trace, in git; schema and example queries | `csd observe` |
| [Issues](https://github.com/prabakaranc98/systems-discovery/issues) | **Open gaps and to-dos**, each with its evidence, a proposed fix, its cost and a "done when"; labelled by track, area, cost and decision | GitHub |
| [docs/FIGURES.md](docs/FIGURES.md) | **Figures that read on a phone:** the rules, the block style for diagrams, and `csd figlint`, which measures each figure's text as rendered | `csd figlint` |
| [docs/sessions/](docs/sessions/2026-12-06.md) | **Session handoffs:** what was built, what was learned, the state, decisions, mistakes, spend, and where to pick up | by hand |
| [docs/TIERS.md](docs/TIERS.md) | **The ladder:** tier 0 (linear) to tier 5 (frontier), what each adds, the bar to pass, and status. Tier 1 is mostly passed; **tier 2 (hidden variables) is next** | by hand |
| [docs/PROGRAM.md](docs/PROGRAM.md) | **The ongoing programme:** four tracks (hard and messy; lean; trace-driven improvement; references), the guards against leakage and overfitting, the unit of work, a costed backlog, a reading map | by hand |
| [docs/PROCESS.md](docs/PROCESS.md) | **How an experiment is run:** free checks first (power, headroom, mechanics, pilot), then a budgeted run within the project cap; where the first $19 went; what the next dollar is for | by hand |
| [docs/TASKS.md](docs/TASKS.md) | **Any task is a file:** a CSV of recordings or equations to simulate, with optional truth; `csd task new`, `csd task lint` | by hand |
| [results/studies/TRACES.md](results/studies/TRACES.md) | How the loop behaves: continuity between episodes, where calls go, refusals, checks | `csd traces` |
| [experiments/](experiments/README.md) | One card per experiment, prediction written before the run | by hand |
| [docs/META-LOOP-SPEC.md](docs/META-LOOP-SPEC.md) | **How the meta-loop should behave:** 12 properties with checks; the 14 gaps v1 had, with evidence (noise, no selection, bias drift, no innovation); what v2 fixes; what needs your decision | by hand |
| [results/metasearch/m001/REPORT.md](results/metasearch/m001/REPORT.md) | Meta-search v2: the archive, the Pareto front, each child's single change and its scored prediction, test-system results | `csd metasearch` |
| [docs/SEARCH.md](docs/SEARCH.md) | How the meta-loop should search: reference architectures (FunSearch, AlphaEvolve, ShinkaEvolve, MAP-Elites, Darwin and Huxley Gödel machines, ADAS, OPRO, GEPA) part by part, and the ablations that show which parts matter | by hand |
| [docs/META-LOOP.md](docs/META-LOOP.md) | How the two loops work: what the analyst reads and decides, how a generation is applied, checkpoints, reviews of the analyst's feedback, changes waiting for your approval | by hand |

## Status

**Status, 2026-12-06**, by the four levels of [docs/DISCOVERY.md](docs/DISCOVERY.md):
- **Implementation works.** 244 agent studies, in parallel, each audited; $21.89 in total (gpt-6-luna $12.51, gpt-6-sol $9.38 including the analyst), under a project cap of $24.03 ([PROCESS.md](docs/PROCESS.md)). Every paid run is gated by free checks, and Luna runs both loops (D-018).
- **Verifiability improved; discovery did not, yet.** Since 0.3 the agent's supported claims are measurably true (about 0.9) and its scripts reproduce. But the simplest setup, the 0.2 lab notebook, still has the best held-out graph AUROC (0.95; [EVALUATION.md](results/EVALUATION.md)), and that score may partly reflect recall of textbook ENSO.
- **The meta-loop now evaluates the whole setup.** From generation 3 it reads the setup audit, the archive and its own track record. It judges every component and names six of seven limits as needing code, not prompt text: turn budget, tools, refusal friction, evaluation noise, its own selection. It chose generation 1 as parent and cut the prompt by 29%.
- **The meta-loop helps locally but keeps nothing.** An analyst (gpt-6-sol) reads each generation's traces and rewrites the agent's (gpt-6-luna) setup. Generation 1: refutations 23% → 94% correct, held-out AUROC 0.73 → 0.89. Generation 2 lost part of that: there is no selection, so every generation becomes the parent. Next: an archive with selection ([docs/SEARCH.md](docs/SEARCH.md), E011).
- **Discovery quality is measured** against the truth, interventions and knockouts. Particles is a clear win over linear models; climate equals VAR(1); biology is not identified by anyone.
- **Meta-search v2 behaves as specified but cannot improve yet** (E012): its selection systems sat at the ceiling, so it had almost nothing to select on. One child beat its parent beyond noise, and it did not transfer to the test systems.
- **Hidden variables are the main weakness** (E013–E015): in 31 of 33 studies on the hidden-variable tasks the agent supported a link that only a hidden cause explains, while naming that cause itself. Neither the 0.5 rules (E014) nor separate claim levels (E015; graph +0.09, not established) fixed it.
- **Testing is the weak half of the agent's reasoning** (2026-12-06, [HYPOTHESES.md](results/HYPOTHESES.md)): 76% of its claims are right before any test, but its tests support 70% of the wrong ones, mostly indirect links, so on fully observed systems testing lowers accuracy (−0.06 [−0.10, −0.01]).
- **Any task is now a file** ([docs/TASKS.md](docs/TASKS.md)): a CSV of recordings or equations to simulate, with optional truth. Both loops take it without code changes. Per task, the agent gets general affordances only; the method cards are off by default (D-017).
- **Frontier: none yet.** Nothing beats the best *known* method on a pre-declared criterion. Candidates are in DISCOVERY.md for you to choose.

## Quick start

```bash
uv sync                                    # environment
cp .env.example .env                       # add OPENAI_API_KEY (or OPENROUTER_API_KEY)
uv run pytest -q                           # 45 tests: tasks, checks, gate, confinement, protocols, campaigns, meta-search, figures
uv run csd baselines --config configs/tier0-hard.toml              # no LLM, no cost
uv run csd tune      --config configs/tier0-hard.toml              # the tuned baseline
uv run csd loop      --config configs/tier0-hard.toml --exp E00N   # program-edit harness
uv run csd agent     --config configs/tier0-hard.toml --exp E00N   # agent harness
uv run csd compare                                                 # every run side by side
uv run csd study     --system climate --exp E00N                    # one agent study (particles|grid|ev|biology|climate)
uv run csd campaign  --config configs/campaigns/c003-five-systems-fresh.toml   # many studies in parallel (--dry-run: commands)
uv run csd audit                                                   # how each study's agent worked and reasoned
uv run csd implications                                            # interventions and knockouts for every submission
uv run csd dashboard                                               # results/DASHBOARD.md
uv run csd task new my-task --csv data.csv                         # any dataset becomes a task file; then: csd task lint my-task
uv run csd cost --headroom chain4-hidden,common-cause             # spend, caps, power, headroom: free
uv run csd metasearch --config configs/metasearch/m002.toml --estimate  # meta-search v2: cost first; without --estimate it runs
uv run csd hypotheses                                             # how hypotheses are generated and tested (free)
uv run csd diagrams && uv run csd figlint README.md               # redraw the diagrams; check every figure is readable
uv run --group analysis python -I -m csd.systems.ev build "$(pwd)"  # build the EV data (downloads under data/external/ved/raw)
uv run --group analysis python notebooks/build_01_three_systems.py  # rebuild and run the three-systems notebook
```

Each run writes its record, trace, assessment and figures automatically. Other commands: `diagram`, `data`, `trace`, `assess`, `snapshots`, `report`.

## Project map

| Document | What it holds |
|---|---|
| [docs/FIGURES.md](docs/FIGURES.md) | How figures are made readable on a phone and a desktop: sizes, type, layout, colour, dark theme, the block style for diagrams, and the check |
| [docs/DESIGN.md](docs/DESIGN.md) | The design: principles, components, one episode, the study protocol (§4b), feedback, the gate, evaluation, confinement, versioning, roadmap, frameworks (§15) |
| [docs/IDENTIFIABILITY.md](docs/IDENTIFIABILITY.md) · [docs/TASKS.md](docs/TASKS.md) | What the data can decide, and the testable implications scored · how a task is written and checked |
| [docs/DISCOVERY.md](docs/DISCOVERY.md) | **What counts as a discovery:** four levels (implementation, search, discovery quality, frontier), the controls a frontier claim must pass, honest status, candidate frontiers, the frontier ledger |
| [docs/AUTONOMY.md](docs/AUTONOMY.md) | Discovery, not vibe coding: where CD² sits beside agent loops and Gödel machines, with evidence |
| [results/DASHBOARD.md](results/DASHBOARD.md) · [results/campaigns/](results/campaigns/) | Figures of outcomes, implications, reasoning and graph evolution · campaign reports |
| [experiments/](experiments/) | One card per experiment: question, hypothesis written first, result, interpretation |
| [results/](results/) | `COMPARE.md` (all runs), `RESULTS.md`, `traces/` (episode by episode), `assessments/` (four dimensions), `figures/` |
| [DECISIONS.md](DECISIONS.md) · [CHANGELOG.md](CHANGELOG.md) · [EVAL.md](EVAL.md) | Decisions and why · harness versions · pass bars |
| [data/README.md](data/README.md) · [docs/prior-art.md](docs/prior-art.md) | Data and provenance · related work |

## Research frame

| Field | Content |
|---|---|
| Frontier question | Can LLM-guided search discover how a kind of system works, both its causal structure and its dynamics, well enough to beat general-purpose methods and expert tuning on held-out systems, and to predict behavior the data never showed? |
| Path | Tier 0 causal, linear ✅ → tier 1 dynamical, nonlinear (graph and equations) → real data (CausalRivers; physical testbeds) → transfer |
| The real problem, and who uses the output | _Yours to write._ |
| At scale | _Yours to write._ |
| Done when | Held-out and transfer numbers against the tuned baseline; the winning program read and every change ablated; post-mortem written |

## Programme

An ongoing programme, not a sprint ([docs/PROGRAM.md](docs/PROGRAM.md)). It has four tracks:
- **A. Hard and messy:** hidden variables, little data, real data. The weakest cases now, so the most room to improve.
- **B. Lean:** keep only what earns its keep, by ablation.
- **C. Trace-driven improvement:** the meta-loop, judged on systems it never tuned on.
- **D. References:** a reading map, each work marked read or unread.

Every unit is one question, one change, one evaluation and one decision, with free checks first ([PROCESS.md](docs/PROCESS.md)). A guard list keeps it free of leakage and overfitting. The backlog is ordered and costed.

## Executive summary (your words, at each milestone)

_Not yet._

## Post-mortem

_Not yet._

## History and log

<details>
<summary><b>Tier 0 and the first studies</b>: the program-evolution loop, the gate, the first agent studies (E001–E011), baselines</summary>

### Tier 0: the first discovery loop

![One episode of the discovery loop](docs/figures/loop.svg)

One episode: the proposer writes a program, which is screened on the search systems, then gated on validation systems. Only accepted programs become parents.

### What the workbench provides

| Part | What it gives you | Status |
|---|---|---|
| Systems with known truth | Configurable systems with their true graphs (and, for dynamics, true equations); search, validation and held-out splits; frozen datasets | ✅ tier 0 (linear causal motifs); ◻ tier 1 (nonlinear dynamics) |
| Two discovery harnesses | A program editor (no tools) and an agent with sandboxed bash, notes and a meter | ✅ |
| Evaluator and gate | Sandboxed hard checks; a screen on search; a statistical gate on validation | ✅ |
| Baselines | Granger family, PCMCI-style, Lasso-Granger, grid-tuned Granger | ✅ causal; ◻ dynamics (VAR, SINDy, true model) |
| Assessment | Accuracy with intervals, theory adherence, verifiability, explainability; verdicts against the seed and the tuned baseline | ✅ causal; ◻ dynamics |
| Records | Version stamps, experiment cards, traces with hypothesis trees, `csd compare`, a changelog | ✅ |
| Figures | SVGs in the pracha.me house style (pencil, ink, one wash, one accent; follows night) | ✅ |

### At a glance

| Question | Answer so far |
|---|---|
| What gets discovered? | **Causal:** a program `discover(X, max_lag) → S` that ranks which series cause which ✅. **Dynamical:** a program that recovers the equations (coefficients, lags, signs) and forecasts from new initial conditions ◻, on every tier |
| How is it judged? | Held-out AUROC with 95% intervals, against the seed and a grid-tuned baseline, plus theory, verifiability and explainability ([DESIGN §7](docs/DESIGN.md#7-evaluation)) |
| What was found? | **Subtract the reverse-direction Granger score.** Found independently in 5 of 6 runs. Held-out +0.009 to +0.028 over the seed. It ties the tuned baseline and lets unrelated series into the graph more often |
| Does the gate work? | Yes. Without it (E001): +0.004. With it (E002): every run +0.009 or more, and 8 search-only gains rejected on validation |
| How does it keep improving? | Loops at six time scales: within a run (the gate), across episodes (notes), across runs (champion ratchet, skills library), across harness versions (fixed benchmark suite and `csd compare`), across tiers (curriculum). See [DESIGN §13](docs/DESIGN.md#13-improving-over-time) |
| Do tools help? | Not yet. The agent with bash (E003) got fewer proposals accepted (7% vs 17%) and gained about the same, at 1.5× the cost, with a cheap model |

### Results

<!-- RESULTS:START -->
Held-out AUROC on `tier0-hard`: seed 0.839, **tuned Granger 0.849 (the bar)**. Every run side by side: [results/COMPARE.md](results/COMPARE.md).

| Experiment | Harness | Runs | Accepted / proposed | Best − seed, held-out | Against the tuned baseline | Verdict |
|---|---|---|---|---|---|---|
| [E001](experiments/E001-first-loop-tier0-hard.md) | program-edit 0.1, no gate | 1 | – | +0.004 | ties | Inconclusive; over-fitted to search |
| [E002](experiments/E002-repeatability.md) | program-edit 0.2, gate | 3 | 6 / 36 | +0.009, +0.012, +0.026 | all tie | Gate works; prediction supported |
| [E003](experiments/E003-agent-tools.md) | agent-bash 0.3, gate | 2 | 1 / 15 | +0.000, **+0.028 [+0.004, +0.052]** | all tie | Tools did not help; prediction refuted |

**Three systems, both targets** ([E004](experiments/E004-three-systems-baselines.md), [notebook](notebooks/01_three_systems.ipynb)), baselines only (no LLM):

| System | Graph AUROC: Granger | Graph AUROC: implied by SINDy equations | SINDy terms recalled / precision | One-step R²: SINDy / VAR(1) |
|---|---|---|---|---|
| Particles in double wells (simulated) | 0.988 | 1.000 | 86% / 53% | 0.283 / 0.095 |
| Power grid, swing equation (simulated) | 1.000 | 0.913 | 77% / 43% | 0.281 / 0.300 |
| EVs, 404 real drives (VED) | 0.708 on physics-labeled pairs | – | – | – / 0.087 |

On held-out drives, the EV physics fits give a battery capacity of 61 Ah and an internal resistance of 0.095 Ω.

[The hypothesis tree of E002 run 3](results/figures/20261204-111604-tier0-hard-tree.svg) (figure, not redrawn):
- Each node is a program, placed under its parent.
- Ringed programs passed the gate.
- The green point is the run's best: a reverse-direction penalty, then time-reversal antisymmetry.
<!-- RESULTS:END -->

### Studies: five systems, agents at scale

An agent studies one system at a time, under a protocol, with truth-free feedback. Campaigns run many such studies in parallel. Full figures: [results/DASHBOARD.md](results/DASHBOARD.md). The systems and their data: [results/SYSTEMS.md](results/SYSTEMS.md).

![Progress across conditions](results/figures/dash_progress.svg)

Every study, per system, in the order the conditions ran: E005 free, E006 lab notebook, C001 pilot, C002 with inherited playbooks, C003 starting fresh. Only C003 measures what the agent discovers on its own.

| Experiment | Question | Result |
|---|---|---|
| [E005](experiments/E005-agent-studies-three-systems.md) | Can an agent recover graph and dynamics with truth-free feedback? | Yes on particles, grid and EV, at about $0.10 per system. Prediction picked padded equations |
| [E006](experiments/E006-structured-protocol.md) | Does a lab-notebook protocol beat free work? | No (1 of 4 systems better). Recording is not reasoning |
| [E007](experiments/E007-reasoning-discipline.md) | Are the agent's own verdicts true, under reasoning checks (0.3)? | **Supported claims: 93% true** (guessing 29%); all scripts reproduce. **Refutations: 82% wrong**, because small effects are taken for no effect. Under 0.3 the graph is worse on 4 of 5 systems: rigor up, reach down |
| [E008](experiments/E008-self-reference.md) | Does a self-referential harness (0.4: the record fed back, a `check` tool, existence tests) fix that? | Episodes now build on each other, but refutations stay wrong: the agent labels edge claims "prediction" to avoid existence tests |
| [E009](experiments/E009-model-capacity.md) | Is it a limit of the model? (gpt-6-sol against gpt-6-luna) | Partly: Sol keeps every supported claim true and recovers most reach, at 16× the cost |
| [E010](experiments/E010-meta-loop.md) | Can an analyst agent improve the loop across generations? | Partly. Each generation improves one or two measures and gives back others: gen-1 refutations 94% correct and held-out AUROC 0.89; gen-3 (holistic analyst, parent chosen from the archive) the best dynamics (0.49). None dominates gen-0. A Pareto front, not a ladder: selection is next. See [GENERATIONS.md](results/GENERATIONS.md) |
| [E011](experiments/E011-meta-search-selection.md) | Does selection matter in the meta-loop? | Planned: single lineage against a gated hill-climb against a Pareto archive ([SEARCH.md](docs/SEARCH.md)) |

What a discovery would have to be, and why none is claimed yet: [docs/DISCOVERY.md](docs/DISCOVERY.md).

### Two harnesses, one gate

| | `csd loop`: program-edit 0.2 | `csd agent`: agent-bash 0.3 (FreeHand-inspired) |
|---|---|---|
| Proposer | One LLM call per proposal; no tools | Several turns per episode, with tools |
| Tools | None | `bash` in the sandbox; `submit(program, parent, hypothesis, prediction)` |
| Memory | Prompt history | `notes.md` (reflection turn) and `results.jsonl` |
| Accepted when | It beats its parent on search, then on validation (one-sided lower bound above 0) | Same gate; the verdict comes back in the `submit` reply |
| Never sees | True graphs, held-out results, evaluator code | Same |

### Baselines (`tier0-hard`, held-out)

| Program | Score |
|---|---|
| Tuned Granger, grid-searched (the bar) | 0.849 |
| Seed, conditional Granger | 0.839 |
| Pairwise Granger | 0.837 |
| PCMCI-style (our implementation) | 0.806 |
| Lagged cross-correlation | 0.792 |
| Lasso-Granger | 0.789 |
| Chance | 0.495 |

</details>

<details>
<summary><b>Log</b>: harness and documentation changes, newest first</summary>

- **2026-12-06.** Hypothesis generation measured apart from testing; figures made readable on a phone (D-019).
  - **Generation and testing:**
    - `csd hypotheses` now scores each hypothesis when it is made (right before testing, against chance; one-sided or not; repeats and settled pairs) and each test on whether it separates right claims from wrong (sensitivity, specificity, what testing adds);
    - it classifies the wrong claims that pass (indirect, reversed, shared cause, no observed path);
    - the meta-loop's evidence pack and tracked measures include these.
  - **Figures:**
    - `csd figlint` measures every figure's text as rendered on a phone and a desktop, and a test keeps the README's figures above the bar;
    - `csd diagrams` redraws the diagrams as filled, rounded blocks;
    - all charts are 7.5 in wide with 11–14 pt text;
    - rules in [docs/FIGURES.md](docs/FIGURES.md).
  - **Faster:** studies can be built without simulating data (`build(..., data=False)`), so `csd hypotheses` takes seconds, not minutes.

Newest first. Experiments have their own cards; this log records harness and documentation changes.

- **2026-12-04.** The meta-loop specified, its gaps found, v2 built (E012).
  - **Spec and gaps:** [docs/META-LOOP-SPEC.md](docs/META-LOOP-SPEC.md), 12 properties and 14 gaps. Among them: replicate noise as large as the gains reported between generations; no selection; prompts drifting toward statistical recipes (0 → 10 method terms per 1000 words); agents using whatever the prompt names; no innovation beyond least squares on finite differences.
  - **New:**
    - `csd metasearch` (archive, noise-aware Pareto selection, single-change children, a three-way split of systems, fact check, length and "goals, not recipes" guards);
    - three recall-free systems defined by their equations (`chain3`, `fhn2`, `lorenz3`, neutral names);
    - a minimal seed prompt;
    - a method census in `csd harness-audit` (§8).

- **2026-12-04.** The meta-loop (D-016; E010).
  - **Commands:** `csd meta` (a gpt-6-sol analyst reads a generation's evidence pack and rewrites the gpt-6-luna agent's prompt); `csd generations` (lineage and scores).
  - **Harness:** agent-study 0.4 (self-reference: the state brief and agenda from the record, a truth-free `check` tool, existence tests).
  - **Views:** `csd traces` (loop behaviour); `csd solutions` (identified graphs, simulated systems against baselines, hypothesis-tree paths).
  - **Docs:** the architecture diagram ([docs/META-LOOP.md](docs/META-LOOP.md)) and "what to chase" ([docs/DISCOVERY.md](docs/DISCOVERY.md)).
  - **Fixed:**
    - two evidence-pack bugs that misled the analyst (numbers cut to 8 characters; refusals listed only up to six);
    - an analyst call lost to a field-name bug, now saved before parsing and recorded at worst case in the ledger.

- **2026-12-04.** Five systems at scale (D-014; E007).
  - **Climate** (ENSO) as the fifth system, from NOAA's original files.
  - **agent-study 0.3 to 0.3.2:**
    - reasoning checks;
    - refusals logged;
    - tool errors no longer fatal;
    - a warning before the step limit;
    - playbooks split into Strategy and Findings, with `--playbook none|strategy|full`.
  - **Commands:**
    - `csd campaign`: parallel studies;
    - `csd implications`: interventions and knockouts;
    - `csd dashboard` and `csd systems`: figures.
  - **Records:** per-study `trace.jsonl` (each model turn: tokens, cost, tool, refused or not); audits with a reasoning section.
  - **Docs:**
    - [IDENTIFIABILITY.md](docs/IDENTIFIABILITY.md), [TASKS.md](docs/TASKS.md), [AUTONOMY.md](docs/AUTONOMY.md), [DISCOVERY.md](docs/DISCOVERY.md);
    - DESIGN §15 (frameworks; D-015 proposed).
  - **Campaigns C001–C003:** 50 studies, $2.59. Findings:
    - playbooks were carrying answers between runs;
    - selection by prediction misses interventional errors;
    - the rigor–reach trade-off (E007).

- **2026-12-04.** Three systems, both targets (E004, no LLM). Added:
  - `src/csd/systems/`: particles, grid, ev, analysis;
  - the VED EV data (Apache-2.0);
  - `plotstyle.py`, the house style for matplotlib;
  - an executable notebook.

  Findings:
  - the grid has an identifiability limit (sin φ ≈ φ near equilibrium);
  - my EV physics labels were partly wrong (current → speed is the mechanism), and were corrected and flagged as not independent.

  Synthetic priors are deferred.
- **2026-12-04.** Framed as a workbench (D-012).
  - All figures redrawn in the pracha.me house style:
    - pencil for construction, ink for what is true;
    - one wash and one accent point;
    - Avenir Next type, square corners;
    - night values.
  - Removed em dashes from the docs.
  - Added O'Brien et al. (SINDy as causal discovery) to the prior art.
- **2026-12-04.** Both targets on every tier, starting with tier 0 (D-011). Added a concepts map (DESIGN §14) and the improvement loops (DESIGN §13).
- **2026-12-04.** Scope widened to causal **and** dynamical systems discovery (D-010). Tier 1 becomes nonlinear dynamical systems with known equations, scored on both targets.
- **2026-12-04.** Committed and pushed to `main`: https://github.com/prabakaranc98/systems-discovery (public).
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

</details>
