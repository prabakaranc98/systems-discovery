# CD² as an ongoing programme

Not a sprint. The hard and messy cases (hidden variables, little data, real data) are where the system is weakest, and so where it can improve most. The programme improves the system on them, kept lean, driven by its own traces, without leaking answers or fitting to the systems it is tested on.

## The aim, in one line

An agent that discovers causal structure and dynamics on systems it has never seen, says what it cannot decide, and gets better over time for reasons we can trace.

## Four tracks

| Track | Question | Measured by | Today |
|---|---|---|---|
| **A. Hard and messy** | Can the agent handle hidden variables, little data and real data? | supported claims true and refuted claims false on hidden-variable tasks; knockouts (biology); invariance and recall controls (EV, climate) | hidden variables: 33–39% of supported claims true; biology at chance; climate likely recall |
| **B. Lean** | Which parts of the setup earn their keep? | ablations, one component at a time, paired, powered (18 studies per arm for a 0.1 difference) | 6 of 11 protocol rules never fire; method cards off (D-017); prompts 777–1244 words; 90–100% of episodes hit the turn limit |
| **C. Trace-driven improvement** | Can the system find and fix its own failures from its records? | meta-search on selection systems with headroom; transfer to test systems; the analyst's track record | v1 fixed real failures but kept nothing; v2 behaves as specified; M002 running with headroom |
| **D. References** | What does the field already know, and what is open? | each change cites the work it builds on, marked read or unread | reading map below |

## Guards: no leakage, no overfitting (all enforced or checked by code)

| Risk | Guard |
|---|---|
| answers carried between runs | fresh playbooks for measurement (`playbook = "none"`); no method library per task (D-017) |
| held-out data seen | the workspace holds train and validation only; `csd task lint` and `csd harness-audit` check it |
| recall instead of discovery | recall-free systems (neutral names, equations only); an anonymized twin for named systems (planned) |
| fitting the setup to the systems it is judged on | training, selection and test systems kept apart; the analyst never sees selection or test scores; test systems used once per search |
| system-specific hints in a setup | the leak check rejects added lines naming any system's variables or domain |
| method bias (the bitter lesson) | goals, not recipes: a child may not be more prescriptive than its parent; method terms per 1000 words tracked |
| noise read as progress | noise margins from replicates; intervals on every comparison; power checked before a run |
| cost drift | the project cap; free gates first ([PROCESS.md](PROCESS.md)) |

## The unit of work

One question, one baseline, one controlled change, one evaluation, one decision.
- **Free work** (re-reading traces, audits, figures, tests) comes first and answers most questions.
- **A paid unit is usually 18–36 Luna studies, about $1–2,** after the free gates.
- Each unit is an experiment card, prediction first, and one commit.

## Backlog, in order (each a unit; costs at Luna's measured $0.055 per study)

Tracked as [GitHub issues](https://github.com/prabakaranc98/systems-discovery/issues) (#1–#19), labelled by track, area, cost and decision.

| # | Unit | Track | Cost |
|---|---|---|---|
| 1 | Finish M002 (meta-search with headroom); fill E013 | C | running |
| 2 | Traversal rule: at most 2 untested hypotheses (finish before branching). Scripted test, then paired against 0.4 on the hidden-variable tasks | A, B | free + ≈ $1 |
| 3 | Successive halving in meta-search (twice the children for about a third more studies). Scripted test | C | free |
| 4 | Ablate the never-firing rules and the prompt text that only restates them; does a leaner prompt do as well? | B | ≈ $1 |
| 5 | Within-study selection by truth-free checks (stability, rollout) as well as validation R² | A | free code + ≈ $1 |
| 6 | Anonymized twins of climate and biology (recall control) | A | ≈ $1 |
| 7 | More hidden-variable and short-data task files, as files; lint and headroom checks | A | free |
| 8 | Meta-search with successive halving on the hidden-variable selection set, 2 generations | C | ≈ $3 |
| 9 | Choose a frontier (F1–F4, [DISCOVERY.md](DISCOVERY.md)) and set its reference and criterion | – | your decision |

## Reading map

Marked **read** only when read in full. Most are known from abstracts or memory so far ([prior-art.md](prior-art.md)).

| Question | Work | Status |
|---|---|---|
| Causal discovery in time series under hidden variables, subsampling, non-stationarity (track A; the field's open problems) | Runge et al. 2019, *Inferring causation from time series in Earth system sciences* (Nat. Commun.); Runge et al. 2023, *Causal inference for time series* (Nat. Rev. Earth Environ.); Gerhardus and Runge 2020, LPCMCI (latent confounders) | unread |
| Causal and equation discovery together | Camps-Valls et al. 2023, *Discovering causal relations and equations from data* (Physics Reports) | unread |
| Identifiability, structural and practical | Peters, Janzing and Schölkopf 2017 (ch. 10); Raue et al. 2009 (profile likelihood) | unread |
| Equation discovery and recall | Brunton et al. 2016 (SINDy); LLM-SR (arXiv:2404.18400); LLM-SRBench (arXiv:2504.10415) | abstracts |
| Agents that verify their own hypotheses | POPPER (arXiv:2502.09858); AutoDiscovery (arXiv:2507.00310); AI co-scientist (arXiv:2502.18864); Kosmos (arXiv:2511.02824) | abstracts |
| Lean harnesses | FreeHand (arXiv:2612.02442); mini-SWE-agent | partly |
| Self-improvement and search over agents (track C) | Darwin Gödel Machine (arXiv:2505.22954); Huxley-Gödel Machine (arXiv:2510.21614); ADAS (Hu et al. 2024); GEPA (arXiv:2507.19457); OPRO; Promptbreeder | abstracts |
| Search and budget allocation | FunSearch; AlphaEvolve; ShinkaEvolve; MAP-Elites (Mouret and Clune 2015); Hyperband (Li et al.) | memory |
| Benchmarks with hidden truth (frontier F1, F2) | CauseMe (Runge et al. 2019); CausalRivers (arXiv:2503.17452); DREAM4 challenge results | unread |

**First reading**, because it bears directly on track A's biggest failure (hidden variables): Runge et al. 2023, and LPCMCI. Read them before writing the next hidden-variable experiment card, so the agent is judged against what the field knows is achievable there.
