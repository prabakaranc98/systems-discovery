# Study: grid · `20261204-132657-study-grid-structured-70755-c002-five-systems-r1`

Experiment E007 · harness agent-study 0.3.1 · model `gpt-6-luna` · 2 episodes · $0.0661 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 93% / 93% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.588 | 0.575 | 1.000 | 93% / 93% | Relative angles satisfy dphi_i/dt=w_i-w1; frequency dynamics are well described by bus-specific biases and reciprocal sine couplings over the sparse undirected topology {1-2, 1-5, 2-3, 2-4, 3-4, 4-5}. Candidate nonedges  |
| 2 | 2 | 0.588 | 0.575 | 1.000 | 93% / 93% | The relative phases obey d(phi_i)/dt = w_i-w1. Frequency accelerations are explained by a sparse reciprocal sine-coupled network with direct lines 1–2, 1–5, 2–3, 2–4, 3–4, and 4–5, plus small bus-specific biases and weak |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (4 supported, 3 refuted), 7 tests, 1 decisions; 187 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Report: train has 3 recordings × 4000 rows (0–199.95 s at 0.05 s); validation 2 × 4000, same sampling. Columns are w1–w5 and phi2–phi5; no missing values. w ranges about -1.51 to 1.45 (frequency-deviation units unspecified); phases range -1.21 to 0.58 rad. Lag-1 autocorrelations are 0.975–0.978 for  | inconclusive |
| H1 | 1 | hypothesis | Each relative phase obeys d(phi_i)/dt = w_i - w1 (with bus 1 phase fixed at zero). · predicts: On held-out validation recordings, the trapezoidal one-step phase-change prediction 0.05/2*((w_i-w1)_t+(w_i-w1)_{t+1}) has pooled R² above 0.98 against observed phase changes. | inconclusive |
| T1 | 1 | test | tests H1 with `test_phase.py`: n=31992; phase_increment_R2=0.9965725202742467; RMSE=0.0014616776938083465 | supported |
| H2 | 1 | hypothesis | The network has reciprocal sine-coupled links 1–2, 1–5, 2–3, 2–4, 3–4, and 4–5; each link contributes positively to the two endpoint swing equations in the convention sin(theta_neighbor-theta_self), where theta1=0 and theta_i=phi_i. · predicts: Unrestricted bus-local regressions of frequency derivat | inconclusive |
| T2 | 1 | test | tests H2 with `test_edges.py`: Bus-local coefficient maps (neighbors in bus order excluding self): bus1 {2:1.8634,3:-0.0316,4:0.2537,5:1.8641}; bus2 {1:1.9937,3:2.0422,4:1.9207,5:-0.0356}; bus3 {1:0.0762,2:2.0060,4:1.8274,5:0.0729}; bus4 {1:0.0686,2:1.8682,3:1.9770,5:2.0293}; bus5 {1:2.0732,2:-0.023 | supported |
| H3 | 1 | hypothesis | The remaining bus pairs 1–3, 1–4, 2–5, and 3–5 are not directly connected. · predicts: In the same all-candidate bus-local regressions, each nonedge's available directional sine coefficients will have absolute value below 0.5, substantially smaller than asserted line coefficients. · refines H2 | inconclusive |
| T3 | 1 | test | tests H3 with `test_nonedge.py`: Nonedge absolute coefficients [1–3: 0.0316, 1–4: 0.2537, 2–5: 0.0356, 3–5: 0.0729] (each available directional estimate); maximum=0.25370227168938175. | supported |
| H4 | 1 | hypothesis | Frequency dynamics follow a sparse swing form: per-bus constant bias and self-damping plus sine phase-difference terms on the selected lines, with shared reciprocal line coefficients; phase dynamics follow H1. · predicts: Fit parameters only on training recordings will yield held-out validation mean | inconclusive |
| T4 | 1 | test | tests H4 with `test_swing.py`: Train-fit parameters: biases [1.4853,-0.4688,-0.4991,0.9953,-1.5195], self-frequency coefficients [-0.0265,-0.0510,0.0155,-0.0343,-0.0175], shared edge couplings [1.9683,2.0247,2.0397,1.9209,1.9381,2.0373] for (1–2,1–5,2–3,2–4,3–4,4–5). Validation per-variable one-step | supported |
| H5 | 2 | hypothesis | Lagged frequency history improves out-of-recording frequency prediction over a VAR(1) fit. · predicts: Leave-one-recording-out mean frequency change R² from VAR(2) fitted on the other two recordings exceeds VAR(1) by at least 0.005. | inconclusive |
| T5 | 2 | test | Leave-one-training-recording-out evaluation refuted the prespecified meaningful VAR(2) gain. VAR(1) mean frequency-change R² was 0.255225; VAR(2) was 0.254392; difference -0.000833, below the required +0.005. | refuted |
| H6 | 2 | hypothesis | Adding pairwise sin(theta_j-theta_i) features to a VAR(1) predictor improves frequency-change predictions across held-out recordings. · predicts: Leave-one-recording-out mean frequency change R² of augmented VAR1 exceeds plain VAR1 by more than 0.005. | inconclusive |
| T6 | 2 | test | The prespecified LO-recording-out test does not support augmenting VAR(1) with all pairwise phase sines: plain VAR1 mean frequency-change R² was 0.255225 and the augmented model was 0.254772 (difference -0.000453). | refuted |
| H7 | 2 | hypothesis | A ridge-regularized VAR1 improves leave-one-recording-out frequency-change prediction by a practically meaningful amount over OLS VAR1. · predicts: The best predeclared ridge penalty among 0.1, 1, 10, 100 applied to centered slope coefficients yields mean frequency-change R² at least 0.005 above OLS | inconclusive |
| T7 | 2 | test | Ridge did not beat OLS in the prespecified leave-one-recording-out comparison. The best penalty was 0.1, with mean frequency-change R² 0.255223 versus OLS 0.255225 (gain -0.000002); stronger penalties degraded performance. | refuted |
| D1 | 2 | decision | Keep the train-fitted VAR(1) one-step frequency predictor and trapezoidal phase kinematics for the prediction code: both nonlinear sine augmentation and a second lag failed recording-level predictive checks, and ridge shrinkage did not help. Retain the sparse reciprocal sine-coupled swing equations  | inconclusive |

Sessions: [s01](20261204-132657-study-grid-structured-70755-c002-five-systems-r1/s01.md) · [s02](20261204-132657-study-grid-structured-70755-c002-five-systems-r1/s02.md)

## The agent's notes at the end

```
Episode 1 (fresh run): report found 3 train and 2 validation recordings, 4000 rows each, dt=0.05 s, no missing values. Phase trapezoid relation was very strong on validation: R²=0.99657. Local bus regressions with every candidate sine interaction recovered reciprocal edges 1-2, 1-5, 2-3, 2-4, 3-4, 4-5 (coefficients about 1.83–2.04); nonedges were small (largest absolute coefficient 0.254, on 1-4). These support the six-line topology.

Important caveat: in this run, a joint shared-coupling fit gave correct coupling coefficients (~1.92–2.04) and plausible bus biases but self-w coefficients near zero (-0.05 to 0.02), unlike earlier playbook fits near -0.5. The held-out sparse-sine model still performed moderately (mean change R² 0.582), but do not state damping confidently without diagnosing/regression cross-checks. A train-fitted VAR frequency predictor with trapezoidal phase updates submitted at validation R²=0.5879, essentially the stated VAR baseline 0.5880. Retain both physics and VAR predictors as comparisons; try per-recording cross-validation/blending and inspect feature indexing/acceleration target for damping mismatch next time.

Episode 2: repeated submission of the train VAR(1) frequency mapping plus trapezoidal phase update scored 0.5879 vs 0.5880 reference. LO-recording-out tests: VAR(2) minus VAR(1) frequency change R²=-0.000833; adding all pairwise sines=-0.000453; ridge best gain=-0.000002. Thus, keep a simple VAR predictor for score and cite the earlier physics tests for causal structure, while describing damping as uncertain. The clean graph has 6 undirected physical lines represented via endpoint-phase -> frequency arrows and 8 kinematic w -> phi edges, without self loops.
```
