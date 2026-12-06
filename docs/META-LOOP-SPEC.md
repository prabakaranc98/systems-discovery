# How the meta-loop should behave, where it did not, and what was fixed

The meta-loop is an optimizer over discovery setups, and like any optimizer it can be wrong in ways that look like progress. This note covers:
- §1: the properties a meta-loop must have, each with a check;
- §2: where v1 (E010, generations 1–3) violated them, with the evidence;
- §3: what v2 (`csd metasearch`, E012) fixes;
- §4: what is still open, including the parts that need your decisions.

## 1. The properties, and how each is checked

| # | Property | Why | Check |
|---|---|---|---|
| P1 | **Nothing is lost.** A setup that is not beaten beyond noise stays available as a parent | without it, gains are found and then discarded | the archive keeps every node; the front is recomputed each generation |
| P2 | **Improvement beyond noise** on systems the analyst never saw | a difference within replicate noise is not an improvement | child minus parent, with a bootstrap interval, against the noise margins measured from replicates |
| P3 | **Transfer** of what selection keeps to systems never used for selection | the meta-loop can overfit its selection systems as easily as its training systems | the front on test systems, run once, against the root |
| P4 | **Calibrated analyst:** its predicted effects come true more often than chance | a meta-loop whose predictions are noise is a random search with extra cost | each change names a measure and a direction; scored held, failed or undetermined, with intervals |
| P5 | **Faithful evidence:** the analyst's inputs are complete and correctly formatted, and the numbers it cites are in them | two of v1's errors came from the evidence pack, not the analyst | an automatic fact check of cited numbers; a human check of a sample per generation |
| P6 | **Parsimony:** setups do not grow without bound | process competes with discovery for the same turns | a length budget per child; prompt words tracked |
| P7 | **No bias drift (the bitter lesson):** the setup states goals and evaluation, not methods | named methods get used (method census, §2), which narrows what the agents try | method terms per 1000 words tracked; a child may not be more prescriptive than its parent |
| P8 | **No leakage** of system-specific content into a setup | the setup must work on systems nobody has seen | added lines naming any system's variables or domain are rejected |
| P9 | **Attribution:** each kept change's effect can be estimated | bundled changes cannot be credited | one change per child |
| P10 | **Provenance:** for every change, why it was made: evidence → diagnosis → change → predicted effect → measured outcome | to learn how the system evolves and on what basis | `analysis.json` per generation, linked from the archive |
| P11 | **Evolution, not a fixed loop:** the way problems are approached can change, and new approaches appear | a loop that only tunes wording converges on one style | method census per generation; behaviour diversity in the archive |
| P13 | **Judges hypothesis testing, not only outcomes:** setups are compared on whether the agent's verdicts are right (decision precision) and on truth-free signals shown to track that (coherence) | an outcome can be right for the wrong reasons; the testing is what should transfer | decision precision is a selection measure; coherence and net right decisions are tracked; validation in HYPOTHESES.md |
| P12 | **Efficiency:** improvement per dollar, and a stopping rule | budgets are finite | cost per node; stop on budget or on no front change for k generations |

## 2. Where v1 violated them (evidence from E010)

| Gap | Property | Evidence |
|---|---|---|
| G1 No selection | P1 | Every generation became the next parent. Generation 2 replaced generation 1 although it was worse on most measures (held-out AUROC 0.89 → 0.76) |
| G2 Judged on noise | P2, P4 | Two replicates of the same setup differ in graph AUROC by 0.12 on average, 0.31 at the 90th percentile (grid 0.22, EV 0.18). The changes between generations (0.73 → 0.89 → 0.76 → 0.72) are inside that noise. The predictions were scored with a fixed tolerance, not intervals |
| G3 No three-way split | P2, P3 | EV and climate both judged every generation and were the final report. With 14 and 9 labeled pairs they are too coarse, and climate is recall-prone |
| G4 Bundled changes | P9 | 3–4 changes per generation; one generation's movement was credited to every change in it |
| G5 Evidence fidelity | P5 | Numbers cut to 8 characters (1.0e-12 became "1.008348") led to a false diagnosis. Refusals truncated to 6 led to "5 refusals" where there were 13. Both fixed; not automatically guarded until v2 |
| G6 Prompt growth | P6 | 840 → 1061 → 1244 words; hypotheses per study 5.8 → 5.1 → 3.3 |
| G7 **Bias drift** | P7 | Method terms per 1000 words: free 0, 0.2 4.6, 0.4 7.1, gen-2 9.6, gen-3 10.2. The analyst wrote statistical recipes into the prompt. The 0.2 prompt, with little prescription, has the best held-out graph AUROC (0.95) |
| G8 **Prompts steer methods** | P7, P11 | Method census (HARNESS_AUDIT §8): p-values in 0–4% of studies under 0.2 and 0.3, then 60–80% once 0.4 asks for error control. HAC errors rise with the gen-1 and gen-2 prompts. The agents use what the prompt names |
| G9 **No innovation** | P11 | Nearly every study fits least squares on finite differences. No study simulated a model to fit it, used symbolic regression, conditional-independence tests, transfer entropy or CCM, although method cards for several of these sit in every workspace |
| G10 Prompt-only search space | P11 | The gen-3 analyst judged six of seven limits to need code: the turn budget, tools, refusal friction, evaluation noise, its own selection. A prompt cannot change any of them |
| G11 Turn budget binds | P11, P12 | 90–100% of episodes use all 20 turns: the budget, not the agent, ends the work, and leaves no room to try alternatives |
| G12 Within-study selection by prediction | – | Within a study, the submission is chosen by validation R². In biology r0 that chose knockout correlation 0.00 over 0.39; in particles, a model that diverges under a push. Prompts cannot change it |
| G13 One proposal per generation | P11 | One analyst sample per generation: no diversity, no branching |
| G14 The analyst sees outcomes but not data or code | – | By design it never reads datasets. It now reads the task texts, tool schemas, rules, prompts, runtime and its own record (setup audit), but not the agents' scripts |
| G15 **Selection systems without headroom** (found in M001) | P2 | On chain3 and fhn2, all four seeds score graph AUROC 1.00, supported claims about 1.00 and causal checks about 0.98: at the ceiling, selection cannot tell setups apart. Selection systems need headroom: more variables, weak couplings, a hidden variable, less data |
| G16 **Method cards are a method library** | P7 | `refs/` (Granger, conditional independence, SINDy, CCM, regularization, interventions) was written by us and copied into every structured workspace: hand-made knowledge, against the bitter lesson. Off by default from the next runs (D-017) |

## 3. What v2 fixes (`csd metasearch`, [metasearch.py](../src/csd/metasearch.py))

| Fix | Gaps |
|---|---|
| **Archive** of every setup, with scores and intervals; nothing is discarded | G1 |
| **Noise-aware Pareto selection.** A setup dominates only beyond noise margins measured from replicates (AUROC ±0.06; claim shares ±0.05–0.10; causal ±0.10). Parents are drawn from the front, preferring those with fewer children (after DGM) | G1, G2 |
| **Three-way split.** Training (the analyst sees their evidence): particles, grid, biology. Selection (only the algorithm sees scores): chain3, fhn2. Test (once, at the end): lorenz3, EV, climate. The three new systems are defined only by their equations, with neutral names and descriptions, so they are recall-free | G3 |
| **Single-change children**, 2 per generation | G4, G13 |
| **Predictions scored by intervals:** held, failed, or undetermined | G2 |
| **Automatic fact check:** numbers the analyst cites must appear in its evidence | G5 |
| **Length budget:** a child may be at most 15% longer than its parent | G6 |
| **Goals, not recipes:** the analyst may not name methods; a child may not be more prescriptive than its parent; a **minimal seed** (recipes removed, 3.9 method terms per 1000 words) joins the archive | G7, G8 |
| **Provenance:** each generation's `analysis.json` holds the diagnosis, each child's change, its rationale, its predicted effect and the measured outcome | P10 |

## 4. Still open

| Open | What it needs | Your decision? |
|---|---|---|
| **Innovation pressure without bias** (G9, P11) | Reward outcomes and diversity, not named methods. (a) Goals on consequences: a model must survive rollouts and pushes, which rewards simulation-based fitting without naming it. (b) **Quality-diversity:** use the method census as a behaviour descriptor and keep the best setup per method family, MAP-Elites style, so different approaches survive. (c) More turns, so alternatives can be tried | (c) yes: a budget change |
| ~~An agent-made method library~~ | **Rejected (D-017).** It would overfit and carry answers, as the playbooks did. Per task: general affordances only (bash, Python, the data, the interface). Across generations: an archive of setups and general tools, kept only if they hold on held-out systems | decided: no |
| **Harder selection systems** (G15) | Variants with headroom: more variables, weak couplings, a hidden variable, shorter recordings | no: next step |
| **Code-level changes** (G10) | The approval queue in [META-LOOP.md §6](META-LOOP.md#6-pending-your-approval-rule-tool-and-budget-changes): 25 turns, per-kind tools, refusal diffs, a content-keyed existence rule, a push-testing `check` | yes |
| **Within-study selection** (G12) | Choose the submission by validation R² *and* the truth-free checks (stability under pushes, rollout), not R² alone | yes |
| **The analyst reads the agents' scripts** (G14) | Add the method census and a sample of scripts to the evidence pack | no: next step |
| **More replicates** (G2) | 3–4 per system, or paired designs, to halve the noise | budget |
