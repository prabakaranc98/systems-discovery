# Tiers: the ladder from easy to hard, with a bar for each

Each tier adds one thing the agent must handle. A tier is **passed** when its bar is met on systems held out from any tuning, with intervals, by the setup in use. The next tier is the first one not passed.

| Tier | Adds | Systems | Bar to pass | Status |
|---|---|---|---|---|
| 0 | Causal structure, linear | tier-0 motifs (`tier0-hard`) | beat the tuned Granger baseline on held-out AUROC | **tied, not beaten** (E001–E003) |
| 1 | Nonlinear dynamics, fully observed | particles, grid, chain3, fhn2, lorenz3 | graph AUROC ≥ 0.95; term precision ≥ 0.8; interventional R² ≥ 0.9 (where computable) | **mostly passed.** Graphs about 1.00 everywhere; particles and grid equations near-exact with Sol, weaker with Luna (precision 0.47–0.85); interventions 0.84–0.99 on particles |
| **2** | **Hidden variables** (unobserved mediators and common causes) | chain4-hidden, common-cause (+ more task files, #19) | supported *direct*-edge claims ≥ 0.8 true; graph AUROC at least a latent-aware baseline's (LPCMCI) on the same data; spurious edges through hidden variables flagged as undecidable, not supported | **failing:** 31 of 33 studies supported a spurious edge; graph AUROC 0.59–0.75 |
| 3 | Little data, with interventions | biology (DREAM4: 3 series × 21 points, plus knockouts) | knockout correlation and graph AUROC above VAR(1) and Granger beyond noise | **failing:** graph at chance; knockouts 0.00–0.39 |
| 4 | Real data, partial truth | EV, climate; later CausalRivers, Causal Chambers | above baselines on labelled pairs **and** on the anonymized twin (recall control); a truth-free causal check passes (implied independences, invariance) | **not established:** EV 0.56–0.94 depending on setup; climate likely recall |
| 5 | Frontier | one of F1–F4 ([DISCOVERY.md](DISCOVERY.md)) | beat the best *known* method on a criterion set in advance | **none** |

## Why tier 2 is next, and what it needs

Tier 1 is mostly passed, and tier 2 is where real systems live: there is almost always something unobserved (EV: grade, wind, driver; climate: the subsurface ocean). The failure is now precisely understood (issue #1):
- **In 31 of 33 studies on the hidden-variable tasks the agent marked the spurious link supported,** and **in all 31 its own alternatives named an unobserved common cause.** For example: "a latent common cause … can make u2 a proxy for an unobserved driver … cannot distinguish direct causation from hidden confounding. The result supports a predictive edge."
- 44 of the 57 statistics behind those verdicts were proper significance tests.

**The agent is aware, and its statistics are sound; the claim level is wrong.** It tests "does u1 help predict u2", calls that supported, and the graph asks only "source drives target". The steps, in order:
1. ✅ tested (E015): **graph +0.09 and supported claims +0.11, neither established; 6 of 8 studies still support the spurious edge.** The agent took up the vocabulary, not the problem. **Make the claim level explicit** (issue #20; a goal and interface change, not a method recipe): *predictive* (one variable's past helps predict another's) and *direct* (holds even allowing for unobserved common causes) are different claims. The graph lists direct edges; a predictive link that a hidden cause could explain is ranked below them. A single prompt change, tested paired (E015, about $0.65).
2. **A tier-2 baseline from the field** (issue #21): LPCMCI (latent-confounder causal discovery for time series) on the same data, so the bar is what is achievable, not zero. Read the paper first (#15).
3. **More tier-2 tasks** (#19): mediators, confounders, short data. Training and test tasks kept apart.

## Moving up

A tier is passed by a setup, not by one lucky run. Two replicates per system at least, on systems not used to tune the setup, with the interval clear of the bar. Passing a tier makes its systems part of the regression suite: later changes must not fail them.
