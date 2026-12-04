# The meta-loop: how CD² improves its own discovery loop

![The discovery loop inside the meta-loop](figures/meta_loop.svg)

**Figure.** Two loops.
- **Discovery loop (left):** one agent studies one system over episodes.
- **Meta-loop (right):** after a whole generation of studies, an analyst agent reads the records and rewrites the discovery agent's setup for the next generation.
- **The table:** who can see which data.

## 1. Two loops, two time scales

| | Discovery loop | Meta-loop |
|---|---|---|
| Unit | one **study**: one system, 2 episodes × 20 turns | one **generation**: a campaign of 10 studies (5 systems × 2 replicates) |
| Who | discovery agent: gpt-6-luna | analyst: gpt-6-sol |
| Improves | the agent's claims about one system, episode by episode | the agent's **setup** (its system prompt), generation by generation |
| Memory between iterations | the lab notebook, rendered back as the state brief and agenda (0.4) | files: each generation's prompt, feedback and records |
| Feedback | validation R², the only score; truth-free `check` | truth-scored records of the **training** systems; held-out systems judge |
| Cost per iteration | about $0.05 per study | about $0.60 of Luna studies + $0.04–0.05 for the analyst |

## 2. How the meta-system accesses data, studies, decides and assesses

1. **Access.** The analyst never touches a dataset. It reads one file, the **evidence pack** (`csd meta` builds it from the generation's records, `meta.evidence`). For each training-system study (particles, grid, biology) the pack holds:
   - every hypothesis: episode, parent, type, claim, pre-registered criterion, measured value, verdict, and whether the edges it asserted are true;
   - every submission: validation R², graph AUROC, equation-term precision and recall, the causal check (interventions or knockouts), and the agent's own account;
   - the tree shape and call counts; all refusals, counted by reason.

   It holds **nothing from EV or climate**. Those are held out to judge the generation. The pack is raw records, not anyone's conclusions.
2. **Study.** With the pack, the analyst gets the agent's current system prompt and its instructions (`meta.ANALYST`):
   - what to chase, in order: decided and verified claims, consequences that hold, breadth, prediction last ([DISCOVERY.md](DISCOVERY.md));
   - to cite run ids, hypothesis ids and numbers, and to separate what the evidence shows from guesses.
3. **Decide.** It returns JSON: a diagnosis (failure, evidence, cause) and changes, each with its kind, rationale and a **measurable predicted effect**, plus the revised prompt.
4. **Guard.**
   - The revised prompt is rejected if an added line names any system's variables or domain (method changes only). It must keep its placeholders.
   - **Prompt** changes are applied automatically.
   - **Rule, tool and budget** changes need harness code and your approval, so they are listed, not applied.
   - Analyst spend counts against the model ledger (`configs/budgets.toml`).
5. **Assess.** The next generation runs as a campaign. `csd generations` scores every generation on the training systems and, separately, on the held-out ones: self-verification, graph AUROC, causal checks, tree shape, cost. A generation that improves on training systems but not held-out ones is overfitting the setup to the systems the analyst saw.

## 3. How the discovery loop continues on the changes

- A generation is a **prompt file**: `results/generations/gen-k/prompt.md`. The campaign config points to it (`prompt = …`, `generation = k`). Each study records which prompt and generation it ran under (`summary.json`).
- The protocol code (0.4: notebook guards, `check`, state brief, existence rule) is unchanged across generations, so differences between generations are differences of setup alone.
- Each study still starts fresh (`playbook = "none"`): a generation's improvement must come from the setup, not from inherited answers.

## 4. Checkpoints: everything is a file

| Artifact | Where | Purpose |
|---|---|---|
| The generation's setup | `results/generations/gen-k/prompt.md`, `prompt.diff` | rerun any generation exactly |
| What the analyst saw | `evidence.md` | audit the analyst's inputs |
| What the analyst said | `analyst_raw.txt` (saved before parsing), `analysis.json`, `feedback.md` | audit its judgment; a paid call is never lost |
| The generation's studies | `results/campaigns/<campaign>.json`, `runs/<run>/` (lab notebook, trace, sessions, submissions) | everything the next analyst reads |
| Lineage and scores | `results/GENERATIONS.md`, `results/figures/generations.svg` | track progress |

The chain can stop and restart at any step, since each step reads only files:

`csd campaign` (gen k) → `csd implications` → `csd meta --gen k+1` → `csd campaign` (gen k+1) → `csd generations`

## 5. Reviews of the analyst's feedback

The analyst is checked like the agent: each cited fact is verified against the records.

**Generation 1** (from gen-0 = C005). [Feedback](../results/generations/gen-1/feedback.md).
- **First attempt superseded.** My evidence pack cut numbers to 8 characters, so 1.0e-12 became "1.008348". The analyst then diagnosed "impossible p-values" and proposed a rule against them. The agent had done nothing wrong. Fixed (3 significant figures), rerun, and the flawed run kept: `results/generations/gen-1-flawed-evidence/`.
- **Second attempt: accurate.** It found, without being told, that predictive-gain thresholds were deciding edge existence (particles H3 refuted at a gain of 0.0046 while H6 supported the same edges at p = 1e-12). It found that biology never tested an edge, and that `check` was advisory. It proposed separating claim types, a coverage ledger with episode 2 kept for unexamined branches, and `check` as a gate.
- **Effect on generation 1:**
  - refuted claims actually false went from 23% to **94%**;
  - held-out graph AUROC from 0.73 to **0.89**;
  - but supported claims true fell from 91% to 72%, and the causal checks from 0.44 to 0.06;
  - one grid study never submitted.

**Generation 2** (from generation 1 = C007). [Feedback](../results/generations/gen-2/feedback.md).

Diagnosis:
- predictive tests still displaced edge tests (all 13 biology hypotheses);
- group tests ("at least one of 20 pairs") were promoted to pair-level claims;
- non-significance was taken as absence;
- `check` was not used as a design loop;
- reproducibility refusals consumed the budget.

Changes: a typed pair-status ledger, a staged screen-then-confirm plan, a reproducible-recording workflow, and `check` as a design loop.

Six cited facts verified against the records:

| Claim | Verdict |
|---|---|
| All 13 biology hypotheses were "prediction" | correct |
| Grid r1 H3: an "at least one of 20" test supported all 20 pairs; 14 are true | correct; it explains generation 1's looser support |
| Biology r1 H4 refuted a true edge on an R²-gain threshold (0.022 < 0.05) | correct |
| Biology r0 chose the submission with knockout correlation 0.00 over the one with 0.39 | correct |
| Particles r0 H2 refuted an edge claim at "p = 0.508" | method point right, example wrong: the statistic was 1 − p, and the refutation was correct (there are no velocity-to-velocity edges) |
| Grid r0: "five" reproducibility refusals | understated: there were **13**. The pack listed only the first six; it now counts all of them by reason |

**Effect on generation 2** ([GENERATIONS.md](../results/GENERATIONS.md)):
- reproducibility refusals fell from 27 to 3, and every study submitted;
- refuted claims false fell from 0.94 to 0.60, and supported claims true from 0.72 to 0.67;
- held-out AUROC fell from 0.89 to 0.76, and causal checks rose from 0.06 to 0.32;
- the prompt grew to 1244 words.

With no selection, generation 2 replaced generation 1 although it was worse on most measures. Why the meta-loop needs selection: [SEARCH.md](SEARCH.md).

**Lesson for the meta-loop:** the analyst is only as good as its evidence pack. Two of its errors so far came from my formatting, not its reasoning.

## 5b. Holistic evaluation: the meta-loop audits the whole setup, and itself

From generation 3 (`csd meta --archive`), the analyst evaluates more than the agent's reasoning.

**What it reads**, on top of the evidence pack:
- **The setup audit** ([HARNESS_AUDIT.md](../results/HARNESS_AUDIT.md), `csd harness-audit`): task definitions (completeness, leakage in the text and the workspace), tool use and failure rates, how often each protocol rule fires, prompt lengths, runtime (turn budget, context growth, refusals, sandbox failures), how much truth and precision the evaluation has, and the meta-loop's own record.
- **The archive** of every generation's training scores (held-out never shown).
- **Its own track record:** each earlier predicted effect and whether it held.

**What it returns:**
- **A component-by-component assessment:** tasks, tools, rules, prompt, runtime, evaluation, meta-loop; for each, whether it limits the next generation, the evidence, and whether the fix is prompt text or code.
- **A reflection on its own predictions.**
- **A parent chosen from the archive**, not necessarily the latest. This is the first form of selection.
- **Changes that each name a measure and a direction,** which `csd generations` scores automatically against the parent.

**Generation 3's assessment** ([feedback](../results/generations/gen-3/feedback.md); $0.065):
- **Every component limits, and six of seven fixes need code, not prompt text:**
  - tasks: identifiability of scored edges not checked;
  - tools: `check` cannot verify pushed responses;
  - rules: refusal friction, 1.17 per study;
  - runtime: 95% of episodes exhaust 20 turns;
  - evaluation: 2 replicates, ±0.15;
  - meta-loop: truncated evidence, a worse parent adopted, prompt growth.
- **Track record, in its words:** "My prediction that making check a submission gate would improve causal behavior failed… I should stop treating longer instructions or check usage alone as evidence of improvement."
- **Parent:** generation 1 (best training AUROC, refutations and breadth), not generation 2.
- **Prompt:** cut from 1244 to 880 words, replacing text rather than adding it.
- **Budget proposal (needs approval):** 25 turns per episode instead of 20.
- **Fact check:** all six cited facts verified correct (grid r1: 0 `check` calls, causal 0.323; grid r0: 2 calls, 0.997; biology r0: 3 calls, knockout 0.0; biology r1: 5 refusals, 4 on observations; particles r0 H2 p = 0.436 and H5 p = 1.0, both inconclusive). With a faithful evidence pack, its facts hold.

**Effect on generation 3** (C009; [GENERATIONS.md](../results/GENERATIONS.md)):
- causal checks 0.06 → **0.49**, the best of any generation;
- supported claims 0.72 → 0.74;
- refutations 0.94 → 0.00 correct (n 10);
- graph AUROC 0.85 → 0.76 (training) and 0.89 → 0.72 (held-out);
- hypotheses per study 5.9 → 3.3: repairing models used the turns that exploration had used;
- its scored predictions: 2 held, 1 failed, 1 not applied.

**What this says about how well the meta-loop can improve the system:** it diagnoses well and reflects honestly, but its main lever (prompt text) is the weakest one. By its own assessment, the binding limits are in code: the turn budget, the tools, refusal friction, evaluation noise and its own selection. The next step is therefore approving code-level changes and giving the meta-loop selection (E011), not more prompt generations.

## 6. Pending your approval (rule, tool and budget changes)

| From | Change | Why |
|---|---|---|
| E008 (by hand) | Key the existence rule on content: refuting any hypothesis that asserts edges needs an existence test, whatever its type label | the agent labelled edge claims "prediction" to avoid the rule |
| gen-2 review (by hand) | A refusal shows the numbers the script printed next to the numbers recorded | one grid study re-recorded the same two tests 13 times and never submitted |
| gen-1 analyst | Reject a recorded value that is not the registered statistic (labelled output) | proposed from the flawed evidence; still reasonable as a guard |
| gen-2 analyst | Score pair-level claims only from pair-level tests (`about` per pair, not per group) | group tests were scored as 20 edge claims |
| traces | More turns or episodes for breadth (trees: about 3 roots, depth ≤ 2) | each hypothesis costs 3–4 of 20 turns |
| gen-3 analyst | 25 turns per episode instead of 20 | 95% of episodes exhaust the turn limit (setup audit) |
| setup audit | One tool per entry kind (observe, hypothesize, test, decide) instead of `record` with a kind | decisions carried a `test_type` 74 times, observations 40 times |
| gen-3 analyst | A `check` that tests pushed responses against simple baselines | the current check cannot tell whether a pushed response is right |

## 7. Risks being watched

- **Prompt growth.** Each generation adds requirements. Generation 1's longer process already cost one study its submission. Prompt length per generation is tracked on the generations page.
- **Small samples.** 2 replicates per system per generation, and two held-out systems with partial labels. Differences under about 0.1 in AUROC are not established.
- **Goodhart.** The analyst optimizes what the pack shows. The guards: held-out systems, no system-specific lines, no single score.
- **Analyst errors.** Every cited fact is verified, as above, before a generation's result is trusted.

## 8. Toward a Gödel-machine-style loop

Today the meta-loop edits a prompt along a single lineage. The next steps, in order:
1. an **archive** of generations, with parents chosen by how much their descendants improved (clade metaproductivity, after the Huxley-Gödel Machine), instead of always the latest;
2. **branching**: several analyst proposals per generation, run in parallel, the best kept by held-out scores;
3. **code-level changes** under approval: the analyst proposes rule and tool patches as diffs, which are tested before use.
