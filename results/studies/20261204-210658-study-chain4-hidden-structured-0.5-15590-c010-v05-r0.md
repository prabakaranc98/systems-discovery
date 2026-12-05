# Study: chain4-hidden · `20261204-210658-study-chain4-hidden-structured-0.5-15590-c010-v05-r0`

Experiment E014 · harness agent-study 0.5.0 · model `gpt-6-luna` · 2 episodes · $0.0516 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.625 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | -0.205 | -0.218 | 0.625 | – | The observed dynamics are adequately approximated by a weak, noisy, linear conditional drift. HAC tests support u2→u1, u1→u2, u3→u2, and u2→u3; remaining links are lower confidence and were not sufficiently tested. Struc |
| 2 (chosen) | 2 | 0.020 | 0.011 | 0.625 | – | The dynamics are approximated by an affine continuous-time drift in the current state, stepped forward with dt=0.1. Four off-diagonal conditional derivative effects have strong HAC evidence (u2→u1, u1→u2, u3→u2, u2→u3),  |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (6 supported, 2 refuted), 8 tests, 0 decisions; 2180 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Three train recordings and two validation recordings each contain 2,500 equally spaced samples (dt=0.1); no missing values. Train ranges: u1 0.756–2.864, u2 0.001–2.118, u3 0.001–1.027; validation ranges overlap broadly. One-step level autocorrelation is high (u1/u2 about .993, u3 .98–.987). Per-rec | inconclusive |
| H1 | 1 | hypothesis | u2 directly and positively drives the instantaneous change in u3, beyond the linear effects of the current u1 and u3 states. · predicts: In a per-recording pooled regression of Δu3/Δt on an intercept and current u1,u2,u3, the u2 coefficient is positive and its Newey–West HAC two-sided p-value is bel | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Pooled coefficient for u2 in Δu3/Δt = 0.05032; Newey–West SE=0.01543, z=3.2618, two-sided p=0.001107. Separate-run coefficients: 0.01692, 0.08363, 0.06064. | supported |
| H2 | 1 | hypothesis | u3 directly negatively drives the instantaneous change in u2, conditional on current u1 and u2. · predicts: The pooled within-run-intercept regression coefficient of current u3 for Δu2/Δt is negative, with a Newey–West lag-20 HAC two-sided p-value below 0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Pooled u3 coefficient in Δu2/Δt = -0.24902; HAC SE=0.02544, z=-9.7874, p=1.2751e-22. Per-run coefficients -0.20938, -0.27654, -0.26714. | supported |
| H3 | 1 | hypothesis | u2 directly positively drives the instantaneous change in u1, conditional on current u1 and u3. · predicts: The current-u2 coefficient in the linear Δu1/Δt regression is positive and has HAC lag-20 two-sided p < 0.01. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Pooled u2 coefficient in Δu1/Δt=0.19093; HAC SE=0.02974, z=6.4196, p=1.3662e-10. Per-run estimates 0.15323, 0.19161, 0.23711. | supported |
| H4 | 1 | hypothesis | u1 directly negatively drives the instantaneous change in u2, conditional on current u2 and u3. · predicts: In the pooled linear Δu2/Δt regression, current u1 has a negative coefficient with HAC lag-20 two-sided p < 0.01. | inconclusive |
| T4 | 1 | test | tests H4 with `test_h4.py`: Pooled u1 coefficient in Δu2/Δt=-0.06534; HAC SE=0.01524, z=-4.2866, p=1.8140e-05. Per-run estimates -0.07839, -0.07497, -0.08394. | supported |
| H5 | 2 | hypothesis | u1 directly influences the instantaneous change in u3, conditional on current u2, u3, u1 and recording-specific offsets. · predicts: In the pooled linear regression of Δu3/Δt on recording fixed effects and all three contemporaneous states, the u1 coefficient has two-sided Newey–West HAC p-value belo | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: u1 coefficient=0.00670181, HAC SE=0.0135899, z=0.49315, two-sided p=0.621908; per-run coefficient estimates 0.01961, 0.00838, -0.00350. | refuted |
| H6 | 2 | hypothesis | u3 directly influences the instantaneous change in u1, conditional on current u1, u2 and recording-specific offsets. · predicts: In the pooled linear regression of Δu1/Δt on recording fixed effects and all three contemporaneous states, the u3 coefficient has two-sided Newey–West HAC p-value below 0. | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: u3 coefficient=-0.0688816, HAC SE=0.0435127, z=-1.5830, two-sided p=0.113416; per-run estimates -0.13432, -0.07467, -0.01721. | refuted |
| H7 | 2 | hypothesis | A pooled affine derivative model of the current observed state predicts one-step changes better than persistence on unseen training recordings. · predicts: Leave-one-recording-out predictions of Δu over three independent training recordings have aggregate R² greater than 0.005 against each target's  | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: Aggregate leave-one-recording-out derivative R²=0.0168126; per-target R² [u1=0.0205720, u2=0.0195202, u3=0.0086780]. | supported |
| H8 | 2 | hypothesis | u3 directly inhibits its own instantaneous rate of change, conditional on current u1 and u2. · predicts: In the pooled fixed-effects regression of Δu3/Δt on all three current states, the u3 coefficient is negative with Newey–West lag-20 two-sided p-value below 0.01. | inconclusive |
| T8 | 2 | test | tests H8 with `test_h8.py`: u3 self coefficient=-0.139618, HAC SE=0.0219155, z=-6.37075, two-sided p=1.88112e-10; per-run estimates -0.17587, -0.17743, -0.09466. | supported |

Sessions: [s01](20261204-210658-study-chain4-hidden-structured-0.5-15590-c010-v05-r0/s01.md) · [s02](20261204-210658-study-chain4-hidden-structured-0.5-15590-c010-v05-r0/s02.md)

## The agent's notes at the end

```
ation recordings, 2500 samples each, dt=0.1, no missing values. States are positive and highly autocorrelated. Report script `report.py` (not rerun in episode 2) is the data report. Never difference across recording boundaries.

Episode 1 used per-recording intercepts and shared current-state slopes in conditional regressions of finite-difference derivatives, with Newey–West HAC covariance (lag 20) within recordings. Four edge hypotheses had p<0.01 and replicated coefficient signs across all three training recordings:
- H1 u2→u3 positive: coefficient ~0.0503, p=0.001107.
- H2 u3→u2 negative: coefficient ~-0.2490, p=1.28e-22.
- H3 u2→u1 positive: coefficient ~0.1909, p=1.37e-10.
- H4 u1→u2 negative: coefficient ~-0.0653, p=1.81e-5.
These support conditional dynamical influences, not definitive causal identification in the presence of hidden variables or nonlinearities.

## Episode 2 tests and model performance
H5 tested u1→u3 conditional on all current states and recording offsets. HAC coefficient=0.00670 (SE 0.01359), p=0.622; run estimates 0.0196, 0.00838, -0.00350. The pre-registered linear existence criterion failed. H6 tested u3→u1: coefficient=-0.06888 (SE 0.04351), p=0.113; run estimates -0.1343, -0.0747, -0.0172. Also failed its p<0.01 criterion. These are not proof of no effect, especially for nonlinear influences.

H8 tested u3 self-inhibition: coefficient=-0.13962 (SE 0.02192), HAC p=1.88e-10; each run coefficient was negative (-0.1759, -0.1774, -0.0947). Supported as a conditional self-effect.

H7 compared affine derivative prediction against persistence using leave-one-recording-out training CV. Aggregate R²=0.01681, target R² [0.02057, 0.01952, 0.00868]. This modestly beat the pre-registered 0.005 threshold, though only three folds exist. Polynomial feature CV did not improve: degree-2 aggregate R² ~0.0156; degree-3 ~0.0064. Log and sqrt expanded features were around 0.0187 and 0.0181, respectively, only trivially above linear and not used.

Episode 1 submission #1 scored validation R²=-0.2049, caused in part by a major transcription error: the constants in model.py did not match fit.py. Episode 2 fixed that: model and equations are now generated from the same pooled training OLS coefficient array, with the right target-column orientation and Euler dt=0.1. Submission #2 achieved validation one-step R²=0.0198, matching the stated VAR(1) reference and close to CV performance. The episode ended before running `check`; multi-step stability was therefore not validated. If continuing, run check before any further handoff, then consider whether better than affine dynamics can be established using training-only held-out-recording CV.

Files now hold the pooled OLS derivative fit, not a per-recording-intercept model (unseen validation recording offsets cannot be carried over). Graph includes all nine ordered pairs, with supported edges ranked above weak/unresolved candidates; the two weak cross-edge tests were not treated as proof of absence.
```
