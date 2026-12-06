# Decisions

One entry per decision, in order. Never edit an old entry: add a new one that supersedes it.

---

## D-001: Use case: LLM-evolved causal discovery algorithms on CausalRivers (2026-12-03) · DRIVE step: <D/R/I/V/E>

- **Context:** The project moved from general "LLM-guided systems discovery" to one focused sprint that follows the AutoDiscoLS pattern: evolve a program for one recurring workload, scored by a check that involves no LLM.
- **Options:**
  - A. Lossless compression for one data source: a perfect byte-exact check and no prior work found, but it leaves the causal thread.
  - B. Causal discovery algorithms on CausalRivers: real ground truth and a built-in transfer test (Bavaria → eastern Germany), but more research than product.
  - C. A/B-test variance-reduction estimators: useful everywhere, but public data with pre-period metrics is uncertain, and InferenceEvolve is close.
  - D. Engineering solvers (power grid, control QPs): the safest choice and closest to Sakana, but the least different.
- **Choice:** B.
- **Why:** _Yours to write._ From the options as presented: it keeps the causal thread, it has real ground truth, and transfer to a second region can be tested.
- **What would change it:** AutoCause (arXiv 2608.00198) or other work already evolving structure-learning programs with LLMs; or CausalRivers ground truth (hydrological connectivity, lagged only) proving too coarse to separate methods.
- **Outcome (filled in later):**

---

## D-002: Tier-0 inputs: standardized series only (2026-12-03) · DRIVE step: <D/R/I/V/E>

- **Context:** Programs need a fixed input. In simulated systems, raw variance grows along the causal order, so a program could score by sorting variances instead of using time (Reisach et al. 2021).
- **Options:** A. raw series; B. standardized series only; C. series plus metadata (names, coordinates).
- **Choice:** B for tier 0. Proposed by Claude and applied; yours to confirm. C is reopened for CausalRivers (tier 2).
- **Why:** It removes the variance artifact, and names are already anonymized. The control check (time-shuffled series) guards against any remaining marginal cue.
- **What would change it:** Real data where magnitude is itself causal information, such as river discharge growing downstream.
- **Outcome (filled in later):**

---

## D-005: Proposer model and budget: gpt-6-luna, $0.25 per run (2026-12-03) · DRIVE step: <D/R/I/V/E>

- **Context:** You asked for a cheaper OpenAI model.
- **Options:** gpt-6-luna ($0.10 / $0.50 per 1M input / output tokens), gpt-5-nano ($0.05 / $0.40), gpt-5-mini ($0.25 / $2.00), gpt-4o-mini ($0.15 / $0.60). Prices from OpenAI's pricing page, read 2026-12-03; all four are available to the key.
- **Choice:** gpt-6-luna as `PROPOSER_MODEL_FAST`; no strong model yet. Budget $0.25 per run, capped by `MAX_USD_PER_RUN=5` in `.env`.
- **Why:** Your choice of a cheap model. gpt-6-luna is the newest of the cheapest tier.
- **What would change it:** The proposer stalls, or most of its programs are invalid. Then try a stronger model as an experiment arm.
- **Outcome (filled in later):**

---

## D-006: Engine: our own minimal loop, not ShinkaEvolve (2026-12-03) · DRIVE step: <D/R/I/V/E>

- **Context:** The loop could be built here or taken from ShinkaEvolve, which accepts OpenRouter models.
- **Options:** A. own minimal loop (~150 lines, sequential); B. ShinkaEvolve (islands, async evaluation, novelty).
- **Choice:** A. Your instruction: "very minimal harness and the loop".
- **Why:** Every part is readable and checkable. The evaluator, the research core, is ours either way.
- **What would change it:** Runs that need parallel proposers and evaluators, or many hundreds of episodes.
- **Outcome (filled in later):**

---

## D-007: Two tier-0 settings: `tier0` (sanity) and `tier0-hard` (headroom) (2026-12-03) · DRIVE step: <D/R/I/V/E>

- **Context:** On `tier0` (T=500, strong links) the seed, conditional Granger, already scores 1.000 on search and 0.996 held-out. A loop cannot improve on that.
- **Options:** A. keep tier 0 as a sanity check only; B. add a harder setting of the same systems; C. go straight to nonlinear tier 1.
- **Choice:** B, fixed **before** any loop run: `tier0-hard` (T=150, true links 0.1–0.3, hidden confounding 0.5–0.8, 8 seeds per system). There the seed scores 0.848 on search and 0.839 held-out. Proposed by Claude and applied; yours to confirm.
- **Why:** It keeps the textbook systems and gives the loop room to improve, with traps that now compete with true edges.
- **What would change it:** If `tier0-hard` is limited by noise (nothing can improve it), move to tier 1.
- **Outcome (filled in later):**

---

## D-008: Confinement of LLM-written code (2026-12-03) · DRIVE step: <D/R/I/V/E>

- **Context:** You asked for the tools, filesystem and harness to be clearly confined. Before this, candidate code inherited the API key in its environment, and numpy could read or write any file.
- **Options:** A. static check only; B. static check, clean process and macOS seatbelt sandbox; C. a container for every evaluation.
- **Choice:** B, failing closed when no OS sandbox is available. The proposer itself has no tools.
- **Why:** It blocks the real escapes (reading `.env` or the project, writing outside the temp dir, network, starting programs, seeing keys, running forever) at low cost. `tests/test_confinement.py` proves each one is blocked.
- **What would change it:** Moving to Linux or a remote runner, which means a container (C). So would giving the proposer a shell, FreeHand-style: its commands would have to run inside this boundary, since FreeHand itself has no sandbox.
- **Outcome (filled in later):**

---

## D-009: Agent harness inspired by FreeHand, on the Responses API (2026-12-04) · DRIVE step: <D/R/I/V/E>

- **Context:** You asked for the LLM to have bash and tools, with a harness inspired by FreeHand.
- **Options:** A. keep the program-edit harness only; B. a FreeHand-style agent (bash, persistent workspace and notes, meter) whose shell runs in the sandbox and whose only path to a score is `submit`; C. B without a sandbox, like FreeHand itself.
- **Choice:** B, added as a second harness (`csd agent`, agent-bash 0.2). The program-edit harness stays, so tools versus no tools can be compared.
- **Why:** It lets the agent test its own hypotheses (simulate systems, analyze data) while the evaluator stays out of reach. C would let LLM-run commands read `.env` and the project. gpt-6-luna accepts tools only through OpenAI's Responses API with reasoning on, so the agent uses that API; OpenRouter falls back to Chat Completions.
- **What would change it:** If the agent does not beat the program-edit harness at equal cost (E003), or if a stronger model is needed to use the tools well.
- **Outcome (filled in later):** Smoke test, not recorded: in 8 steps it explored the data, submitted twice (search 0.848 → 0.875 → 0.878), and 3 of the 6 predictions on its first submission came true.

---

## D-010: Scope: causal and dynamical systems discovery (2026-12-04) · DRIVE step: <D/R/I/V/E>

- **Context:** Tier 0 (linear causal motifs) is done. You set the scope as systems discovery with two targets: causal systems and dynamical systems.
- **Options:** A. causal structure only (as so far); B. dynamics only (equations and forecasting, as in SINDy or LLM-SR); C. both, on the same systems.
- **Choice:** C, your direction. A system is x_{t+1} = f(x_t) + noise. **Causal discovery** recovers the dependency graph of f, which variables drive which. **Dynamical discovery** recovers f itself: its equations, and forecasts from new initial conditions and under interventions. The graph is the sparsity pattern of f, so one set of systems serves both.
- **Why:** Tier 0 showed linear causal motifs are close to solved by tuned Granger. Nonlinear dynamical systems are where both targets get hard, and where a discovered mechanism can be checked by predicting behavior the data never showed.
- **What would change it:** If programs that score well on one target score badly on the other, keep the two as separate tracks with separate gates.
- **Outcome (filled in later):**

---

## D-011: Both targets on every tier, starting with tier 0 (2026-12-04) · DRIVE step: <D/R/I/V/E>

- **Context:** D-010 placed the dynamical target in tier 1. You pointed out that the current time-series systems support both targets too.
- **Choice:** Score causal and dynamical discovery on every tier. Tier 0's systems are linear dynamical systems, x_t = Σ A_l x_{t−l} + e_t. There the dynamical target means recovering the coefficients (lag, sign, size) and forecasting from new initial conditions, with the true model as the ceiling. Tier 1 adds nonlinear systems.
- **Why:** The same systems then teach causal inference, system dynamics and the statistics that join them, and tier 0 becomes a clean, cheap testbed for the dynamical contract before nonlinear systems.
- **What would change it:** If the dynamical target on linear systems is trivially solved by a fitted VAR, keep it as a sanity check only and move the dynamical work to tier 1.
- **Outcome (filled in later):**

---

## D-012: A workbench for LLM-guided discovery, figures in the house style (2026-12-04) · DRIVE step: <D/R/I/V/E>

- **Context:** You set the aim: a workbench for causal inference and system dynamics with LLM-guided discovery, for science. You also asked for diagrams and figures in the pracha.me design.
- **Choice:**
  - **Framing.** The project is presented as a workbench with seven parts:
    - systems with known truth;
    - two harnesses;
    - the evaluator and gate;
    - baselines;
    - the assessment;
    - records;
    - figures.

    Each part is marked built or planned, without claims beyond what is measured.
  - **Figures.** All are redrawn in the house style:
    - rules from `figures/FIGURES.md`: pencil, ink, at most one wash and one accent point, nothing overlaps, labels with a paper halo, square corners, follows night;
    - colours and type from pracha.me/design/: the greens, Avenir Next.
- **Why the greens are not used as categorical series colours:** the palette validator found fern and bark nearly indistinguishable for red-green colour vision (ΔE 2.2). That matches the house rule of ink data and one accent. Series are told apart by lightness, shape and line style, with legends and tables.
- **What would change it:** A design-system update that adds the six `--sys-*` system colours, with values that pass the colour-vision checks.
- **Outcome (filled in later):**

---

## D-013: CD², four systems, and a structured study protocol (2026-12-04) · DRIVE step: <D/R/I/V/E>

- **Context:** You named the workbench CD² (causal discovery × dynamics discovery). You added a biological system as the fourth, and asked that the discovery loop be a structured method, not vibe coding. The harness should hold a model, a prompt, tools (bash, scripts, tests, evaluation), offline references and no web. The work should be traceable, and should improve over time with budget, episodes, progress and decisions tracked.
- **Choice:**
  - **Fourth system:** DREAM4 in-silico 10-gene network 1, with a gold-standard graph and knockout and knockdown interventions (Bioconductor DREAM4 package, GPL; data kept out of git). Real chemostat predator–prey data (Blasius et al. 2020) is a candidate if it can be downloaded.
  - **agent-study 0.2,** a structured protocol:
    - `record` for observations, hypotheses (claim, prediction, test plan, parent), tests (script, result, verdict) and decisions;
    - `submit` refused before any test, and required to cite hypotheses;
    - method cards in `refs/`;
    - a playbook per system carried across runs, with every version kept;
    - `progress.json`.

    `--protocol free` keeps 0.1 for comparison.
  - **A task catalog per system** (`configs/tasks.toml`). Active: graph, equations, forecast. Next: constants, partial observation, interventions.
- **Why:** A protocol makes the agent's path from data to claim inspectable and comparable across runs. Truth-free feedback keeps discovery honest. Running both protocols on the same systems measures what the structure is worth (E006 against E005).
- **What would change it:** If the structured runs are no better than free ones, or are worse at equal budget, simplify the protocol (FreeHand's lesson: frontier models may need less structure).
- **Outcome (filled in later):**

## D-014: Climate as the fifth system, campaigns, and auditing the reasoning (2026-12-04) · DRIVE step: <D/R/I/V/E>

- **Context:** You picked climate and El Niño as the fifth system. You asked to check how well the LLM reads, cleans and analyses data, writes programs, and questions and verifies itself, rather than "a loop with tools". You asked for the system to run autonomously, at scale and in parallel, not as one person prompting. And you asked for identifiability and testable implications to be evaluated, not only accuracy.
- **Choice:**
  - **Climate (ENSO):** four NOAA monthly indices (Niño 3.4, warm water volume, 850 hPa west Pacific wind, SOI) from 1980. The agent gets the *original files* up to 2015 and must parse and clean them. Labels come from the recharge oscillator and Bjerknes feedback: 6 expected edges, 3 non-edges; theory, not ground truth. Also scored on Niño 3.4 six months ahead from 2016, against persistence and VAR(1).
  - **agent-study 0.3:** reasoning checks (CHANGELOG), and every refusal logged.
  - **`csd audit` reasoning section:** pre-registration, rivals, refinements after failure, replication, alternatives, refusals by reason, and self-verification accuracy against the truth.
  - **`csd campaign`:** systems × protocols × replicates run in parallel. The budget is enforced before start. Each study is reported and audited. `--dry-run` prints one command per study for any job runner. Playbooks are promoted by validation R² (truth-free).
  - **`csd implications`:** interventional R² (particles, grid) and DREAM4 knockouts (biology), for every submission, against VAR(1).
  - **`csd dashboard`:** outcomes, implications, reasoning and graph evolution as figures.
  - **Design notes:** [docs/IDENTIFIABILITY.md](docs/IDENTIFIABILITY.md) and [docs/TASKS.md](docs/TASKS.md).
- **Why:**
  - Prediction scores do not show whether claims are right. The truth is known for four systems, so the agent's own verdicts can be scored directly.
  - Interventions are the direct test of a causal model.
  - Campaigns make the agent's behaviour a distribution, not an anecdote.
- **What would change it:** If supported-claim accuracy is no better than guessing under 0.3, the checks are compliance, not reasoning. Then the next step is a different structure (D-015), not more guards.
- **Outcome (filled in later):**

## D-015 (proposed, yours to decide): LangGraph as one harness arm, not a rewrite (2026-12-04) · DRIVE step: <D/R/I/V/E>

- **Context:** You asked whether LangChain could bring structure and room to optimize. C001 showed the model filling every field of the single `record` tool, whatever the entry kind.
- **Proposal:**
  - Build agent-study 0.4-graph in LangGraph: one node per step, each with its own structured output, and the protocol as the graph's edges.
  - Keep 0.3 (guards on a free agent) as the control, and compare them in a campaign on the reasoning and implication measures.
  - Keep the sandbox, evaluator, audits and local traces ours.
  - Optimize prompts and playbooks (GEPA- or DSPy-style) only on systems held out from reporting. DESIGN §15 has the details.
- **Why:** Forced phases against free agents with guards is an open harness question. Answering it is worth more than adopting a framework for its own sake.
- **What would change it:** If per-kind tools inside the current harness give the same structure, the framework buys only checkpointing and provider portability.

## D-016: A meta-loop: an analyst agent improves the discovery loop by generations (2026-12-04) · DRIVE step: <D/R/I/V/E>

- **Context:** You asked for something that analyses the traces, reasoning and problems and feeds back, so the next generation improves: a meta-loop above the discovery loop, with generations tracked. Sol as the meta-loop, Luna for discovery, an extra $10–15 allowed. You also asked what to chase, and why the hypothesis trees stay shallow.
- **Choice:**
  - **`csd meta`.** gpt-6-sol reads a generation's evidence pack (training systems only, raw records) and returns a diagnosis and changes. Prompt changes are applied as the next generation; rule, tool and budget changes are listed for your approval.
  - **Training and held-out.** Particles, grid and biology are training systems; EV and climate are held out and judge every generation.
  - **What to chase**, in order: decided and verified claims, consequences that hold, breadth, prediction ([DISCOVERY.md](docs/DISCOVERY.md)).
  - **Model ledger** (`configs/budgets.toml`): gpt-6-sol may spend $20 in total, analyst calls included.
  - **Pages:** `csd generations` writes [results/GENERATIONS.md](results/GENERATIONS.md); the design is in [docs/META-LOOP.md](docs/META-LOOP.md).
- **Why:** The improvements from 0.2 to 0.4 came from a person reading traces. A system that improves itself must do the reading itself, and its improvements must transfer to systems it did not tune on.
- **What would change it:**
  - If generations improve on training but not held-out systems, the analyst is fitting these systems: hold out more, or shrink what it sees.
  - If prompts keep growing while results stall, move improvements from prompt text into code (rules and tools).
- **Outcome (filled in later):** E010.

## D-017: No method library for the agent; general affordances per task (2026-12-04) · DRIVE step: <D/R/I/V/E>

- **Context:** A library of methods harvested from earlier studies was proposed. You rejected it: it would overfit, and we want the agent to generalize. Per task, the agent should have only basic, useful tools: bash, scripting, a basic setup. Over generations, the system itself may keep what works.
- **Evidence it is right:**
  - playbooks carried earlier answers between runs (C002);
  - the method census shows agents use whatever they are given: p-values in 0–4% of studies until the 0.4 prompt asked for error control, then 60–80%.
  - Elsewhere: minimal harnesses (FreeHand; bash-only coding agents) generalize; the Darwin Gödel Machine keeps agent *tooling*, validated on held-out tasks, never task solutions; FunSearch and AlphaEvolve keep program databases within one problem only.
- **Choice:**
  - **Per task, general affordances only:** bash, Python (numpy, scipy), the data, and the interface (record, check, submit). No method cards, no playbook, no method recipes in the prompt.
  - **The method cards in `refs/`, hand-written by us, are a method library** and are turned off by default for new runs. They stay available behind a flag, for an ablation. This lands after M001 finishes, since changing the harness during a run would confound it.
  - **Across generations, the meta-level keeps an archive of setups** (prompts, rules, general tools), each kept only if it holds on systems it was not tuned on. Never solutions.
- **What would change it:** If agents without the cards do worse on held-out systems beyond noise, the cards carry general knowledge worth keeping. Test by ablation.

## D-018: Luna for both loops for now; a project budget cap (2026-12-04) · DRIVE step: <D/R/I/V/E>

- **Context:** $19.03 spent. You asked to stop burning money, to work in a structured way, and to use Luna for both the discovery loop and the meta-loop for now, so more experiments fit the budget, and to expand later.
- **Where the money went:** 46% on 10 gpt-6-sol studies (one replicate each); M001 $3.85, whose main finding was visible for free beforehand; arms of 10 studies, too small to resolve differences below about 0.13.
- **Choice:**
  - **gpt-6-luna** runs discovery (about $0.055 per study) **and** the analyst (about $0.003 per call); Sol is opt-in per experiment, with its own budget line.
  - **A project cap** in `configs/budgets.toml` ($20.00 now), checked by every paid command against spend so far plus the worst case.
  - **Free gates before any paid run** ([PROCESS.md](docs/PROCESS.md)): power, headroom (meta-search refuses selection systems at the ceiling), mechanics, a pilot.
  - **A per-study cap of $0.12 for Luna runs** (measured maximum $0.11).
- **What would change it:** If the Luna analyst's fact checks or prediction record fall clearly below Sol's (E010: 3 of 7 predictions held; 6 of 6 facts verified), use Sol for the analyst only, which is cheap.

---

## D-019: Figures sized for the page they are read on; diagrams as filled, rounded blocks (2026-12-06) · DRIVE step: <D/R/I/V/E>

- **Context:** You found the README's figures hard to read on a phone and on a desktop, and asked for a structured way to fix it, with filled blocks and rounded corners for the diagrams. Measured: all 12 README figures failed. GitHub shrinks an image to its column and never enlarges it, so figures 1,000–1,770 px wide with 8 pt labels showed their smallest text at 3.7–9.9 px on a desktop and their body text at 1.6–5.1 px on a phone.
- **Choice** (rules in [docs/FIGURES.md](docs/FIGURES.md)):
  - **Charts:** 7.5 in wide (720 px), body text 12 pt, nothing under 11 pt, at most two or three panels across; height grows instead of width.
  - **Diagrams:** filled blocks with rounded corners, tinted by role (agent, evaluator, data, meta-loop, check, focus), 16 px body text, at most three short lines per block. This replaces D-012's "square corners".
  - **Colour:** the house greens stay. Right against wrong uses the house green and a light orange, apart in lightness (dataviz validator: protan ΔE 20.4; green against rust failed at 0.5).
  - **Checked as numbers:** `csd figlint` measures each figure's text as rendered on a phone (360 px) and a desktop (840 px column). The test suite fails if a README figure falls below the bar.
- **What would change it:** GitHub rendering images at their natural size on phones, or a README that links figures instead of embedding them.
- **Outcome (filled in later):**
