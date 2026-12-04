# E006: Does a structured protocol improve discovery over free-form work?

**Status:** done · **Date:** 2026-12-04 · **Harness:** agent-study 0.2 (`--protocol structured`) against 0.1 (`--protocol free`, E005) · **Model:** gpt-6-luna
**Note:** hypothesis and prediction drafted by Claude before the runs, not rewritten by you.

## Question

On the same four systems, same model and same budget, does a structured protocol beat free-form shell work? The protocol is:
- observe, hypothesize, test, decide, submit, every step recorded;
- `submit` refused before a tested hypothesis;
- offline method cards;
- a playbook carried across runs.

## Hypothesis (written before the runs)

Forcing a hypothesis and a test before each submission makes the agent check its claims against data. So the structured protocol gives graphs and equations that are more accurate against the truth: higher graph AUROC, higher term precision. Its held-out R² will be similar, since the feedback is the same validation R² in both. It costs more tokens per submission.

## Prediction

- **Supports it if:** across the systems both protocols ran, structured beats free on graph AUROC in at least 3 of 4 systems, and on equation-term precision in both simulated systems.
- **Refutes it if:** structured is no better on graph AUROC in at least 3 of 4 systems.
- **Also recorded:**
  - cost per run;
  - hypotheses per run, and the share supported or refuted;
  - whether the cited hypotheses match what the submitted files claim;
  - the playbook after each run.

## Setup

- `uv run csd study --system {particles,grid,ev,biology} --exp E006 --protocol structured --episodes 3 --submissions 2 --budget 0.30`
- Free-form comparison: E005 runs (particles, grid, EV), plus biology with `--protocol free --exp E005`.
- One run per system per protocol, so this is a first look, not an established difference.

## Result

Structured runs (agent-study 0.2): `20261204-125536-study-particles`, `-125537-study-grid`, `-125534-study-ev`, `-125533-study-biology`. Free runs: the E005 cards. Chosen submission (best validation R²), scored against the truth afterwards. The audit is `uv run csd audit`; implications are `uv run csd implications`.

| System | Graph AUROC: structured / free | Term precision / recall: structured / free | Held-out R²: structured / free | Interventions or knockouts: structured / free (VAR(1)) | Submissions | Cost |
|---|---|---|---|---|---|---|
| Particles | 1.000 / 1.000 | **69% / 82%** against 33% / 100% | 0.622 / 0.622 | 0.978 / 0.997 (0.30) | 2 / 5 | $0.10 / $0.11 |
| Grid | 0.955 / **1.000** | 93% / 93% both | 0.576 / 0.576 | 0.999 / 0.999 (0.994) | 3 / 5 | $0.09 / $0.11 |
| EV | 0.938 / 0.938 | – | 0.127 / **0.144** | – | 1 / 6 | $0.08 / $0.06 |
| Biology | **0.628** / 0.466 | – | 0.080 / 0.035 | knockout correlation **0.53** / 0.20 (0.02) | 2 / 5 | $0.09 / $0.09 |

**Against the prediction:**
- "Structured beats free on graph AUROC in at least 3 of 4 systems": **refuted.** Better on 1 (biology), tied on 2, worse on 1 (grid).
- "And on term precision in both simulated systems": **refuted.** Better on particles (69% against 33%), tied on the grid.

**Also recorded:**
- **Hypotheses per run:** 6–9, with 1–4 supported.
- **The audit:**
  - one observation before the first hypothesis in every run;
  - submissions citing hypotheses that were never supported;
  - recorded tests that reproduce when re-run: 25 of 29;
  - some EV scripts ran other, mutable scripts.
- **Submissions:** the structured runs used fewer (8 against 21) at about the same cost.

## Interpretation

- **Recording a protocol is not the same as reasoning by it.** The lab notebook made the path traceable, and the audit could then see its weaknesses: little exploration, unsupported citations, unreproducible tests. The truth-scored outcomes barely moved, because the feedback was the same.
- **Where it moved, it moved toward parsimony:** fewer submissions, and on particles fewer spurious terms.
- **This forced agent-study 0.3** (E007): the checks enforce how claims are made (data report first, pre-registered criteria, verdicts from criteria, alternatives, re-run on record), not only that they are recorded.

## Next

E007: are the agent's own verdicts true, and do the 0.3 checks change that?
