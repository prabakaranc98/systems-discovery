# Study: biology · `20261204-150032-study-biology-structured-0.4-87376-c009-gen3-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0624 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.470 | – | -0.025 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.026 | -0.025 | 0.470 | – | The model is a strongly shrunk one-step predictor, not an identified regulatory network. Its limited aggregate prediction usefulness was tested out-of-recording on training recording 2 (H3); it does not identify any dire |

## Discovery trace (lab notebook)

1 observations, 3 hypotheses (1 supported, 2 refuted), 3 tests, 4 decisions; 172 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training: 3 separate recordings, 21 rows each (63 total), each t=0..1000; validation: 1 recording, 21 rows, same t range. 10 genes G1..G10; normalized expression units and 50 time-unit sampling from brief. CSV parsing only; no rows/cells dropped; no native files, alignment, or decoding; zero missing | inconclusive |
| H1 | 1 | hypothesis | At least one of the nine other genes has a directionally consistent out-of-recording predictive association with G5's next-step change after controlling for G5's current level and coarse perturbation-time trend; this is predictive evidence, not a causal claim. · predicts: Screening the two training  | inconclusive |
| T1 | 1 | test | tests H1 with `confirm_screen.py`: Train recordings 0-1 selected G3 as best of nine sources for predicting ΔG5 after adjustment (screen residual correlation +0.274723). In held-out training recording 2, G3 coefficient was -0.337764 (SE 0.330599), t=-1.021673, df=14; signed t=-1.021673, one-sided p=0 | refuted |
| D1 | 1 | decision | H1's pre-registered cross-recording screen failed for ΔG5; do not infer no gene drives G5. Follow a distinct target branch rather than retuning G5: test whether any gene selected using recordings 0–1 predicts ΔG4 in unused recording 2 beyond G4's current level and coarse perturbation-time controls.  | inconclusive |
| H2 | 1 | hypothesis | At least one of nine non-G4 genes, selected only on training recordings 0–1, provides out-of-recording linear predictive information for ΔG4 beyond G4's own current value and coarse time/perturbation-phase controls. · predicts: Candidate with maximum absolute adjusted residual correlation in recordi | inconclusive |
| T2 | 1 | test | tests H2 with `confirm_G4.py`: Using recordings 0–1 the selected ΔG4 source was G2 (residual correlation +0.286050). On held-out recording 2, coefficient +0.374919, SE 0.272660, t=1.375043, df=14; signed t=1.375043 and one-sided p=0.095362, below registered threshold 2.1. No individual edge inferenc | refuted |
| D2 | 1 | decision | Both pre-registered selected-source predictive tests failed their usefulness thresholds; do not encode those associations as verified causal graph edges. Need a low-complexity candidate model, evaluated with recording-level training cross-validation and tool diagnostics. The observational data are t | inconclusive |
| H3 | 2 | hypothesis | The previously specified ridge predictor (alpha=1000), trained only on training recordings 0–1, predicts the aggregate next-step changes of the 10 genes better than persistence on unused training recording 2; this is an out-of-recording prediction claim, not a causal or individual-edge claim. · pred | inconclusive |
| T3 | 2 | test | tests H3 with `test_ridge_cv.py`: heldout_recording=2; training_recordings=0,1; transitions_train=40; transitions_test=20; alpha=1000
per_gene_heldout_mean_R2=G1:0.0180576283,G2:0.0293937189,G3:0.0301202149,G4:0.0139027296,G5:0.0165451884,G6:-0.0142448676,G7:0.0069066243,G8:0.0366690878,G9:0.0257954 | supported |
| D3 | 2 | decision | Revisited the unresolved cross-recording predictive question using the fixed, previously defined ridge model: H3 is supported as narrow aggregate prediction usefulness (small R², one unused training recording), not as any directed gene edge. H1/H2 remain failures of their stated predictive-usefulnes | inconclusive |
| D4 | 2 | decision | Rebuilt the final candidate on all 60 within-record transitions, retaining 90 provisional cross-gene pairs and the alpha=1000 shrinkage predictor. Training-only check reports 1-step change R²=.035 and 10-step=.016 (largest consequence failure: modest rollout predictive fidelity), push moves 0.43 and | inconclusive |

Sessions: [s01](20261204-150032-study-biology-structured-0.4-87376-c009-gen3-r1/s01.md) · [s02](20261204-150032-study-biology-structured-0.4-87376-c009-gen3-r1/s02.md)

## The agent's notes at the end

```
descriptive lagged correlations were recorded in lab.jsonl. Lagged associations vary across recordings; do not interpret them as direct causation.

## Candidate / diagnostic
`build_candidate.py` creates `model.py`, `equations.json`, `graph.json`: ridge alpha 1000 on 60 within-record transitions. Model is a shrinkage predictor, not biological identification. Graph contains all 90 cross-gene ordered pairs with weak provisional ranking (no omitted pair/absence assertion); equations have 110 terms. Training-only `check`: change R² 0.035 at one step, 0.016 at 10; push largest moves 0.43× data range at 1 SD and 0.59× at 3 SD. No submission succeeded: submit rejected because protocol requires tested supported hypothesis IDs and H1/H2 are refuted, not supported.

## Episode 2 priorities
Revisit unresolved rival/untested classes before tuning: try perturbation-aware response/phase controls or cross-recording stability of per-gene response, without promoting observational association to intervention causality. Prefer reserving entire recordings for confirmation. Test one or a multiplicity-controlled group claim; a screen alone decides no edge. Audit whether graph/equation terms have evidence and retain uncertainty. Re-run report and checks, record diagnostics and failure/revision, then cite only genuinely supported test IDs. Validation is for final score only, not confirmation.

## Episode 2 handoff
| ID | Claim / data split | Test and decision | Remaining rival |
|---|---|---|---|
| H1 | At least one source predicts ΔG5; select on recordings 0–1, confirm 2 | Failed signed-t usefulness threshold: -1.0217; refutes stated predictive usefulness only | Limited power, nonlinear/heterogeneous response, shared perturbation/time trend; no absence/causal inference |
| H2 | At least one source predicts ΔG4 under own-state/time controls | Failed signed-t threshold: +1.3750; refutes stated predictive usefulness only | Same rivals; no causal absence inference |
| H3 | Fixed ridge alpha=1000 fit on recordings 0–1 predicts aggregate Δ on recording 2 better than persistence; prediction only | Supported by mean held-out-mean ΔR²=.0185733 over ten genes. Per-gene: [.0181,.0294,.0301,.0139,.0165,-.0142,.0069,.0367,.0258,.0226]. The improvement is small, one recording only, no edge claim. | Temporal trajectory / perturbation confounding, chance on one record, misspecification; validation not used for confirmation |

Final candidate rebuilt on all 60 train transitions (`build_candidate.py`): ridge alpha=1000, 110 equation terms, every one of 90 cross-gene pairs represented in a provisional ranked graph. Training-only check: rollout ΔR² .035 at 1 step and .016 at 10; push moves .43/.59 data ranges for 1/3 SD; graph coverage 90/90. Weak rollout remains unresolved. Submission #1 validation one-step ΔR²=.0261 (not evidence for edges; not used to confirm hypotheses). No individual causal edges or absences established. Keep temporal/shared perturbation and low-power rivals explicit.
```
