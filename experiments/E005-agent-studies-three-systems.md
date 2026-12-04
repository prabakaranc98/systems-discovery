# E005: Can an agent discover both the graph and the dynamics of three systems?

**Status:** done (particles, grid, EV; biology added later with the free protocol) · **Date:** 2026-12-04 · **Harness:** agent-study 0.1 (`csd study`) · **Model:** gpt-6-luna
**Note:** hypothesis and prediction drafted by Claude before the runs, not rewritten by you. The EV physics labels were fixed before this experiment and are not to be changed after it.

## Question

Given only a system's recordings and a plain description (no equations, no graph, no truth-based feedback), can an LLM agent with a sandboxed shell discover the causal graph **and** the dynamics of particles in double wells, a swing-equation power grid, and real EV drives? How does it compare with the baselines?

## Hypothesis (written before the runs)

The agent writes its own analysis code, and its only feedback is predictive (validation R²). So it will:
- (a) match or beat a linear VAR(1) on held-out one-step R² on all three systems;
- (b) recover the simulated systems' graphs well, at AUROC 0.9 or more, but not beat Granger (0.99–1.00);
- (c) write equations with fewer spurious terms than SINDy (higher precision) but miss more (lower recall);
- (d) on EV, give a model that beats VAR(1), and a graph that does not reach Granger's 0.708 on the physics-labeled pairs.

The agent may recognize the particles and grid systems by name (double wells, swing equation): **recall, not discovery**. Its equations are therefore compared with what a textbook would give.

## Prediction

- **Supports it if:**
  - (a) holds on all three systems;
  - (b) the simulated graphs reach 0.9 or more without beating Granger;
  - (c) precision is above SINDy's (53%, 43%) and recall below it (86%, 77%).
- **Refutes it if:**
  - the agent's model loses to VAR(1) on held-out data; or
  - its graphs fall below 0.8 on the simulated systems.

## Setup

- `uv run csd study --system {particles,grid,ev} --exp E005 --episodes 3 --submissions 2 --budget 0.30`
- **Truth-free selection:** the submission with the best validation R². It is scored afterwards against the truth and the baselines on the same held-out data.
- **Metric:** one-step R² of predicted changes, averaged over variables, so heater watts and speed count equally.
- **Baselines** (same held-out data):

  | System | Granger AUROC | SINDy terms (recall / precision) | VAR(1) R² | SINDy R² |
  |---|---|---|---|---|
  | Particles | 0.988 | 86% / 53% | 0.522 | 0.620 |
  | Grid | 1.000 | 77% / 43% | 0.575 | 0.563 |
  | EV | 0.708 | – | 0.093 | – |

## Intermediate results

Runs: `20261204-124115-study-particles`, `20261204-124115-study-grid`, `20261204-124113-study-ev`. Reports, with every submission and session transcripts: `results/studies/`.

- **Particles.** By episode 1 the agent had fitted second-order dynamics with x and x³ restoring terms, damping, and nearest-neighbour coupling. Its submission #1 already had 100% term recall at **85% precision**. Later submissions added terms that raised validation R² by 0.001 and dropped precision to 33–46%.
- **Grid.** The agent fitted a "shared antisymmetric sinusoidal coupling". Without being told the topology, it found **exactly the six lines** (1–2, 1–5, 2–3, 2–4, 3–4, 4–5), with coupling about 2 and damping about 0.4, both true.
- **EV.** It modelled traction and battery as coupled subsystems ("motor current drives speed changes, terminal voltage responds to current"). It tried tree ensembles. Three of six submissions failed because the sandbox allows numpy and scipy only, and the failure message did not say why clearly enough.

## Result

| System | Graph AUROC: agent / Granger | Terms recalled / precision: agent / SINDy | Held-out R²: agent / VAR(1) (SINDy) | Cost |
|---|---|---|---|---|
| Particles | **1.000** / 0.988 | 100% / 33% (chosen; #1 was 100% / 85%) against 86% / 53% | **0.622** / 0.522 (0.620) | $0.11 |
| Grid | **1.000** / 1.000 | **93% / 93%** against 77% / 43% | 0.576 / 0.575 (0.563) | $0.11 |
| EV | **0.938** / 0.708 | – | **0.144** / 0.093 | $0.06 |
| Biology (DREAM4, added later) | 0.466 / **0.753** | – | **0.035** / −1.967 | $0.09 |

**Biology** (`20261204-130245-study-biology-free-76354`): the graph is below chance and below Granger. The agent says so in its own notes: with three short training series, "a sparse causal graph is not reliably identifiable", so it fell back to a heavily regularized cubic model. Its held-out R² is barely positive, but VAR(1) is far worse. On the DREAM4 knockouts (`csd implications`, added after the run) its model's predicted changes correlate 0.20 with the measured ones (VAR(1): 0.02).

**Against the prediction:**
- (a) The model beat or tied VAR(1) on all three: **supported**.
- (b) "Graphs ≥ 0.9 but not beating Granger": **refuted, in the agent's favor**: 1.000 against 0.988 on particles, a tie on the grid.
- (c) "Higher precision, lower recall than SINDy": **refuted**. On the grid both are higher. On particles recall is higher, and precision is lower only for the chosen submission.
- (d) "EV graph below Granger": **refuted, in the agent's favor**: 0.938 against 0.708.

## Interpretation

- **The agent matched or beat every baseline,** on both targets, with truth-free feedback, for about $0.10 per system.
- **Predictive feedback cannot select structure.** On particles, the 85%-precision equations and the 33%-precision equations score almost the same validation R² (0.622 vs 0.623), and the harness chose the latter. This is the trade-off between parametric and non-parametric, observed directly: prediction is not identification. Selection needs parsimony or stability, not R² alone.
- **Recall or discovery is unresolved.** The descriptions named the domain, and the agent named the systems ("Duffing oscillators", "swing equation"). The topology and the EV edges came from data, not from the prompt. But the equation forms may be recalled.
- **On real data, LLM priors help.** The EV graph at 0.938 against Granger's 0.708 is on labels fixed before the run. Part of that is likely physics knowledge carried by the variable names; it is not separated here.

**Note, 2026-12-04, from `csd implications` (added after the run):** under a 3 SD intervention, the chosen particles model (33% term precision) responds almost exactly like the true system: interventional R² 0.997, against VAR(1)'s 0.30. The padded terms have small coefficients, so they barely change the response to pushes of this size. Term precision and interventional correctness measure different things.

## Next

- **E006:** does the structured protocol change this? Done: see its card.
- **E008** (renumbered: E007 became the reasoning-discipline experiment): selection with parsimony or stability (e.g. a penalty on the number of terms, or coefficients stable across recordings) instead of validation R² alone.
- **Recall controls:** anonymized descriptions and variable names; transformed systems.
- **Harness:** a clearer failure message when a model imports something the sandbox does not allow.
