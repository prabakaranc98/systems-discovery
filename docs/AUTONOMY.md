# Discovery, not vibe coding: what CD² adds, and where Gödel machines come in

**The question:** why not just open Claude Code, hand it the data and ask for the causal graph?

You can, and for one study it may do well. The difference is not the model. It is what the setup guarantees about the result, and what it lets you learn across many results. This note says where CD² sits among nearby ideas, which properties it enforces, and what the first campaigns show those properties are worth.

## 1. Five setups, side by side

| | Who decides the next step | What is kept | What is verified, and by whom | What improves over time | Scale |
|---|---|---|---|---|---|
| **Vibe coding** (one person prompting a coding agent) | the person | the transcript | the person's judgement | the person | one session |
| **Agent loop** (model + tools + loop) | the model | the transcript | nothing enforced | nothing | one run |
| **Program search** (FunSearch, AlphaEvolve, AIDE) | an evaluator-driven search | the program archive | a fixed automatic evaluator | the programs | a population |
| **Self-improving agents** (Darwin Gödel Machine; Huxley-Gödel Machine) | the agent, editing its own code | an archive of agents | a benchmark score | the agent itself | an open-ended archive |
| **CD² study and campaign** | the model, inside a protocol | a lab notebook: each claim with its pre-registered criterion, the script snapshot and the verdict | the harness at record time (re-run, criterion, alternatives); truth-free selection; an audit against the truth afterwards | playbooks (strategy) across runs; harness versions through experiment cards | campaigns: systems × protocols × replicates in parallel |

**Sources:**
- The Gödel machine (Schmidhuber 2003) rewrites itself only when it can *prove* the rewrite helps.
- The Darwin Gödel Machine (Zhang et al. 2025, arXiv:2505.22954) replaces the proof with empirical validation, over an open-ended archive.
- The Huxley-Gödel Machine (arXiv:2510.21614) selects by the improvement potential of an agent's descendants (clade metaproductivity), not its own score.

*Abstracts read, papers not yet read in full.*

## 2. The properties CD² enforces, and what they bought in the first campaigns

The value of each property is measured on the runs, not asserted. The numbers are from C002 (20 studies: 0.2 against 0.3 at 10 each). C002's absolute discovery numbers are inflated by inherited playbooks (section 3), but the comparison between protocols is matched.

| Property | How it is enforced | What it showed |
|---|---|---|
| Claims trace to code that reproduces | scripts snapshotted; 0.3 re-runs them when recorded | audit re-runs reproduce: 70 of 70 under 0.3, 41 of 51 under 0.2 |
| Verdicts follow from criteria fixed in advance | 0.3: statistic, `>`/`<`, threshold before the test | the agent never tried to override its criterion (0 refusals of that kind in 52 test records) |
| Self-questioning before "supported" | 0.3: alternatives required | named for 38 of 38 supported tests; 34 name a specific threat (autocorrelation, confounding, over-fitting) |
| Self-verification is *measured* | hypotheses list the edges they assert; the audit scores verdicts against the truth | supported edge claims true: 98 of 100. **Refuted claims were wrong in 13 of 14:** the agent refutes real but weak edges |
| Prediction is not taken for causation | `csd implications`: interventions and knockouts | particles: two submissions 0.0001 apart in validation R² differ 0.10 in interventional R² under a 3 SD push, and selection picked the worse one |
| Data boundaries | held-out data never in the workspace; climate files cut at 2015 | – |
| Failures are results | harness errors returned to the agent and logged; refusals logged by reason | C001 found two harness bugs, fixed in 0.3.1 |
| Scale without a person in the loop | `csd campaign`: parallel units, budget checked before start, each unit audited | 20 studies in 7.5 min for $1.01 |

Two findings came *only* because of the structure. A transcript would have hidden both.

1. **Effect size taken for existence.** In particles, the agent pre-registered "fractional MSE gain > 0.01" for the neighbour coupling, measured 0.0086 and recorded it refuted. Its own fold coefficients were 0.304, 0.314 and 0.305: a real effect, estimated precisely. The harness enforced consistency with the criterion, but the criterion tested the wrong thing. The domain-general fix: claims of existence need a test with error control (an interval, a p-value or an e-value, as in POPPER), with magnitude reported separately.
2. **Selection by prediction is blind to causal correctness.** One-step validation R² cannot see what interventions expose.

## 3. Not overfitting, and the bitter lesson

Three guards, each prompted by something the runs showed:

- **Inherited knowledge is not discovery.** The playbooks carried earlier runs' conclusions; the grid playbook listed the true topology. From 0.3.2 a playbook has a Strategy section and a Findings section. Runs that measure discovery inherit nothing (C003); cumulative runs say so.
- **Recall is not discovery.** On climate, the dense graphs matching textbook ENSO theory (AUROC 1.00) likely reflect what the model knows. The control is an anonymized twin of each task (variables renamed, domain words removed), run against the named task.
- **General mechanisms, not hints.** Fixes go into the method (error-controlled tests, pre-registration, interventions), never into system-specific prompts ("wind drives SST"). A fix that helps one system and is phrased in its terms is a fitted hint. The test: it must help on systems it was not designed on.

Dashboard numbers are diagnostics. One becomes a target only through an experiment card that predicts its change before the run.

## 4. Where Claude Code fits

CD² is the workbench; the agent is pluggable. Claude Code, Codex, or any coding agent can be the agent inside the sandbox, under the same protocol, data boundary, audit and implications. That is an experiment worth running, not a competitor: the same campaign with a different agent arm.

What a person prompting a coding agent does not get by default:
- protocol enforcement while the work happens;
- an audit against the truth afterwards;
- comparability across harness versions;
- the held-out boundary;
- campaigns that turn one anecdote into a distribution.

## 5. A Gödel-machine-style meta-loop (planned replication)

| DGM / HGM element | In CD² |
|---|---|
| An agent's code | a **harness variant**: prompts, protocol rules, tool shapes, playbook policy |
| Self-modification | an LLM proposes a change to a variant, given the audits and implications of its campaign |
| Benchmark | a campaign on **training systems** (e.g. particles, grid, biology) |
| Archive and parent selection | every variant kept; parents chosen by clade metaproductivity (HGM): how much a variant's descendants improved |
| Validation | the reasoning and implication measures on **held-out systems** (EV, climate, a new tier-1b system), never the truth used for reporting |

**First replication:**
- an archive of 4–6 variants grown from 0.3, two generations, two replicates per system;
- the question: does selection by metaproductivity beat selection by score, on held-out systems?
- the guard: a variant is kept only if it does not lower supported-claim accuracy or interventional correctness on the training systems. Prediction alone cannot select it.
