# Identifiability and testable implications

Accuracy alone does not say whether a discovery is right. Two more questions come first:

1. **Can the data decide the question at all?** That is identifiability. If two different graphs, or two different equations, fit the data equally well, being "accurate" on that part is luck. Claiming it confidently is an error even when it happens to match the truth.
2. **Does the discovered model survive the consequences it implies?** These are its testable implications: independences it predicts, responses to interventions, mechanisms that should stay the same across regimes. A model can predict well one step ahead and still fail all of them.

Both apply to causal inference and to system dynamics, in different forms. This note sets out the structure CD² uses for both, and how each part is scored.

**Position papers and sources:**
- Camps-Valls et al. 2023, *Discovering causal relations and equations from data*, Physics Reports 1044, treats causal discovery and equation discovery as one programme.
- Runge et al. 2023, *Causal inference for time series*, Nature Reviews Earth & Environment, lists the open problems that matter here: contemporaneous effects, subsampling, hidden confounding, non-stationarity.

*Both unverified: not yet read in full.* The identifiability results cited below are textbook results (Peters, Janzing and Schölkopf 2017, ch. 10; Ljung 1999; Raue et al. 2009), cited from memory until re-read.

## 1. Three layers per system

| Layer | Causal (graph) | Dynamics (equations) |
|---|---|---|
| **Assumptions** (do they hold?) | causal sufficiency (no hidden common causes); faithfulness; no contemporaneous effects at this sampling rate; stationarity | the model class contains the truth; all states observed; the data excite the dynamics (persistent excitation) |
| **Identifiability** | under those assumptions, the lagged summary graph is identifiable from observational data (Granger, PCMCI). Contemporaneous links: only up to Markov equivalence, unless non-Gaussian (VAR-LiNGAM). Hidden confounders: only a partial graph. Subsampling: only a class of graphs | **structural**: unique parameters from perfect data in this model class (for models linear in their parameters: the library has full rank along the trajectories). **practical**: unique enough from *this* finite, noisy data (condition number, variance inflation, profile likelihood) |
| **Testable implications** | the conditional independences the graph implies (no edge a → b means a's past is independent of b, given b's parents); responses to interventions | out-of-regime prediction; responses to interventions; the same mechanism across recordings or decades (invariance) |

## 2. The five systems

What each system's data can and cannot identify. The evaluator holds this as an identifiability card: the answer key for what is decidable. The agent never sees it. Entries marked *computed* come from a check, not a judgement.

| System | What breaks | Graph | Dynamics | Implications we can test |
|---|---|---|---|---|
| particles | nothing by design; a particle that stays in one well makes x and x³ nearly collinear | identifiable | structural yes; practical per term: *computed* (variance inflation of each true term on train) | simulated interventions (clamp a particle) |
| grid | sin(φᵢ − φⱼ) ≈ φᵢ − φⱼ near equilibrium (seen in E004) | identifiable | the coupling is identifiable; its nonlinearity is not, from small swings | simulated line trips and load steps |
| EV | hidden drivers: road grade, wind, the driver | partial: only the labeled pairs score | mass, drag and rolling resistance combine without grade: some combinations only | invariance across vehicles and trips; sign constraints from physics |
| biology | 21 points per series at Δt = 50; 10 genes; few recordings | many edges practically unidentifiable | weakly identified | **knockout and knockdown steady states** (DREAM4 provides them) |
| climate | monthly means of fast wind–SST coupling (contemporaneous); decadal non-stationarity; about 10 El Niño events in 1980–2015; labels from theory, not ground truth | lagged links (recharge: WWV leads Niño 3.4 by months) yes; the same-month wind ↔ SST direction no | low-order oscillator: practical only | Niño 3.4 lead-6 forecast out of regime (2016 onwards, including 2023–24 and 2026); invariance across decades |

## 3. What the evaluator computes for every submission

The order is the order of work. Every item is evaluator-side, so it can also re-score past runs.

1. **Interventional accuracy.**
   - Particles and grid: the evaluator applies do(xᵢ := c) to the true simulator and to the agent's `model.py` (iterate `predict`, clamping xᵢ), then compares the responses.
   - Biology: the agent's model predicts the knockout steady states, compared with DREAM4's measured ones.
   - This is the direct test of a causal claim, and one-step R² does not measure it.
2. **Implied-independence pass rate** on held-out data. For each pair the submitted graph says is *not* an edge, test whether a's lags add to b's prediction, given b's parents in the submitted graph. Report the share of implied independences that hold, and of implied dependences that hold. It needs no truth, so it works on EV and climate too.
3. **Practical identifiability of the truth** on the given data:
   - per true term, the variance inflation against the library on train;
   - for the graph, the oracle ceiling: Granger with the true lags at this T.
   - Terms and edges past a threshold are marked *not identifiable from this data*.
4. **Split scores.**
   - Graph AUROC and term precision/recall on the identifiable part.
   - Separately, the share of confident claims on the non-identifiable part. Confidence there is an error, whatever the truth.
5. **Invariance.** Refit the submitted structure per recording (EV, biology) or per decade (climate) and report how stable the coefficients are.

## 4. What the agent must say (agent-study 0.4)

A submission adds `identifiability.json`. For each edge and term it claims, it gives:
- a status: identified, partly identified, or not identified from this data;
- the reason: hidden variable, contemporaneous at this sampling, collinear terms, too little data, non-stationary;
- the check that supports the status.

This is scored against the identifiability card:
- **agreement**, per item;
- **calibration**: do "not identified" items coincide with the card's non-identifiable part?

An agent that says "the wind ↔ SST direction cannot be decided from monthly means" is right, and that is a finding. An agent that picks a direction confidently is wrong, even when the direction matches the theory.

## 5. Why it matters beyond the toy setting

On real systems, most of the interesting structure is only partly identifiable: hidden drivers in EV, aggregation in climate, short series in biology. An automated scientist that cannot tell decidable from undecidable will report artefacts as discoveries. The field's open problem is doing discovery under these violations (Runge et al. 2023). What is ours is measuring whether an LLM agent *knows* where the line is.
