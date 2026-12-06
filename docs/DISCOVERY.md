# What counts as a discovery

Accuracy against a known truth shows the machinery works. It does not show that anything was discovered. Recovering the graph of a simulator we wrote, or the textbook ENSO links a model has read about, is **rediscovery** at best and **recall** at worst.

AlphaEvolve's matrix result counts for a different reason. Multiplying 4×4 complex matrices is a well-known problem with a best-known answer: Strassen's 49 scalar multiplications (1969). The system found an algorithm with 48. The criterion is exact and declared in advance, the reference is the best known, and the artifact can be checked by anyone. ShinkaEvolve's circle-packing result is the same kind: a new best on a known problem, with far fewer samples. *Both recalled, not re-read.*

CD² needs the same bar. So results are reported at four levels, and only the fourth is called a discovery.

## The four levels

| Level | Question | Measured by | Where |
|---|---|---|---|
| **1. Implementation** | Does the machinery work, reliably and cheaply? | scripts that reproduce; harness errors; refusals; cost and wall time per study; data boundaries respected | `csd audit`, campaign reports |
| **2. Search** | How well does it search? Measured per test and per study in [HYPOTHESES.md](../results/HYPOTHESES.md): verdicts replayed as decisions, their precision and direction, and the truth-free signals that track them | hypotheses per dollar; refinements after a failure; rivals; replication; time and cost to its best submission; **self-verification accuracy** (are its "supported" and "refuted" verdicts true?); compared with a reference searcher (a fixed pipeline or random program edits) | audit reasoning section; dashboard |
| **3. Discovery quality** | How right is what it found? | accuracy on the *identifiable* part; calibration on the rest; testable implications (interventions, knockouts, implied independences); parsimony | `csd implications`; truth scores; [IDENTIFIABILITY.md](IDENTIFIABILITY.md) |
| **4. Frontier** | What exists now that did not? | a method or a claim that beats the **best known reference** on a **pre-declared, checkable criterion**, on data or systems held out from the search, under the controls below | the frontier ledger (below) |

**Leverage** is level 4 seen from outside: what the new thing lets others do. A method that transfers to systems it was not found on; a model that predicts interventions the references cannot; a forecast skill that changes a decision.

## What to chase

What a loop optimizes is what it becomes. Validation R² is not the target. Chasing it produced a biology model of per-gene thresholds with no causal structure. In order:

| | Discovery loop (one study; truth-free, the agent can measure it) | Meta-loop (one generation; on held-out systems) |
|---|---|---|
| 1 | **Decided, verified claims:** pairs whose status was settled by a severe test (existence with error control; replicated, or checked on unused data) | Self-verification: supported claims true; refuted claims false |
| 2 | **Consequences that hold:** the model rolls out, stays stable when pushed, and its graph and equations agree with it (`check`) | Causal checks: interventions, knockouts, forecast skill against VAR(1) |
| 3 | **Breadth:** how much of the structure was examined at all (coverage of pairs and mechanism classes) | Graph AUROC; tree breadth and depth |
| 4 | Prediction, last | Cost |

No single number decides. A generation that raises one row by lowering another is a trade-off to report, not an improvement.

## The controls a frontier claim must pass

1. **Pre-declared:** the criterion, the reference and the margin are written on the experiment card before the run.
2. **Best known reference:** the strongest published or tuned method on the same data, cited, not a weak baseline of our own.
3. **Held out:** the result is on data or systems the search never touched. Where possible the truth is hidden even from us (a public benchmark that scores submissions).
4. **Not recalled:** it holds on the anonymized twin (variables renamed, domain words removed), so it is not the model's memory of the literature.
5. **Not inherited:** runs start with `playbook = "none"`. C002 showed playbooks carrying earlier answers.
6. **Reproducible and verified:** the artifact (program, equations, model) reruns from the record, and an independent check agrees, e.g. interventions or a second method.
7. **Explained:** what the method or claim does differently, and why it works: knowledge, not just a number.

## Honest status, 2026-12-04

| Level | Status |
|---|---|
| 1. Implementation | Works: 20 parallel studies in 7.5 min for $1.01 (C002). Under 0.3, all 70 recorded scripts reproduce in the audit. Two harness bugs found in the pilot and fixed |
| 2. Search | Measured. Supported claims mostly true; refutations mostly wrong (effect size taken for existence). No reference searcher yet to compare against |
| 3. Discovery quality | Measured on five systems. Particles and grid equations near-exact; interventions confirm particles. Biology weak (3 of 37 knockout effects). Climate graph scores likely reflect recall |
| 4. Frontier | **None yet.** Tier 0's reverse-direction Granger penalty ties the tuned baseline. Time reversal as a test of Granger causality is known (Haufe et al., Winkler et al.; *recalled, not re-read*), so it is rediscovery. The study agents match or beat VAR(1) and Granger, which are weak references, not the best known |

## Where a frontier could come from

Each candidate names the open problem, the reference to beat and the criterion. Problem choice is yours. These are options, not a plan.

| Candidate | Open problem (source) | Reference to beat | Criterion | Why the loop could add something | Risk |
|---|---|---|---|---|---|
| **F1. A time-series causal discovery method** (AlphaEvolve-style: evolve `discover(X) → S`) | Discovery under subsampling, contemporaneous links, hidden confounding and non-stationarity (Runge et al. 2019, *Inferring causation from time series in Earth system sciences*, Nat. Commun.; Runge et al. 2023) | the best published methods on a public benchmark: PCMCI+, LPCMCI, VARLiNGAM and others on CauseMe or CausalRivers | AUROC/AUPRC on benchmark tasks with hidden truth, by dataset family | The program-edit harness and gate already do this on tier 0; the benchmark supplies a real bar and hidden truth | CauseMe's status and terms unverified; the gains may be small |
| **F2. Gene-network inference** (DREAM4, 10 genes) | Network inference from short time series plus perturbations | the DREAM4 challenge's best published scores, using the same data types | AUROC and AUPR against the gold standard, on networks 2–5 held out from search | Combine time series, knockouts and knockdowns in one method; the agent writes the method | The published numbers must be found and matched exactly; small networks |
| **F3. A parsimonious ENSO model** | Interpretable low-order models with skill near complex ones | linear inverse models and VAR at lead 6 on the same indices; published deep-learning skill as context | Niño 3.4 correlation at leads 3–12 on 2016 onwards, per parameter, with the anonymized-twin control | Real data, the current El Niño, a physical story to test (state dependence, asymmetry) | Few events after 2015 (low power); recall of ENSO theory |
| **F4. Identifiability-aware discovery** | Knowing what the data cannot decide (Runge et al. 2023) | none: there is no benchmark yet | Calibration of the agent's identifiability claims against computed cards | A new measurement is itself a contribution | It is a benchmark contribution, not a method frontier |

F1 is the closest analogue of AlphaEvolve: a known problem, published best methods, an exact held-out evaluation, and a harness already built for it. F3 has the most real-world pull and the most ways to fool ourselves.

## Frontier ledger

One row per claimed frontier result, added only when every control above has passed.

| Date | Claim | Criterion | Reference (cited) | Ours | Margin (95% CI) | Controls passed | Card |
|---|---|---|---|---|---|---|---|
| – | none yet | | | | | | |
