# E011: Does selection matter in the meta-loop?

**Status:** planned; needs tier 1b systems first, and your go on the budget (about $8) · **Date:** 2026-12-04
**Note:** design drafted by Claude; question, hypothesis and prediction to be confirmed by you before any run.

## Question

With the same analyst and the same budget, does how the meta-loop *selects* parents change what it finds, on systems the search never sees?

## Why it matters

E010: generations improved what the analyst diagnosed but did not keep their gains. Generation 2 lost part of generation 1's. In the Darwin Gödel Machine's ablations, replacing the open-ended archive with "always the latest" cut SWE-bench from 50% to 23% (abstract; unverified). Before adding branching, quality-diversity or code-level changes, find out whether selection alone matters here.

## Design

- **Systems, split three ways:**
  - training (the analyst sees them): particles, grid, biology;
  - selection (parent choice and gates): two new tier 1b simulated systems, e.g. Lotka-Volterra and FitzHugh-Nagumo;
  - test (reported once, at the end): EV, climate, and one more tier 1b system, e.g. Lorenz.
- **Arms**, each starting from gen-0 (0.4), 3 generations:
  1. single lineage, always accept (E010's design);
  2. gated hill-climb: a child replaces its parent only if it is not worse on the selection systems on any measure in DISCOVERY.md;
  3. Pareto archive: 2 children per generation; parents sampled from the Pareto front over the selection systems; the analyst sees the archive's history.
- **Also run:** gen-0 and the 0.2 lab notebook, 3 replicates each, as no-meta-loop baselines.
- **Replicates:** 3 per system per evaluation.
- **Report:** best-so-far on the test systems against cumulative cost, with intervals.

## Budget

About 14 evaluations of 8 systems × 3 replicates ≈ 24 Luna studies each at about $0.06, so roughly $20 at full scale. Trimmed to 2 replicates and staged screening (DGM), about $8, plus about $0.6 for the analyst (gpt-6-sol).

## Hypothesis and prediction

_To be written with you before the run._
