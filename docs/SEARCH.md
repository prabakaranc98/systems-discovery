# How the meta-loop should search: reference architectures, and how to find out which parts matter

The meta-loop is an optimizer over discovery setups. Every self-improving or program-evolving system, from FunSearch to the Darwin Gödel Machine, is built from the same four parts. Each reference architecture is a hypothesis about which part matters. We find out which by testing them one at a time, on a fixed budget, on systems the search never sees.

| Part | The question it answers | Ours today |
|---|---|---|
| **Search space** | What can change? | the discovery agent's system prompt (rules, tools and budget need code and approval) |
| **Variation** | How is a new candidate proposed? | **reflective mutation:** an analyst (gpt-6-sol) reads the parent's traces and outcomes and rewrites the prompt |
| **Selection** | Which candidates are kept, and which become parents? | **none:** each generation becomes the next parent, even when it is worse |
| **Evaluation** | How is a candidate scored? | one campaign: 5 systems × 2 replicates; training systems shown to the analyst, held-out systems judge |

## 1. Reference architectures, part by part

*Sources marked † are known from their abstracts only; the rest are recalled, not re-read. All unverified until read in full.*

| Architecture | Searches over | Variation | Selection and archive | Evaluation | What we can take |
|---|---|---|---|---|---|
| FunSearch (Romera-Paredes et al., Nature 2024) | one function in a program | LLM writes a new version from a few high-scoring ones | islands of populations; the worst islands are reset from the best | exact automatic score | **several lineages**; prompts built from the best candidates, not the latest |
| AlphaEvolve (DeepMind 2025) | whole codebases, as diffs | an ensemble of LLMs proposes diffs | a program database combining islands with MAP-Elites; several metrics | automatic evaluators, staged | **multiple metrics kept side by side**; diffs rather than rewrites |
| ShinkaEvolve (Sakana 2025) | programs | LLM mutation, with novelty rejection; a bandit picks the LLM | islands; archive | automatic score | **reject near-duplicate proposals**; sample efficiency as a goal |
| MAP-Elites (Mouret and Clune 2015) | anything | mutation | one elite per cell of a behaviour grid (quality-diversity) | fitness plus behaviour descriptors | **keep the best setup per trade-off cell**, e.g. rigor × reach, instead of collapsing to one compromise |
| Darwin Gödel Machine† (Zhang et al. 2025, arXiv:2505.22954) | the agent's own code | the agent edits itself from its benchmark logs | **open-ended archive** of every agent; parents sampled by score and by how few children they have | staged benchmark (cheap screen, then full) | an **archive with parent sampling**; staged evaluation. Its ablations: without the archive (always the latest) 23% vs 50% on SWE-bench; without self-improvement 39% |
| Huxley-Gödel Machine† (arXiv:2510.21614) | the agent's own code | as DGM | parent chosen by **clade metaproductivity**: how much its descendants improved | as DGM | expand the generations whose descendants improve, not the ones that score best now |
| Gödel Agent (Yin et al. 2024, arXiv:2410.04444) | the agent's logic at run time | self-reference: it inspects and patches itself | single lineage | task score | self-inspection; but run-time self-modification is a risk we do not need yet |
| ADAS / Meta Agent Search (Hu et al. 2024) | agent designs as code | a meta agent proposes designs given the **archive** of earlier designs and scores | archive | held-out tasks | **show the analyst the archive**, not only the last generation |
| OPRO (Yang et al. 2023) | prompts | the LLM sees past (prompt, score) pairs, sorted | keep the best | task score | **give the analyst the score history** |
| Promptbreeder (Fernando et al. 2023) | task prompts *and* mutation prompts | self-referential: mutation prompts evolve too | population, tournament | task score | later: evolve the analyst's own instructions |
| GEPA (Agrawal et al. 2025, arXiv:2507.19457) | prompts of a compound system | **reflective mutation** from traces (closest to our analyst) | **Pareto front** over per-instance scores; merges | held-out instances | **Pareto selection over systems and measures**; merging two good parents |

**Where ours sits.** Our variation (an analyst reading traces) is GEPA's or DGM's. Our selection is DGM's weakest ablation: a single lineage that always takes the latest candidate. That is why generation 2 undid part of generation 1's gain. Our evaluation is too noisy to rank candidates: 2 replicates give intervals of about ±0.15 on held-out AUROC.

## 2. What the first three generations already say

From [results/EVALUATION.md](../results/EVALUATION.md) and [results/GENERATIONS.md](../results/GENERATIONS.md):
- **Variation works locally.** The analyst found real failure modes from raw records. Its narrow, mechanical fixes did what it predicted: refutations 23% → 94% correct in gen-1, reproducibility refusals 27 → 3 in gen-2. Of its seven predicted effects, three held, one held partly, and three failed.
- **Without selection, gains are not kept.** Gen-2 lost part of gen-1's held-out gain (0.89 → 0.76), and supported claims fell twice (91% → 72% → 67%).
- **The objectives conflict.** Rigor (supported claims true) and reach (graph AUROC, breadth) trade against each other across every condition. A single score would hide this; a Pareto front or a MAP-Elites grid keeps both ends.
- **The prompt grows** (840 → 1061 → 1244 words) while hypotheses per study and episode-2 building fall. Fixes that keep proving useful should move into code.
- **The bar is the simplest setup.** The 0.2 lab notebook has the best held-out graph AUROC (0.95). Every meta-loop candidate must be compared with it, as DGM compares with hand-designed agents.

## 3. A meta-search worth testing

1. **Three-way split of systems.** Training (the analyst sees them), selection (choosing parents; the analyst never sees them), test (final report only). Five systems are too few, so tier 1b adds simulated systems with known equations (Lotka-Volterra, Lorenz, FitzHugh-Nagumo, SIR). That gives at least 3 systems per split.
2. **An archive** of every generation, scored on the selection systems with intervals.
3. **Selection:** parents sampled from the Pareto front over the measures in [DISCOVERY.md](DISCOVERY.md) (supported claims true, refuted claims false, graph AUROC, causal checks). Alternatively, a MAP-Elites grid over (rigor, reach).
4. **Variation:**
   - the analyst sees the parent's evidence **and the archive's history** of setups and scores (OPRO, ADAS);
   - 2 children per parent, so the search branches;
   - a near-duplicate check (ShinkaEvolve).
5. **Staged evaluation** (DGM): each child is screened on the training systems with 1 replicate; only children that are not dominated get the full evaluation (3 replicates, selection systems).
6. **Code-level variation**, later: rule and tool patches as diffs, tested before use, with your approval.

## 4. How we find out which parts matter

Ablate one part at a time, on a matched budget, and report the best setup found so far on the **test** systems against cumulative cost (an anytime curve, with intervals). In order:

| Question | Compare | Reference |
|---|---|---|
| Does **selection** matter? | single lineage, always accept (ours) · hill-climb with a gate (keep the child only if it is not worse) · Pareto archive | DGM's "without open-ended exploration" ablation |
| Does **analysis** matter? | reflective analyst · an analyst that sees no evidence (blind mutation) · no meta-loop (the 0.2 and 0.4 hand-written setups, more replicates) | DGM's "without self-improvement" ablation; ADAS against hand-designed agents |
| Does **diversity** matter? | one child per generation · two children · MAP-Elites over (rigor, reach) | FunSearch islands; MAP-Elites |
| Does **what is searched** matter? | prompt only · prompt plus approved rules and tools | DGM (code) against GEPA (prompts) |

The first comparison, selection, is planned as E011 with its budget. Each answer changes how the next generation is made, so they run in this order rather than all at once.

## 5. Traversal: how to spend a budget on a tree

Both loops grow trees: the agent's **hypothesis tree** within a study, and the meta-search's **tree of setups** across generations. Without a traversal policy, each grows by opening new combinations faster than it settles old ones, and cost grows with every branch.

### What the trees show now ([hypothesis_trees.svg](../results/figures/hypothesis_trees.svg))

| Pattern | Seen in | Cost of it |
|---|---|---|
| Many roots, few finished | EV: 9 hypotheses, 5 roots, **4 never tested** | turns spent proposing, not deciding |
| One deep chain on the wrong question | biology: 4 nested prediction hypotheses, no edge ever tested | depth without information about the graph |
| A few roots, each refined and tested | grid: 2 roots, refined into tested claims that were true | the efficient case |

### The policy for the hypothesis tree (within a study)

The value of expanding a node is the **information it adds about the question per turn spent**.

1. **Finish before branching.** At most 2 hypotheses untested at any time: a new one waits until an open one is tested. This bounds the untested fringe. *Rule, needs code.*
2. **Decide the most uncertain first.** The state brief's agenda orders work by what is undecided: pairs no hypothesis has addressed, then inconclusive tests, then supported claims tested only once. *Partly built (0.4 agenda); ordering needs code.*
3. **Deepen only on surprise.** Refine a hypothesis (a child) when its test was inconclusive or contradicted another; a decisive verdict closes the branch.
4. **A budget per branch:** at most 2 tests per hypothesis before it is closed as inconclusive.

This is best-first search with an information heuristic. AutoDiscovery (arXiv:2507.00310, *unverified*) uses MCTS with Bayesian surprise for the same purpose.

### The policy for the tree of setups (meta-search)

1. **Successive halving** (Hyperband; Li et al. 2017, *recalled*). Propose more children but screen them cheaply: 1 replicate on the selection systems. Promote only the non-dominated half to full replicates. The cost difference:

   | | Children | Studies | Children per study |
   |---|---|---|---|
   | flat, M002 | 2 | 2 × 2 systems × 3 replicates = 12 | 0.17 |
   | successive halving | 4 | screen 4 × 2 × 1 = 8, then 2 × 2 × 2 more = 8: 16 | 0.25 |

2. **Parents by improvement, not by score.** Expand the setups whose children improved, sampled with Thompson sampling. This is the Huxley-Gödel Machine's clade metaproductivity (*abstract only*). It avoids spending on setups that score well but do not lead anywhere.
3. **Stop rules:** a generation that does not change the Pareto front beyond noise counts against the search; two in a row stop it. The budget for the whole search is known before it starts (`csd metasearch` prints it).

### Order of work

After M002: the branch limit (rule 1) and successive halving (setup-tree rule 1). Both are tested first with the scripted model and unit tests, for free, then compared in one paired run each.
