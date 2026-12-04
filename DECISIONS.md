# Decisions

One entry per decision, in order. Never edit an old entry: add a new one that supersedes it.

---

## D-001 — Use case: LLM-evolved causal discovery algorithms on CausalRivers (2026-12-03) · DRIVE step: <D/R/I/V/E>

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

## D-002 — Tier-0 inputs: standardized series only (2026-12-03) · DRIVE step: <D/R/I/V/E>

- **Context:** Programs need a fixed input. In simulated systems, raw variance grows along the causal order, so a program could score by sorting variances instead of using time (Reisach et al. 2021).
- **Options:** A. raw series; B. standardized series only; C. series plus metadata (names, coordinates).
- **Choice:** B for tier 0. Proposed by Claude and applied; yours to confirm. C is reopened for CausalRivers (tier 2).
- **Why:** It removes the variance artifact, and names are already anonymized. The control check (time-shuffled series) guards against any remaining marginal cue.
- **What would change it:** Real data where magnitude is itself causal information, such as river discharge growing downstream.
- **Outcome (filled in later):**

---

## D-005 — Proposer model and budget: gpt-6-luna, $0.25 per run (2026-12-03) · DRIVE step: <D/R/I/V/E>

- **Context:** You asked for a cheaper OpenAI model.
- **Options:** gpt-6-luna ($0.10 / $0.50 per 1M input / output tokens), gpt-5-nano ($0.05 / $0.40), gpt-5-mini ($0.25 / $2.00), gpt-4o-mini ($0.15 / $0.60). Prices from OpenAI's pricing page, read 2026-12-03; all four are available to the key.
- **Choice:** gpt-6-luna as `PROPOSER_MODEL_FAST`; no strong model yet. Budget $0.25 per run, capped by `MAX_USD_PER_RUN=5` in `.env`.
- **Why:** Your choice of a cheap model. gpt-6-luna is the newest of the cheapest tier.
- **What would change it:** The proposer stalls, or most of its programs are invalid. Then try a stronger model as an experiment arm.
- **Outcome (filled in later):**

---

## D-006 — Engine: our own minimal loop, not ShinkaEvolve (2026-12-03) · DRIVE step: <D/R/I/V/E>

- **Context:** The loop could be built here or taken from ShinkaEvolve, which accepts OpenRouter models.
- **Options:** A. own minimal loop (~150 lines, sequential); B. ShinkaEvolve (islands, async evaluation, novelty).
- **Choice:** A. Your instruction: "very minimal harness and the loop".
- **Why:** Every part is readable and checkable. The evaluator, the research core, is ours either way.
- **What would change it:** Runs that need parallel proposers and evaluators, or many hundreds of episodes.
- **Outcome (filled in later):**

---

## D-007 — Two tier-0 settings: `tier0` (sanity) and `tier0-hard` (headroom) (2026-12-03) · DRIVE step: <D/R/I/V/E>

- **Context:** On `tier0` (T=500, strong links) the seed, conditional Granger, already scores 1.000 on search and 0.996 held-out. A loop cannot improve on that.
- **Options:** A. keep tier 0 as a sanity check only; B. add a harder setting of the same systems; C. go straight to nonlinear tier 1.
- **Choice:** B, fixed **before** any loop run: `tier0-hard` (T=150, true links 0.1–0.3, hidden confounding 0.5–0.8, 8 seeds per system). There the seed scores 0.848 on search and 0.839 held-out. Proposed by Claude and applied; yours to confirm.
- **Why:** It keeps the textbook systems and gives the loop room to improve, with traps that now compete with true edges.
- **What would change it:** If `tier0-hard` is limited by noise (nothing can improve it), move to tier 1.
- **Outcome (filled in later):**

---

## D-008 — Confinement of LLM-written code (2026-12-03) · DRIVE step: <D/R/I/V/E>

- **Context:** You asked for the tools, filesystem and harness to be clearly confined. Before this, candidate code inherited the API key in its environment, and numpy could read or write any file.
- **Options:** A. static check only; B. static check, clean process and macOS seatbelt sandbox; C. a container for every evaluation.
- **Choice:** B, failing closed when no OS sandbox is available. The proposer itself has no tools.
- **Why:** It blocks the real escapes (reading `.env` or the project, writing outside the temp dir, network, starting programs, seeing keys, running forever) at low cost. `tests/test_confinement.py` proves each one is blocked.
- **What would change it:** Moving to Linux or a remote runner, which means a container (C). So would giving the proposer a shell, FreeHand-style: its commands would have to run inside this boundary, since FreeHand itself has no sandbox.
- **Outcome (filled in later):**

---

## D-009 — Agent harness inspired by FreeHand, on the Responses API (2026-12-04) · DRIVE step: <D/R/I/V/E>

- **Context:** You asked for the LLM to have bash and tools, with a harness inspired by FreeHand.
- **Options:** A. keep the program-edit harness only; B. a FreeHand-style agent (bash, persistent workspace and notes, meter) whose shell runs in the sandbox and whose only path to a score is `submit`; C. B without a sandbox, like FreeHand itself.
- **Choice:** B, added as a second harness (`csd agent`, agent-bash 0.2). The program-edit harness stays, so tools versus no tools can be compared.
- **Why:** It lets the agent test its own hypotheses (simulate systems, analyze data) while the evaluator stays out of reach. C would let LLM-run commands read `.env` and the project. gpt-6-luna accepts tools only through OpenAI's Responses API with reasoning on, so the agent uses that API; OpenRouter falls back to Chat Completions.
- **What would change it:** If the agent does not beat the program-edit harness at equal cost (E003), or if a stronger model is needed to use the tools well.
- **Outcome (filled in later):** Smoke test, not recorded: in 8 steps it explored the data, submitted twice (search 0.848 → 0.875 → 0.878), and 3 of the 6 predictions on its first submission came true.
