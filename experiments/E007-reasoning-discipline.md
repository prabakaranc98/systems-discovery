# E007: Is the agent's self-verification accurate, and does reasoning discipline change it?

**Status:** done (one model, 2 replicates per cell) · **Date:** 2026-12-04 · **Campaigns:** `configs/campaigns/c003-five-systems-fresh.toml` (clean); c002 (inherited playbooks); c001 (pilot) · **Harness:** agent-study 0.3 (`structured`) against 0.2 (`structured-0.2`) · **Model:** gpt-6-luna
**Note:** question, hypothesis and prediction drafted by Claude before the runs, not rewritten after.

## Question

When the agent records a hypothesis as supported, is it true? And does a harness that enforces the reasoning steps change that, on all five systems (particles, grid, EV, biology, climate)?

What 0.3 enforces, on top of the 0.2 lab notebook:
- a **data report first**: a script that reads the data and prints lengths, ranges, missing values and lagged correlations, before any hypothesis;
- **pre-registered criteria**: each hypothesis names the statistic its test will compute and the threshold, before the test;
- **verdicts that follow from the criterion**: "supported" is refused when the value does not meet the agent's own threshold;
- **self-questioning**: "supported" needs `alternatives`, saying what else could produce the result and whether the test rules it out;
- **reproduce on record**: the harness re-runs the script and refuses entries whose numbers it does not print;
- **cite supported only**: a submission may rest only on supported hypotheses.

## Why this matters beyond the toy setting

Prediction scores do not tell whether an agent's claims are right. E005 showed this: predictive selection picked padded equations. An automated scientist is useful only if its "supported" means something. The field names this as open: POPPER (Huang et al. 2025, arXiv:2502.09858) frames LLM hypothesis validation as lacking error control, and proposes sequential falsification with e-values. *Unverified: abstract only; not yet read in full.* Here the truth is known for four of five systems, so the accuracy of the agent's own verdicts can be measured directly, not judged.

- **Field's unknown:** how accurate LLM agents' self-verification is on causal and dynamical claims, and which harness structure improves it.
- **Ours only:** how this model behaves on these systems.

## Hypothesis (written before the runs)

Pre-registration and the alternatives step make the agent test claims that could fail, so supported edge claims are mostly true. Most of the gain comes from refusing post-hoc verdicts. Graph AUROC and held-out R² will be about the same as 0.2, since the feedback (validation R²) is unchanged.

## Prediction

- **Supports it if:**
  - in 0.3 runs, pooled over the systems with truth, at least 80% of the edge claims (`about`) on supported hypotheses are correct, at least 20 points above the share of true edges among the labeled pairs;
  - at least 90% of recorded scripts reproduce in the audit.
- **Refutes it if:**
  - supported-claim accuracy is no more than 10 points above that base rate; or
  - more than 30% of the agent's test records are refused for a verdict that contradicts its own criterion. That would mean it does not reason from its criteria, and the guard is doing the work.
- **Also recorded:** refusals by reason; hypotheses with a rival or a parent; supported tests whose alternatives name a specific threat; cost; graph AUROC and term precision for 0.3 against 0.2 (one replicate, descriptive only).

## Setup

- `uv run csd campaign --config configs/campaigns/c001-five-systems.toml` (10 studies, 10 in parallel, 2 episodes × 2 submissions, $0.30 cap each, $3.00 total).
- One replicate per system and protocol: a first measurement, not an established difference.
- Climate is new: the agent gets NOAA's original files (≤2015) and must read and clean them. It is also scored on Niño 3.4 six months ahead on 2016 onwards, against persistence and VAR(1).

**Note, 2026-12-04, after the pilot (C001):** C001 found two harness bugs.
- Two 0.2 runs crashed when the agent named several scripts in one `program` field, on an entry type that was not checked.
- Climate 0.3 built its files, then hit the step limit in both episodes without calling `submit`: nothing warned it.

Both are fixed in 0.3.1 / 0.2.1:
- a tool error is returned to the agent, not raised;
- the meter warns when 2 steps remain and nothing has been submitted.

The question, hypothesis and prediction above are unchanged. The data for the result now come from C002: the same design on the fixed harness, with 2 replicates. C001 is kept as the pilot (`results/campaigns/c001-five-systems.md`).

**Note, 2026-12-04, after C002:** the structured runs of C001 and C002 inherited playbooks that carried earlier runs' *conclusions*, not only strategies. The grid playbook listed the six true lines; the particles one gave the equation form with coefficients. So those runs measure re-confirmation of inherited claims, not discovery, and their self-verification accuracy is inflated. Both protocols inherited the same playbooks, so 0.2 against 0.3 is still matched.

Fixed in 0.3.2 / 0.2.2:
- playbooks are written in two sections, Strategy and Findings;
- each run inherits `none`, `strategy` (unsplit old playbooks are not passed on) or `full`.

The clean data for this card come from C003: C002 with `playbook = "none"`. C002 is kept and reported as the inherited-knowledge condition.

## Result

**C003** (clean: no inherited playbook): 20 studies, 6.9 min, $1.15. [Report](../results/campaigns/c003-five-systems-fresh.md). C002 (inherited playbooks) is given for contrast: [report](../results/campaigns/c002-five-systems.md). Audits: `results/studies/*.audit.md`; implications: [IMPLICATIONS.md](../results/studies/IMPLICATIONS.md); figures: [DASHBOARD.md](../results/DASHBOARD.md).

**Self-verification, 0.3** (edge claims of hypotheses with a final verdict, on pairs the truth labels):

| | Supported claims true | Claim-weighted share of true edges (guessing) | Refuted claims actually false | Recorded scripts that reproduce in the audit | Records refused for contradicting their criterion |
|---|---|---|---|---|---|
| C003, fresh | **79 of 85 (93%)** | 29% | **6 of 34 (18%)** | 69 of 69 | 0 |
| C002, inherited | 98 of 100 (98%) | 30% | 1 of 14 | 70 of 70 | 0 |

**Outcomes, C003, mean of 2 runs (0.3 / 0.2):**

| System | Graph AUROC | Term precision / recall | Held-out R² | Causal check |
|---|---|---|---|---|
| Particles | 0.89 / **1.00** | 0.47 / 0.77 against **0.82 / 1.00** | 0.570 / **0.622** | interventional R² (3 SD): one run linear (0.27, VAR level), one diverges / 0.88 |
| Grid | 0.84 / **0.98** | 0.31 / 0.60 against **0.97 / 0.97** | 0.574 / 0.575 | 0.99 / 1.00 (linear also 0.99: not identifiable at this size) |
| EV | 0.56 / **0.94** | – | 0.120 / 0.125 | – |
| Biology | 0.52 / 0.51 | – | −0.004 / −0.020 | knockout correlation 0.00 / 0.14 (VAR(1) 0.02) |
| Climate | 0.67 / **0.97** | – | **0.173** / −2.68 (one 0.2 model breaks on 2016 onwards) | Niño 3.4 lead-6: **0.53** / 0.22 (VAR(1) 0.54, persistence 0.23) |

**Against the prediction:**
- **Supported.** 93% of supported edge claims are true, 63 points above guessing. All recorded scripts reproduce. The agent never tried to call a claim supported against its own criterion.
- **But the hypothesis's second half is refuted.** "Graph AUROC and held-out R² about the same as 0.2" does not hold on fresh starts: 0.3 is worse on the graph in 4 of 5 systems, and worse on equations in both simulated systems.

**Intermediate observations (audits, traces):**
- **Refutations are mostly wrong (28 of 34).** The criteria test effect size, not existence. In particles (C002, r0), the neighbour coupling was refuted at "fractional MSE gain > 0.01" (measured 0.0086), while its fitted coefficient was 0.30 ± 0.01 across folds.
- **0.3 graphs are sparse.** They list only supported edges: EV 1 edge (0.2: 8), climate 1–4 (0.2: 12–16), biology 0–1. "Not shown" became "not there".
- **Less reach.** One fresh 0.3 particles run never found the cubic term: both its submissions are linear. 0.3 runs spent their steps on careful tests of few claims; none tested a hypothesis twice.
- **Inheritance hid all of this.** With C002's playbooks, both protocols reached the same particles model, and biology's knockout correlation was 0.45–0.53. Fresh, it is 0.00–0.14.

## Interpretation

- **What changed in our understanding:** reasoning checks make the agent's *positive* claims trustworthy, but not its discoveries. Under a fixed step budget they trade reach for rigor. And the agent's main inference error is not post-hoc verdicts, which never happened. It is **taking a small effect for no effect**, which then propagates into sparse graphs and missing terms.
- **Still unknown:**
  - whether the trade-off is a property of this model's capacity (a stronger model may afford both);
  - whether existence tests with error control fix the refutations without giving up the 93%.
- One model, two replicates per cell: the direction is clear on the graph, the sizes are not established.

## Next

- **E008, existence tests:** an edge claim's criterion must be a test with error control (interval, p-value or e-value), with magnitude reported separately. The graph ranks all pairs: supported claims on top, untested pairs by a screening statistic, refuted pairs at the bottom. Prediction to write before the run: refutation accuracy above 70% without supported-claim accuracy falling below 85%.
- **E009, model:** the same design with `gpt-6-sol` (20× the price per token): is the rigor–reach trade-off a capacity limit?
- Parsimony and stability selection (from E005) moves to E010.
