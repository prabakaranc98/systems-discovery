# Study: grid · `20261204-152716-study-grid-structured-0.4-5054-m001-g2c1-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0325 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 60% / 20% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.588 | 0.575 | 1.000 | 60% / 20% | Frequency changes have aggregate predictive dependence on phase angles beyond frequencies (H3, replicated on contiguous held-out blocks by H4); individual graph edges remain unresolved, so graph scores rank all candidate |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (2 supported, 2 refuted), 4 tests, 2 decisions; 150 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training report: 12000 rows across three recordings, dt 0.05 s, no missing values. Frequency ranges -1.508 to 1.448; phase ranges -1.212 to 0.584 rad. Frequencies have lag-1 autocorrelation .975-.976 and angles .993-.996. All observations reproduced in compact output below. | inconclusive |
| H1 | 1 | hypothesis | For each i=2..5, the phase increment follows Δphi_i=0.05*(w_i-w1), up to observation/numerical noise. · predicts: A no-intercept regression of Δphi_i on 0.05*(w_i-w1) over within-recording transitions has pooled R² above 0.9 and slope close to one. | inconclusive |
| T1 | 1 | test | Joint phase kinematics failed the preregistered R² threshold; raw sampled phase increments are not sufficiently predicted by the simple explicit-Euler relation. | refuted |
| H2 | 1 | hypothesis | A state-driven regression using phase-difference sine terms predicts frequency changes on held-out recordings better than a linear VAR, with mean held-out change R² improvement exceeding 0.03. · predicts: Leave-one-recording-out prediction R², averaged over five frequency changes, increases by more  | inconclusive |
| T2 | 1 | test | Sine pair features failed the held-out improvement threshold; the extra features slightly worsened frequency-change prediction. | refuted |
| H3 | 1 | hypothesis | Current phase angles add predictive information to frequency changes beyond current frequencies, improving held-out-recording mean R² by more than 0.03. · predicts: In leave-one-recording-out ridge fits, frequency targets predicted with all nine state values outperform models with frequencies only b | inconclusive |
| T3 | 1 | test | Adding phase angles has strong held-out predictive value for frequency changes versus frequencies alone, supporting phase-to-frequency influence in aggregate; this joint test does not identify individual bus links. | supported |
| D1 | 2 | decision | Build on the prior study rather than repeat the data report. H3 establishes aggregate held-out predictive information from phases, but not individual links. This episode will replicate that prediction with within-recording blocked holdouts, then use a compact linear state-transition model and the tr | inconclusive |
| H4 | 2 | hypothesis | Adding the four phase angles to frequency-only predictors improves held-out frequency-change R² by more than 0.03 on average, with positive improvement in at least two of three recordings. · predicts: For each recording, fit frequency-change regressions on the first 75% of its transitions and score  | inconclusive |
| T4 | 2 | test | Phase augmentation improved final-block prediction in all three recordings, replicating H3's aggregate result under a within-recording temporal holdout. | supported |
| D2 | 2 | decision | The linear VAR is stable under the required training-only checks and achieved validation change R² 0.5880, matching the reference exactly. I will retain this compact state-linear model rather than spend the remaining submission on unvalidated nonlinear complexity; the earlier sine-feature comparison | inconclusive |

Sessions: [s01](20261204-152716-study-grid-structured-0.4-5054-m001-g2c1-r1/s01.md) · [s02](20261204-152716-study-grid-structured-0.4-5054-m001-g2c1-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

- Training data has 3 recordings × 4000 at 0.05 s, all nine variables complete. Report script is report.py; preserve recording boundaries.
- H1 explicit Euler phase increment law Δphi_i=.05(w_i-w1) was refuted as a one-step prediction: phase increment R² [-.000001,-.193774,-.008717,-.035347], with poor/undefined slopes. This is not proof that physical kinematics are absent; likely noisy increments.
- H2 unrestricted sine of all pairwise phase differences did not improve recording-held-out frequency-change R² over linear state features (0.253778 vs .254655; difference -.000877). Limited three folds and low phase excursion make this weak evidence against those features.
- H3 frequencies-only to all-state feature addition increased held-out mean frequency-change R² .010182 to .254655 (gain .244473). This is joint predictive value only, not individual graph edges.
- Next episode: use phase-aware linear VAR as baseline, tune ridge using recording-held-out folds; compare sin/cos/linearized angle interactions, but test edge-specific conditional gains with careful autocorrelation/block resampling before claiming graph. Check transition dynamics and rollout stability. Avoid using raw correlations as causal evidence.

## Episode 2 continuation
- H4 replicated H3 via a different split: last 25% contiguous within each of 3 training recordings; mean frequency-change R² gain from phases = 0.238730 (gains .264371, .208039, .243780). Supported as a joint prediction result, not as direct edge identification.
- Final submission #1: train-fitted linear VAR, validation one-step R² = 0.5880 (provided reference is 0.5880). The training stability check: 1-step change R² .580, 10-step rollout R² .860, maximum pushed movement 1.04 data ranges at 3 SD. Keep linear model and coefficient-ranked candidate graph; do not claim per-edge certainty.
```
