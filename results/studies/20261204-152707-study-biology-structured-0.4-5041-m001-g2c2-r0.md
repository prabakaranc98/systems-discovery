# Study: biology · `20261204-152707-study-biology-structured-0.4-5041-m001-g2c2-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0379 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.684 | – | -0.187 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.045 | -0.187 | 0.684 | – | The data are consistent with only weak state-dependent dynamics. An ordinary linear state-to-change model overfits across perturbation recordings (H1 refuted); a highly shrunken ridge model has a small positive leave-one |
| 2 | 2 | 0.045 | -0.187 | 0.684 | – | A strongly shrunken dense linear map from current expression state to the next sampled state change is a weak predictive approximation. This is supported by H2's small positive leave-one-recording-out effect and the earl |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (1 supported, 3 refuted), 4 tests, 3 decisions; 154 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Observed report.py output: data/train.csv rows 63, recordings [0,1,2], variables G1..G10; lengths {0:21,1:21,2:21}, each t min 0 max 1000, normalized expression units and t time units; missing values all 0. Ranges: G1 (0.0653015,0.829031), G2 (2.16e-05,0.189097), G3 (0.193598,0.571289), G4 (0.34946, | inconclusive |
| H1 | 1 | hypothesis | Current expression state predicts a practically meaningful fraction of the next expression changes, beyond persistence, using a linear state model. · predicts: A fixed ridge regression achieves leave-one-recording-out pooled change R² greater than 0.05. | inconclusive |
| T1 | 1 | test | tests H1 with `cv_ridge.py`: pooled_change_r2=-1.327967299046664; n=600; change_sse=12.51206401514127; zero_sse=5.37467344161799 | refuted |
| H2 | 1 | hypothesis | A heavily regularized linear state-to-change model captures a small but repeatable component of expression dynamics across separate perturbation recordings. · predicts: Leave-one-recording-out pooled change R² for standardized ridge alpha=300 exceeds 0.02. | inconclusive |
| T2 | 1 | test | tests H2 with `cv_ridge300.py`: pooled_change_r2=0.04049320089617192; n=600; change_sse=5.157035710195233; zero_sse=5.37467344161799 | supported |
| D1 | 1 | decision | The ordinary linear ridge model failed held-recording prediction badly, while a strongly shrunken version gave a small positive CV change-R². Given only three training trajectories and likely perturbation/common-trend confounding, I will avoid strong causal-edge claims. Submit a strongly regularized | inconclusive |
| D2 | 1 | decision | I am retaining submission #1 rather than spending the second submission on an unvalidated alternative. Its validation one-step change R² was 0.0447, consistent with a small gain over persistence and substantially better than the stated linear VAR reference (-1.8144). The result supports a weak predi | inconclusive |
| H3 | 2 | hypothesis | A standardized ridge model with alpha=1000 generalizes better than persistence across held-out training recordings. · predicts: Leave-one-recording-out pooled change R² exceeds 0.02 when each fold fits scaling and coefficients only on the other recordings. · refines H2 | inconclusive |
| T3 | 2 | test | The more-shrunken independent replication did not reach the pre-registered transfer threshold; this makes the earlier small effect sensitive to regularization strength. | refuted |
| H4 | 2 | hypothesis | An additive per-gene polynomial state-to-change model (linear, quadratic and cubic standardized terms) with ridge alpha=300 predicts held-out recording changes beyond the modest threshold. · predicts: Pooled leave-one-recording-out change R² exceeds 0.02 with fold-specific feature standardization an | inconclusive |
| T4 | 2 | test | The cubic additive extension transferred very poorly and is not a useful replacement for the linear shrinkage model. | refuted |
| D3 | 2 | decision | Retain the existing dense linear ridge alpha=300 submission strategy. The previous validation result was positive (0.0447), H2 showed a small whole-recording-CV gain, whereas alpha=1000 missed its pre-registered replication threshold and the cubic extension failed badly. No edge-level causal test ha | inconclusive |

Sessions: [s01](20261204-152707-study-biology-structured-0.4-5041-m001-g2c2-r0/s01.md) · [s02](20261204-152707-study-biology-structured-0.4-5041-m001-g2c2-r0/s02.md)

## The agent's notes at the end

```
## Episode 1 summary

The system is the DREAM4 10-gene simulated network. Training contains only three 21-point recordings; validation contains one. Each is sampled every 50 units from 0 through 1000, with the stated perturbation removed at t=500. There are no missing values. Strong lagged-change correlations are widespread, so common perturbation trajectories and serial dependence are serious confounders for causal discovery.

### Tests and evidence
- H1: standardized state-to-change ridge alpha=1 tested by leave-one-recording-out pooling. Refuted: change R²=-1.32797 (600 target values; SSE 12.512 vs zero-change SSE 5.375). This indicates severe transfer overfit, not that genes have no causal effects.
- H2: standardized ridge alpha=300, same whole-recording split. Supported for the preregistered modest magnitude threshold: pooled change R²=0.04049. This is small evidence of generic predictive state dependence, not edge-level causal evidence.
- Artifact check: fitted alpha=300 model returned training multi-step change R² .092 at 1 step and .267 at 10; pushes of 1 and 3 SD gave largest 10-step moves 0.72 and 1.03 data ranges. 110 equation terms and 90/90 directed distinct graph pairs listed.

### Submission
Submission #1: validation one-step change R²=0.0447. It uses a highly shrunken dense linear predictor; equations are expressed as per-time-unit derivatives. Graph scores are descriptive screening ranks only. No individual edge or absence is established. One submission slot remained unused.

### Next steps
Try autonomous/self-only or sparse candidates with preregistered whole-recording CV and a persistence baseline; avoid selecting an alpha based on the same CV result without acknowledging selection. With only a few short recordings, focus on robust predictive transfer and avoid strong causal claims absent conditional/interventional evidence. Review playbook.md Strategy section.

### Episode 2 update
- Repeated the candidate alpha=300 submission (submission #2): validation one-step change R² again 0.0447. This is stable for the same artifact, not an independent replication.
- H3: standardized ridge alpha=1000 leave-one-recording-out pooled change R²=0.01917; missed the preregistered >0.02 threshold. It is a modestly positive but too-small-to-count replication.
- H4: additive cubic standardized state features with ridge alpha=300 scored -2.5184 in recording-held-out CV, likely unstable/overfit with this data size.
- Re-ran artifact check: training rollout change R² 0.092 at one step and 0.267 at ten; largest push moves 0.72/1.03 data ranges at 1/3 SD; 110 equation terms and complete 90/90 directed-pair screening coverage. Keep graph interpretation explicitly provisional; no causal edge/absence was tested.
```
