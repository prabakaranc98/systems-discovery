# Study: grid · `20261204-141507-study-grid-structured-0.4-90400-c005-v04-luna-r0`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0689 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.913 | 87% / 68% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.587 | 0.575 | 0.913 | 87% / 68% | Relative phase angles advance by the observed local frequency differences at each sample (H1). Frequency increments have substantial predictive dependence on sinusoidal phase-difference features beyond local damping (H2) |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (3 supported, 1 refuted), 4 tests, 2 decisions; 194 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 3 separate recordings of 4000 rows each (200 s at 0.05 s); nine variables, no missing values. w ranges roughly -1.5..1.45 Hz deviations, phases roughly -1.15..0.58 rad. Strong level autocorrelation (~0.973–0.996). Lagged state-to-next-increment correlations show dominant own-frequency d | inconclusive |
| H1 | 1 | hypothesis | Each relative phase phi_i advances according to the local frequency difference w_i-w1 at the sampling interval, with a common kinematic coefficient. · predicts: A regression of one-step phase increments on w_i and w1 fitted on two recordings will predict the held-out third recording with pooled R² > | inconclusive |
| T1 | 1 | test | tests H1 with `test_phase.py`: heldout_phase_increment_R2=0.988417; all fitted local coefficients 0.04947–0.04966 and reference coefficients -0.04954–-0.04967; maximum deviation from +/-0.05 is 0.000526. | supported |
| H2 | 1 | hypothesis | Frequency changes are driven in part by pairwise sinusoidal phase-difference terms, in addition to local frequency damping; a model with phase-coupling terms generalizes across separate recordings better than a self-frequency-only model. · predicts: A joint swing-form model fitted on two recordings  | inconclusive |
| T2 | 1 | test | tests H2 with `test_swing.py`: LOO folds (baseline self-only R², coupled R²): rec0 (0.01165, 0.27497), rec1 (0.01197, 0.26971), rec2 (0.01283, 0.23416). Mean coupled R²=0.259614; mean self-only R²=0.012150; gain=0.247464. | supported |
| H3 | 1 | hypothesis | The phase difference across buses 1 and 4 contributes directly to both endpoint frequency changes (the bus-1 endpoint enters through phi4 relative to the reference). · predicts: Removing the shared 1–4 sine-coupling coefficient will reduce mean leave-one-recording-out frequency-increment R² by more  | inconclusive |
| T3 | 2 | test | The registered H3 leave-one-recording-out ablation was run. Mean R² loss from deleting the shared 1–4 coupling was 0.00002394, far below the preregistered 0.02 threshold (fold losses 0.000122, -0.000197, 0.000147); H3 is refuted as a predictive-magnitude claim. The full model is effectively unchange | refuted |
| H4 | 2 | hypothesis | The 2–3 phase coupling is predictively important in the joint pairwise swing model beyond the other candidate phase terms. · predicts: Removing the shared 2–3 coupling coefficient reduces mean leave-one-recording-out frequency-increment R² by more than 0.02. · refines H2 | inconclusive |
| T4 | 2 | test | The 2–3 phase-coupling ablation increased error in each held-out recording. The mean full-minus-drop held-recording R² was 0.02133175, just above the preregistered >0.02 cutoff, supporting H4 as a predictive contribution in this shared-parameter model. | supported |
| D1 | 2 | decision | Use the physically structured pooled swing/kinematic model as the submission model: it has better training one-step change R² than persistence and strong stable rollouts, and it matches the supported phase-advance and phase-mediated frequency findings. Correct the derivative equation signs to exactl | inconclusive |
| D2 | 2 | decision | Keep submission #1 rather than spending the remaining submission on a mostly linear/blended alternative. Its validation R² (0.5873) is effectively at the provided VAR reference (0.5880), while the model retains interpretable phase coupling and passed rollout/stability checks. A training-only LOO ens | inconclusive |

Sessions: [s01](20261204-141507-study-grid-structured-0.4-90400-c005-v04-luna-r0/s01.md) · [s02](20261204-141507-study-grid-structured-0.4-90400-c005-v04-luna-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

Observed 3 training recordings, each 4000 samples at 0.05 s, no missing values. Levels have strong autocorrelation. Report script: `report.py`.

Tested H1: exact relative-angle kinematics. Fit Δphi_i on w_i and w1 in recordings 0–1, predicted recording 2; R²=0.9884, coefficients approximately +0.05 and -0.05 for all four angles. Supported (T1).

Tested H2: pairwise sine phase-coupling model for frequency increments. Leave-one-recording-out, shared pairwise coupling model had mean Δw R²=0.2596 vs 0.0122 for self-frequency-only, folds each ~0.234–0.275. Supported as an aggregate predictive claim (T2), but the test does not identify each edge individually. A follow-up edge-1–4 ablation test had average heldout ΔR² only 0.000024 (not recorded as a test due to step limit); this warns of redundancy/collinearity and means do not overclaim a complete graph.

Files created: `model.py`, `equations.json`, `graph.json` via `make_submit.py`. They were not checked or submitted. Important fix before submission: in equations.json `w1..w5`, the sine coefficient signs for the first endpoint i in each pair may disagree with model.py. Ensure equations exactly match the model’s convention and run `check` before `submit`. `make_submit.py` fits shared sine couplings, target intercepts and damping; model predicts discrete increments with fitted parameters and exact phase kinematics.

H3 (edge 1–4 predictive contribution >0.02 heldout R²) was recorded but not tested. Its exploratory script `test_edge14.py` gave drops near zero, so likely inconclusive/refuted under this constrained model; check before claiming topology.
```
