# Study: grid · `20261204-131804-study-grid-structured-41521-c001-five-systems-r0`

Experiment E007 · harness agent-study 0.3 · model `gpt-6-luna` · 2 episodes · $0.0563 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.955 | 93% / 93% | 0.576 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.588 | 0.576 | 0.955 | 93% / 93% | The network follows relative-angle kinematics dphi_i/dt=w_i-w1 and swing-like frequency dynamics: bus-specific bias and damping plus sparse sine coupling on edges 1-2, 1-5, 2-3, 2-4, 3-4, and 4-5. Coupling strengths are  |
| 2 | 2 | 0.588 | 0.576 | 0.955 | 93% / 93% | The network follows relative phase kinematics dphi_i/dt = w_i-w1 and sparse swing-like frequency dynamics, with undirected electrical links 1-2, 1-5, 2-3, 2-4, 3-4, and 4-5. The submitted predictor retains the previously |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (3 supported, 2 refuted), 5 tests, 3 decisions; 163 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 separate recordings of 4000 samples each, dt 0.05 s. Nine columns are w1..w5 (rad/s) and phi2..phi5 (rad); no missing values. Ranges: w1 [-1.119,1.208], w2 [-1.239,1.323], w3 [-1.251,1.448], w4 [-1.508,1.124], w5 [-1.475,1.071]; phi2 [-0.993,0.489], phi3 [-1.146,0.445], phi4 [-1.115,0.58 | inconclusive |
| H1 | 1 | hypothesis | For i=2..5, phase rate follows dphi_i/dt = w_i - w1. · predicts: Across within-recording one-step finite differences, phi_i changes are predicted by 0.05*(w_i-w1), with pooled coefficient of determination above 0.95 and slope near 1. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: R2=0.9892300714, slope=0.9916441909, n=47988 transitions*phase variables. | supported |
| H2 | 1 | hypothesis | Frequency accelerations follow swing-like dynamics with undirected phase-coupling edges 1-2, 1-5, 2-3, 2-4, 3-4, and 4-5; other bus pairs lack direct coupling. Couplings act through sin(theta_j-theta_i), with theta_1=0, plus bus-specific constant and self-damping. · predicts: A local swing regressio | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Selected-topology held-out pooled R2=0.2599444 versus self-damping-only null R2=0.0121385 over 59,985 bus-transition targets. Fold-0 coefficient samples: intercepts [1.417,-0.463,-0.500,0.998,-1.541], self-damping [-0.500,-0.544,-0.529,-0.511,-0.532]; edge sine coefficien | supported |
| D1 | 1 | decision | Use the supported sparse swing equations for frequency dynamics, fit bus-specific biases/damping and edge coefficients on pooled training recordings, and use the kinematic phase law from H1. For the discrete one-step predictor, use trapezoidal phase integration with predicted next frequencies rather | inconclusive |
| D2 | 1 | decision | Keep submission 1 as the final model for this episode. Validation R²=0.5882, narrowly above the linear VAR(1) reference 0.5880 and consistent with the prior playbook result. Since the improvement is very small and earlier checks found no robust gain from correction/blending models, do not spend the  | inconclusive |
| H3 | 2 | hypothesis | A pooled linear one-step VAR(1) is more transferable to an unseen recording than the fitted sparse swing equations, because its coefficients can capture finite-step/discretization effects without restricting the frequency acceleration to the identified sine terms. · predicts: Leave-one-recording-out | inconclusive |
| T3 | 2 | test | tests H3 with `test_h3.py`: LO recording-out R²: VAR(1)=0.315883; swing=0.081508; difference=0.234375. | supported |
| H4 | 2 | hypothesis | Using more than one current/past state in a pooled linear predictor improves held-out one-step change prediction beyond VAR(1), by capturing short-memory residual dynamics. · predicts: A linear model using lags 1-2 has blocked out-of-fold change R² at least 0.005 greater than a lag-1 model. · refine | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: Blocked out-of-fold R²: lag-1 OLS=0.316031; lag-2 ridge (alpha 1)=0.315720; difference=-0.000311. Lag-2 did not improve for tested penalties 0, 0.1, 1, 10. | refuted |
| H5 | 2 | hypothesis | Imposing reciprocity (one shared coupling coefficient per undirected edge) improves generalization of the swing-equation predictor compared with independently fitted endpoint couplings. · predicts: Blocked out-of-fold average per-variable change R² for the shared-edge model exceeds independent endpo | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: Blocked CV average per-variable R²: independently fit local edges=0.582911; shared reciprocal edge coefficients=0.582983; difference=0.000072. | refuted |
| D3 | 2 | decision | Retain the current sparse swing-equation model and its fitted local edge coefficients rather than replacing it with VAR(1): the first submitted physical model already scored 0.5882, narrowly above the 0.588 VAR reference; blocked CV found physical equations slightly better than VAR (0.58320 vs 0.582 | supported |

Sessions: [s01](20261204-131804-study-grid-structured-41521-c001-five-systems-r0/s01.md) · [s02](20261204-131804-study-grid-structured-41521-c001-five-systems-r0/s02.md)

## The agent's notes at the end

```
Power-grid episode 2 learned:
- Best structural account remains swing dynamics: phase derivatives follow w_i-w1; sparse undirected graph edges are 1-2, 1-5, 2-3, 2-4, 3-4, 4-5. Sine coupling coefficients are close to 2 and damping to -0.5.
- Trapezoidal phase integration with fitted swing frequencies gives validation R² 0.5882, essentially tied with VAR(1) reference 0.5880. Repeating it as submission #2 returned 0.5882; do not expect a material gain.
- Blocked CV: physical model mean per-variable R² 0.58320, VAR(1) 0.58244. VAR(2) ridge did not help; enforcing shared reciprocal edge strengths improved by only 0.00007.
- Important discrepancy: leave-one-recording-out CV favored VAR (0.316) over pooled swing (0.082), while within-recording blocked CV and validation favored physics. Suspect recording-specific load/bias operating points. Next run: test recording-aware intercept/mean correction that can be estimated causally from early observations of each held-out recording; also test time-varying/load-noise residual predictors. Do not use validation for tuning.
- Graph interpretation is supported; tiny predictive edge over VAR is not robust. Keep equations interpretable, use fold designs matching separate recordings, and report both within-recording and leave-recording-out results.
```
