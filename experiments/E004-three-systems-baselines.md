# E004: Three systems, both targets, baselines only

**Status:** done (exploratory; no LLM) · **Date:** 2026-12-04 · **Notebook:** [notebooks/01_three_systems.ipynb](../notebooks/01_three_systems.ipynb) · **Results:** [results/systems/initial_results.md](../results/systems/initial_results.md)

## Question

On three systems, a physical, an energy and a vehicle system, how well do standard methods recover the **causal graph** and the **dynamics**? Where is the room for an LLM-guided discovery to do better?

## Hypothesis (written before the run)

None written; exploratory. The run sets the bar for later LLM experiments.

## Setup

| System | Data | Truth |
|---|---|---|
| Particles: 4 coupled particles in double wells, Langevin | Simulated; search seeds 0–2, held-out 100–101; 200 s each at 0.05 s | Full graph and coefficients |
| Grid: 5 swing-equation buses, 6 lines | Simulated the same way; ω for every bus, φ relative to bus 1 | Full graph, sine coupling, coefficients |
| EV: Vehicle Energy Dataset, 3 EVs | Real: 404 drives, 73.7 h, 1 s; split by drive 60/20/20 | Partial: vehicle physics |

**Methods:**
- conditional Granger (lags 1–3, stacked over segments);
- SINDy (STLSQ, threshold 0.1; a polynomial library to degree 3 for particles, sines of angle differences for the grid);
- VAR(1);
- EV physics fits.

## Result

| System | Graph AUROC: Granger | Graph AUROC: implied by SINDy | SINDy terms recalled / precision | One-step R²: SINDy / VAR(1) |
|---|---|---|---|---|
| Particles | 0.988 | 1.000 | 86% / 53% | 0.283 / 0.095 |
| Grid | 1.000 | 0.913 | 77% / 43% | 0.281 / 0.300 |
| EV (real) | 0.708 on physics-labeled pairs (labels revised after a first look; see below) | – | – | – / 0.087 |

**EV physics on held-out drives:**
- capacity **61 Ah**, from charge counting (R² 0.18, because SOC comes in 1% steps);
- internal resistance **0.095 Ω** (voltage model R² 0.80);
- power demand R² 0.69, with AC at −1.05 kW per kW (−1 expected) and a v·a coefficient implying about 1,230 kg.

## Interpretation

- **Particles.** The graph is easy (Granger 0.988). SINDy's equations are close: the v2 equation's x2³ coefficient is −3.84 against a true −4. They also carry small spurious terms such as v4 and x2²·v2. Room for discovery: exact equations, and recovery from positions only.
- **Grid: an identifiability limit.** SINDy mixes φ with sin φ, with large linear coefficients that cancel the sines, because the system stays near its operating point, where sin φ ≈ φ. Small fluctuations cannot tell linear from sine coupling. Room for discovery: methods that know they cannot tell, or that ask for disturbances or interventions.
- **EV: my physics labels were partly wrong, and the data corrected them.**
  - I had labeled speed → current, the demand-side identity. Granger found current → speed, which is the temporal mechanism: motor current is torque, and torque precedes motion. Both directions are real.
  - Acceleration, derived from speed, gave identical degenerate scores, so it is used only in the physics fits.
  - AUROC was 0.557 with the first labels and 0.708 after correcting them. Because the labels were revised after seeing the data, **0.708 is not an independent test.** The next EV evaluation must fix its labels before looking.
- **What counts as discovery here:** not tuning these baselines, but a program of any kind (fitting, simulation, a new identification method) that beats them on held-out data:
  - exact equations;
  - partial observation;
  - separating causal structure from confounding by the trip;
  - physical constants that hold across drives and temperatures.

## Next

- E005: the agent harness on these three systems, with an open-ended program (graph, equations, model) scored against these baselines.
- Fix the EV labels before that run, and keep them fixed.
- Later: synthetic priors (simulation-based pre-training data for discovery). Not now.
