# Study: particles · `20261204-133223-study-particles-structured-5861-c003-five-systems-fresh-r0`

Experiment E007 · harness agent-study 0.3.2 · model `gpt-6-luna` · 2 episodes · $0.0500 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.786 | 55% / 75% | 0.521 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.521 | 0.520 | 0.786 | 55% / 75% | Each particle's position is kinematically advanced by its own velocity; velocity exhibits weak locally restoring and damped dynamics. Held-out tests support the kinematic relation (H1) and modest self-position/self-veloc |
| 2 (chosen) | 2 | 0.522 | 0.521 | 0.786 | 55% / 75% | Four approximately identical weakly damped restoring oscillators with strong kinematic position-velocity relation: dx_i/dt ≈ 0.9901 v_i and dv_i/dt ≈ -0.0984 - 1.0566 x_i - 0.5361 v_i. Cross-particle couplings are omitte |

## Discovery trace (lab notebook)

2 observations, 7 hypotheses (2 open, 5 supported), 5 tests, 1 decisions; 146 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Report: train has 3 independent recordings of 4000 rows each, validation 2 recordings of 4000; dt exactly 0.05 s, no missing entries. Variables x1..x4 (position) range roughly [-1.84,1.71], v1..v4 (velocity) roughly [-3.08,3.44]. Position lag-1 autocorrelations about 0.9982–0.9988; velocity about 0. | inconclusive |
| H1 | 1 | hypothesis | The position update is kinematic: Δx_i over a 0.05 s step is approximately 0.05*v_i at the start of the step for all four particles. · predicts: A no-intercept fit of Δx_i to 0.05*v_i on held-out contiguous portions will have pooled R² above 0.90 and slope near 1. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: pooled_R2=0.9885631897508768 slope=0.9894582316036189 n=14388 | supported |
| H2 | 1 | hypothesis | Velocity changes are driven by a smooth state-dependent acceleration approximated by a shared linear function of the four positions and four velocities, rather than being unpredictable thermal increments. · predicts: A pooled linear regression of Δv/0.05 on the contemporaneous eight-state vector yie | inconclusive |
| H3 | 1 | hypothesis | The weak acceleration predictability missed by a linear model is explained by nonlinear position-dependent interactions between particles, with an approximately sinusoidal pair-separation force and linear velocity damping. · predicts: A regression using velocity terms, single-position terms, and pai | inconclusive |
| H4 | 1 | hypothesis | Each particle has a local restoring/damping acceleration: its own position and velocity provide predictive information about its next velocity increment, even if pairwise couplings are not reliably resolved. · predicts: Using only x_i and v_i to predict Δv_i has positive held-out R² (>0.03) and fitt | inconclusive |
| T2 | 1 | test | tests H4 with `test_h4.py`: own_model_R2=0.06750038629633703 coeff_mean_const_x_v=[-0.11901,-1.0821,-0.55493] n=3597 | supported |
| H5 | 1 | hypothesis | Adding other particles' positions and velocities does not provide a practically meaningful improvement over the local self-dynamics model for one-step acceleration prediction; strong linear cross-particle edges are not supported by these data. · predicts: The full-state linear model's held-out accel | inconclusive |
| T3 | 1 | test | tests H5 with `test_h5.py`: full_R2=0.06848617048183625 own_R2=0.06750038629633703 increment=0.0009857841854992166 | supported |
| O2 | 2 | observation | Data report: 3 train and 2 validation recordings, each 4000 samples (199.95 s), dt=0.05 s; 8 state columns x1..x4,v1..v4, no missingness. Position ranges roughly -1.8 to 1.7, velocity ranges roughly -3.3 to 3.4. Lag-1 autocorrelation is 0.9984–0.9989 for positions and 0.9676–0.9778 for velocities in | inconclusive |
| H6 | 2 | hypothesis | A pooled calibrated kinematic slope predicts held-out position increments better than imposing dx/dt=v exactly. · predicts: A scalar slope fitted on training blocks will improve pooled held-out Δx R² over the fixed slope 1 baseline by more than 0.0001. | inconclusive |
| T4 | 2 | test | tests H6 with `test_h6.py`: beta=0.9903776233568096 fixed_R2=0.9885631897508768 calibrated_R2=0.9886745601752338 gain=0.00011137042435704902 | supported |
| H7 | 2 | hypothesis | The four particles share a common local damped-restoring acceleration law, and pooling its coefficients predicts held-out acceleration better than fitting separate coefficients per particle. · predicts: The pooled shared (constant, own position, own velocity) model will improve blocked acceleration  | inconclusive |
| T5 | 2 | test | tests H7 with `test_h7.py`: shared_R2=0.0661539543102746 separate_R2=-0.04066189908958706 gain=0.10681585339986166 shared_coef=[-0.12521475951012312, -1.0400637585444552, -0.5499574353790607] | supported |
| D1 | 2 | decision | For the final model, retain the strong kinematic position update but use a small calibrated slope (the blocked test gain is only 0.00011 in Δx R²). Replace particle-specific acceleration coefficients with one pooled local damped-restoring law because pooling substantially improved blocked accelerati | inconclusive |

Sessions: [s01](20261204-133223-study-particles-structured-5861-c003-five-systems-fresh-r0/s01.md) · [s02](20261204-133223-study-particles-structured-5861-c003-five-systems-fresh-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 summary
- Report confirmed 3 train and 2 validation recordings, 4000 samples each, dt=0.05 s, no missing entries; position lag-1 autocorrelation ~0.998 and velocity ~0.97.
- H6: calibrating the kinematic scalar using blocked training data gave beta=0.99038 and improved held-out Δx R² from 0.988563 to 0.988675 (gain 0.000111; very small but above the preregistered 0.0001 threshold). Full-training beta was 0.99009.
- H7: a common local acceleration equation pooled across particles had blocked R² 0.06615, compared with -0.04066 when fitting separate local coefficients per particle; common coefficients on the full training data were intercept -0.09841, x -1.05657, v -0.53614. This supports shrinkage/pooling, though the unusually poor separate-model result and temporal autocorrelation caution against interpreting it as proof of exact physical identity.
- Final model uses dx_i/dt=0.99009 v_i and shared dv_i/dt=-0.09841-1.05657x_i-0.53614v_i; no cross-particle terms. Current graph contains v_i→x_i, x_i→v_i and v_i self-dependence. The exclusion of cross terms remains uncertain, not a proven null.
- Submission #2 scored validation one-step R² 0.5222, improving on episode's initial submission #1 (0.5212) but below reference linear VAR(1) 0.523. Improvement is modest. No further submission was made.
- Evidence carried from Episode 1: kinematic prediction is strong (blocked Δx R² 0.9886); local acceleration has weak positive predictive skill (R² 0.0675); adding full linear state terms increased acceleration R² only ~0.001; pair-sine augmentation did not improve on linear. These tests do not rule out weak nonlinear/inter-particle forces.
- Next attempt: compare pooled local model, regularized full VAR acceleration, and zero/shrunk acceleration on identical blocked splits, then only submit if a held-out gain is convincing. Check stability across recordings/blocks and assess whether edge selection survives regularization; avoid overclaiming absence of interactions from small prediction differences.
```
