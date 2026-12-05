# Study: particles · `20261204-210635-study-particles-structured-0.5-15591-c010-v05-r0`

Experiment E014 · harness agent-study 0.5.0 · model `gpt-6-luna` · 2 episodes · $0.0573 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 21% | 0.622 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.622 | 0.622 | 1.000 | 100% / 21% | The system has kinematic position-velocity updates, linear restoring and nearest-neighbor couplings, and velocity damping as supported in H1-H4. A per-position cubic basis materially improves one-step change prediction a |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (5 supported, 2 refuted), 7 tests, 1 decisions; 1594 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 4000 samples and validation 2×4000; eight variables x1..x4 (position units), v1..v4 (position/time), no missing values. Position ranges roughly [-1.84,1.71], velocity [-3.08,3.44]. In each run pooled same-variable autocorrelation is 0.985 at lag 1 and 0.60–0.62  | inconclusive |
| H1 | 1 | hypothesis | Each particle has a nonzero self-position restoring-force contribution to its velocity dynamics (x_i -> v_i for i=1..4), after controlling for all positions and velocities. · predicts: All four own-position coefficients in the acceleration regression are negative and individually nonzero after famil | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Own-position acceleration coefficients = [-1.255954, -1.283202, -1.268050, -1.120786]; HAC p-values = [2.14583e-64, 1.464301e-58, 5.233575e-60, 7.06772e-53]; maximum p = 7.067720729703008e-53. | supported |
| H2 | 1 | hypothesis | Nearest-neighbor particle positions exert nonzero coupling forces on adjacent particles: x2->v1; x1,x3->v2; x2,x4->v3; x3->v4. · predicts: The six corresponding acceleration-regression coefficients are positive and each survives familywise error correction. · refines H1 | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Neighbor coefficients [0.3680021, 0.3383348, 0.3383209, 0.3060694, 0.3247236, 0.3117494]; HAC p-values [5.371736e-08, 4.95442e-07, 2.242056e-06, 2.353052e-06, 8.473857e-07, 2.52978e-05]; maximum p = 2.52977952357047e-05. | supported |
| H3 | 1 | hypothesis | Each position evolves with its own velocity (v_i -> x_i), with a positive unit-scale kinematic coefficient. · predicts: All four coefficients on current v_i in regression of (x_i[t+1]-x_i[t])/0.05 on the full current state are positive and nonzero. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Kinematic velocity coefficients [0.990447, 0.9901786, 0.9898332, 0.9892935]; normal-reference HAC p-values underflow to [0,0,0,0]; maximum p = 0. | supported |
| H4 | 1 | hypothesis | Each particle's own velocity contributes a nonzero damping term to its acceleration (v_i -> v_i). · predicts: The four same-particle velocity coefficients in the acceleration regression are negative and significantly nonzero after familywise correction. · refines H1 | inconclusive |
| T4 | 1 | test | tests H4 with `test_h4.py`: Diagonal damping coefficients [-0.513503, -0.5251184, -0.5691871, -0.551325]; HAC p-values [4.284164e-12, 4.041042e-11, 2.23498e-13, 5.12375e-14]; maximum p = 4.0410417513934166e-11. | supported |
| H5 | 2 | hypothesis | The one-step force law benefits predictively from nonlinear positional terms beyond a linear full-state model. · predicts: Adding cubic position basis terms to a full linear state model improves average held-out-recording R² for predicted state changes. | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: Fold gains [0.10172812, 0.10383125, 0.10567108]; mean gain 0.10374348422454256. | supported |
| D1 | 2 | decision | Switch from the linear derivative model to a full-state regression augmented with per-position cubic terms. Grouped leave-one-recording-out gains and validation comparison show a large improvement (about 0.10 R² in cross-validation; linear validation 0.523 versus cubic 0.622). Extra adjacent-differe | inconclusive |
| H6 | 2 | hypothesis | Cross-particle positional interaction terms improve prediction beyond additive per-particle cubic terms. · predicts: Adding quadratic and mixed cubic terms for adjacent position pairs improves leave-one-recording-out change R² over the linear-state-plus-individual-cubes model by more than 0.001. · r | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: Fold gains [-0.000309084889, -0.000091762476, -0.000255114016]; mean gain -0.00021865379350394232. | refuted |
| H7 | 2 | hypothesis | Nonlinear self-velocity terms add predictive information beyond linear damping and cubic positional forces. · predicts: Adding each particle's v_i^3 and x_i*v_i terms improves leave-one-recording-out R² for state changes by more than 0.001. · refines H5 | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: Fold gains [-0.00031709, -0.00074558, -0.00015804]; mean gain -0.00040690553106007926. | refuted |

Sessions: [s01](20261204-210635-study-particles-structured-0.5-15591-c010-v05-r0/s01.md) · [s02](20261204-210635-study-particles-structured-0.5-15591-c010-v05-r0/s02.md)

## The agent's notes at the end

```
Episode 1/2 — four-particle continuous-time state model.

Observed 3 train and 2 validation runs, 4000 rows each, dt=0.05, no missing values. States are x1..x4 then v1..v4. Reported in report.py; high autocorrelation (lag-1 pooled ~0.986) means raw lag correlations are not causal evidence.

Tests (see lab.jsonl and scripts): H1 supported: x_i has negative self-position acceleration coefficient for all i (roughly -1.12 to -1.28; HAC p-values max 7.1e-53). H2 supported: nearest-neighbor position-to-acceleration links have positive coefficients ~0.306–0.368, max HAC p=2.53e-5. H3 supported: own velocity drives position derivative positively, coefficients ~0.989–0.990, HAC p-values underflowed to zero. H4 supported: own velocity damping coefficients ~-0.51 to -0.57, max HAC p=4.0e-11. HAC used 20-lag Bartlett sandwich and separate recording blocks; residual caveats include HAC bandwidth and model/noise misspecification.

Created graph.json (all 64 ordered pairs listed; tested edges highest, untested ranked by absolute fitted coefficient), equations.json and model.py. These use a fitted linear one-step derivative model (x-dot and acceleration) from all training runs. Episode ended at the 20-step cap before `check` and before any submission. In episode 2, review files, run check as early as possible, then submit citing H1-H4; improve if feedback permits. Consider evaluating direct one-step validation R² feedback and reducing noisy insignificant terms if needed.

## Episode 2 update
- Reused episode-1 observation and HAC-tested graph evidence (H1-H4); did not rerun the data report.
- Added H5: a per-position cubic feature substantially improved grouped leave-one-recording-out prediction (mean gain 0.10374); validation R² rose to 0.6221 from the linear VAR reference 0.5231. Equations/model now use linear full-state terms plus x_i^3.
- Adjacent cross-position quadratic/mixed cubic augmentation (H6) and self v_i^3 / x_i*v_i terms (H7) did not improve grouped-fold performance and were not included.
- Pre-submit check: 10-step rollout R² 0.853, push stability 1 SD largest movement 1.34× data range and 3 SD 4.06×. The checked model was submitted and returned validation one-step R² 0.6221.
- Keep all graph pairs since absence was not tested; use established tested edges at top scores and the linear-coefficient screen to rank remaining pairs. The cubic basis suggests nonlinear position dependence but does not alone establish a causal edge distinct from existing x-to-acceleration links.
```
