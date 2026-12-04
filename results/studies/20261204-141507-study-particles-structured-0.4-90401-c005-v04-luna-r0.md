# Study: particles · `20261204-141507-study-particles-structured-0.4-90401-c005-v04-luna-r0`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0565 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 82% / 45% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.523 | 0.522 | 1.000 | 82% / 45% | The system is well described as four kinematic position updates (ẋᵢ=vᵢ) and noisy, approximately damped coupled-oscillator velocity dynamics. The position-velocity kinematic relation is the strongest empirical result; a |
| 2 | 2 | 0.523 | 0.522 | 1.000 | 82% / 45% | The dynamics are a near-kinematic position update xdot_i≈v_i plus noisy, approximately linear acceleration. Recording-held-out evidence confirms the kinematics (H2, H5); a HAC-robust joint existence test supports direct  |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (3 supported, 4 refuted), 7 tests, 1 decisions; 175 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training report: three independent recordings, each 4000 samples / 199.95 s, no missing entries; columns are seconds, four positions and four velocities. Position ranges are roughly -1.8..1.7 and velocities -3.1..3.4. Lag-1 autocorrelation is about 0.9985 for positions and 0.97 for velocities. Posit | inconclusive |
| H1 | 1 | hypothesis | The acceleration dynamics contain reproducible position-dependent forces, beyond velocity-only damping/noise. · predicts: On held-out whole recordings, a ridge regression for Δv using all positions and velocities achieves pooled R² at least 0.10 higher than velocity-only regression. | inconclusive |
| T1 | 1 | test | tests H1 with `test_pos.py`: velocity-only grouped-CV R²=0.01254; positions+velocity R²=0.06498; gain=0.05244. | refuted |
| H2 | 1 | hypothesis | Each particle's position derivative is its own recorded velocity, with negligible direct contributions from other state variables. · predicts: Across recordings, Δx_i is predicted by 0.05 v_i with much lower error than a zero-change baseline; regression of Δx_i on all velocities yields the self coef | inconclusive |
| T2 | 1 | test | tests H2 with `test_dx.py`: Pooled Δx R²=0.98830; individual-run self coefficients are 0.04935–0.04960; cross-velocity coefficients are generally <0.0003. The pooled coefficients are about 0.0495 on own velocity. | supported |
| H3 | 1 | hypothesis | Neighboring particle positions exert reproducible coupling forces on adjacent particles' velocities (in addition to own-position restoring forces and velocity terms). · predicts: A grouped leave-one-recording-out acceleration model including nearest-neighbor position inputs improves pooled Δv R² by  | inconclusive |
| T3 | 1 | test | tests H3 with `test_neighbor.py`: Own-position plus all-velocity R²=0.06089; adjacent positions added R²=0.06546; gain=0.00457. Full pooled acceleration regression has nearest-neighbor coefficients around 0.016–0.018 in Δv/step (about 0.32–0.37 s⁻²), with weak farther terms. | refuted |
| D1 | 1 | decision | Use a compact kinematic-plus-linear acceleration model. The kinematic relation is strongly replicated and highly predictive; force-based acceleration has substantial thermal-noise residuals, and adding neighbor positions did not meet the preregistered improvement threshold. Keep pooled linear accele | inconclusive |
| H4 | 2 | hypothesis | A sparse acceleration model using each particle's own and adjacent positions plus own velocity predicts held-out recordings better than a full linear acceleration regression, because off-band and cross-velocity coefficients mainly fit thermal noise. · predicts: Leave-one-recording-out pooled Δv R² g | inconclusive |
| T4 | 2 | test | tests H4 with `test_sparse.py`: full_R2 0.06498444315242813 banded_R2 0.06585319623853458 gain 0.0008687530861064937 | refuted |
| H5 | 2 | hypothesis | The kinematic mapping from each particle's velocity to its position increment generalizes to a recording not used to estimate the mapping. · predicts: Leave-one-recording-out pooled Δx R² using the four current velocities exceeds 0.98. · refines H2 | inconclusive |
| T5 | 2 | test | tests H5 with `test_dx_cv.py`: LOCV_delta_x_R2 0.9882892140827815 SSE 1.1262950564475598 SST 96.1758727731122 | supported |
| H6 | 2 | hypothesis | At least one nearest-neighbor position directly contributes to a particle's acceleration after controlling for the complete current position and velocity state. · predicts: A HAC-robust joint Wald test of the six adjacent-position coefficients has p < 0.01, using within-recording autocorrelation cor | inconclusive |
| T6 | 2 | test | tests H6 with `test_hac_edges.py`: wald_chi2 68.08711600326095 df 6 pvalue 1.0083481580909203e-12 coefficients [0.3680021333321068, 0.33833477078733776, 0.33832085302280895, 0.3060694309726455, 0.32472361719797627, 0.3117493706289417] | supported |
| H7 | 2 | hypothesis | A training-estimated position increment coefficient generalizes better than fixing the discrete update to exactly Δx=0.05v. · predicts: Leave-one-recording-out pooled Δx R² for per-particle fitted Δx-on-own-v models exceeds the fixed 0.05v baseline by more than 0.0001. · refines H5 | inconclusive |
| T7 | 2 | test | tests H7 with `test_dx_slope.py`: fixed_R2 0.988198307394013 fitted_R2 0.988295338192428 gain 9.703079841502042e-05 fold_slopes [0.04954918457594961, 0.049500102152896915, 0.04949718450077659, 0.04945935090653417, 0.049549067378346245, 0.04953210215545973, 0.04942503311124003, 0.04946349271226712, 0 | refuted |

Sessions: [s01](20261204-141507-study-particles-structured-0.4-90401-c005-v04-luna-r0/s01.md) · [s02](20261204-141507-study-particles-structured-0.4-90401-c005-v04-luna-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes — 4-particle system

## New tests and evidence
- H4: Compared full linear acceleration regression with a target-specific banded model (own and neighboring positions plus own velocity), using leave-one-recording-out CV. Full Δv R²=0.0649844; banded=0.0658532; gain=0.00086875, below the preregistered 0.001. This is a failed prediction threshold, not evidence that off-band effects do not exist.
- H5 (refinement/replication of H2): The held-out-recording R² for Δx predicted from the four current velocities was 0.988289. This supported generalization of the kinematic mapping and is stronger validation than a pooled in-sample score.
- H6: A single family-level HAC joint Wald test of the six adjacent-position coefficients in full-state linear acceleration regression gave chi-square=68.0871 (6 df), p=1.00835e-12. The six fitted coefficients were all positive (0.306–0.368 in acceleration units per position unit). The Newey-West score covariance used Bartlett lag 100 within recordings. Supports an adjacent-position effect family, but the omnibus result does not individually prove every directional edge; only three independent recordings and longer-memory/common unmeasured forcing remain caveats.
- H7: Fitted own-velocity Δx slopes (about 0.0494–0.0496) gave leave-one-recording-out Δx R² 0.988295 vs 0.988198 for fixed 0.05; gain 0.0000970, just under the preregistered 0.0001 criterion. Retained the simpler exact 0.05 kinematic update.

## Final model and submission
- Kept the prior pooled full linear acceleration update and kinematic Euler position update; updated graph confidence scores for the six adjacent position-to-velocity edges based on the family-level existence test. All 56 non-self directed pairs remain listed.
- Submission #2 scored validation one-step change R²=0.5228, unchanged from submission #1 and essentially the provided VAR(1) reference 0.523. Thus no empirical validation gain was demonstrated by this model change.
- Citations for the final account: H2 and H5 support the kinematic prediction; H6 supports existence of adjacent position influence as a family. H3/H4 prediction misses do not establish absence. The HAC test is a linear conditional association test with caveats, not an intervention or definitive causal identification.

## Next steps if another study were possible
- Seek targeted interventions or independent recordings to separate direct position couplings from shared forcing and to resolve individual edges.
- Repeat HAC inference under alternative lag lengths / block bootstrap, and estimate individual edge intervals with family-wise error control.
- Compare compact structured-force models with full linear regression using true recording-level holdout; avoid adding complexity unless it improves held-out Δv prediction.
- Preserve the simple kinematics; validation score remained dominated by it. Check stability and rollout before final submission.
```
