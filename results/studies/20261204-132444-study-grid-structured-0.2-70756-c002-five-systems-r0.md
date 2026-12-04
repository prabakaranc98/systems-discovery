# Study: grid · `20261204-132444-study-grid-structured-0.2-70756-c002-five-systems-r0`

Experiment E007 · harness agent-study 0.2.1 · model `gpt-6-luna` · 2 episodes · $0.0553 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.818 | 93% / 93% | 0.576 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.588 | 0.576 | 0.818 | 93% / 93% | Relative phase angles obey dphi_i/dt=wi-w1. Frequencies follow bus-specific forcing and approximately -0.5 wi damping, plus reciprocal sine coupling near 2 on edges 1-2, 1-5, 2-3, 2-4, 3-4, and 4-5. Predictions use this  |
| 2 | 2 | 0.588 | 0.576 | 1.000 | 93% / 93% | A five-bus swing network has phase kinematics d(phi_i)/dt = w_i - w1 and frequency derivatives with bus-specific forcing and damping plus reciprocal sine coupling over edges (1,2), (1,5), (2,3), (2,4), (3,4), and (4,5).  |

## Discovery trace (lab notebook)

2 observations, 6 hypotheses (1 open, 2 supported, 2 refuted, 1 inconclusive), 5 tests, 2 decisions; 172 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 recordings × 4000 rows (200 s each) and validation 2 × 4000; 9 state variables ordered w1..w5, phi2..phi5, dt=0.05 s. Each recording starts at t=0; trajectories have frequency deviations roughly bounded around [-1.6,1.5] and phases vary. Playbook from prior episode reports a candidate sw | inconclusive |
| H1 | 1 | hypothesis | The phase dynamics are kinematic: for i=2..5, d(phi_i)/dt = w_i - w1 (theta1=0). · predicts: Finite-difference phase derivatives will be accurately predicted by w_i-w1, with held-out R² near 0.99 and coefficient estimates near +1 for wi, -1 for w1. | inconclusive |
| H2 | 1 | hypothesis | Frequency dynamics are swing-like: each bus has a constant input and self-damping, plus reciprocal sine coupling over the playbook topology {1-2, 1-5, 2-3, 2-4, 3-4, 4-5}. · predicts: Regressions of frequency derivative on bus-local terms should find negative self-damping and positive, reciprocal si | inconclusive |
| T1 | 1 | test | tests H1 with `analyze.py`: On validation centered differences, the four kinematic predictions dphi_i/dt=w_i-w1 had R² 0.9931–0.9943. Training OLS estimates were intercepts within 2.6e-4 of zero and coefficients 0.986–0.990 for wi, -0.989 to -0.991 for w1. | supported |
| T2 | 1 | test | tests H2 with `analyze.py`: Local training derivative fits recover positive coefficients near 2 in the playbook edges: reciprocal pairs 1-2 (1.86/1.98), 1-5 (1.86/2.06), 2-3 (2.03/2.00), 2-4 (1.92/1.86), 3-4 (1.81/1.97), 4-5 (2.02/1.94). Nonedge estimates were mostly under 0.08 (one 1-4 estimate 0.2 | inconclusive |
| H3 | 1 | hypothesis | Frequency derivatives are primarily bus-specific constant forcing plus positive sine coupling on the six reciprocal edges, with negligible linear self-damping; the weak one-step frequency predictability is largely load noise. · predicts: A shared or per-bus regression without a self-frequency term w | inconclusive |
| T3 | 1 | test | tests H3 with `compare.py`: The one-step increment regressions on the six-edge sine features gave own-frequency coefficients -0.024 to -0.028 (equivalent to about -0.5 per second at dt=.05) and edge sine coefficients 0.093–0.104 (about 1.9–2.1 per second). Removing self-frequency reduced mean freque | refuted |
| D1 | 1 | decision | Centered differences were useful for the phase kinematics and broad coupling scan, but are inappropriate for estimating damping in this noisy state process: a symmetric derivative suppresses a lagged self-dependence. Reorient frequency identification around forward one-step increments, fit the local | inconclusive |
| H4 | 1 | hypothesis | Forward increments follow dwi/dt = bus input - 0.5 wi + 2 sum_j sin(theta_j-theta_i) over the six reciprocal edges; phase derivatives are wi-w1. · predicts: A joint one-step fit with bus-specific constants/damping and shared positive edge couplings will estimate damping around -0.5 s^-1 and coupling | inconclusive |
| T4 | 1 | test | tests H4 with `joint.py`: Joint forward-increment regression estimated bus inputs [1.471,-0.476,-0.507,0.981,-1.524] and self-damping [-0.497,-0.555,-0.486,-0.513,-0.497] s^-1. Shared edge couplings were [1.959,2.019,2.031,1.911,1.931,2.027] for [(1,2),(1,5),(2,3),(2,4),(3,4),(4,5)], all positive an | supported |
| H5 | 1 | hypothesis | For deployment, the structured forward swing model for frequency changes combined with a train-fitted linear predictor for phase changes will retain the interpretable frequency topology while slightly improving aggregate validation one-step score versus using exact Euler phase kinematics. · predicts | inconclusive |
| O2 | 2 | observation | Episode 2 data has 3 training recordings and 2 validation recordings, each 4,000 samples (dt=0.05), with 9 variables (w1..w5, phi2..phi5). Existing playbook and saved fit from the prior attempt indicate strong phase kinematics and a candidate sparse reciprocal topology; the user reports prior submis | inconclusive |
| H6 | 2 | hypothesis | The prior swing-equation predictor's main score limitation is finite-step/noise effects, and a supervised one-step predictor with a modest number of lagged state features may improve frequency-change prediction beyond the earlier model without sacrificing phase prediction. · predicts: A ridge/OLS pr | inconclusive |
| T5 | 2 | test | Compared the saved predictor with a flexible all-pair sine/cosine model and exact phase kinematics on held-out validation transitions. | refuted |
| D2 | 2 | decision | The added nonlinear all-pair trig predictor did not improve one-step held-out performance, and exact phase kinematics is slightly weaker than the previous direct phase-delta regression. I will retain the known 0.5883 swing-model/direct-phase hybrid for prediction; I will make the graph explicitly in | inconclusive |

Sessions: [s01](20261204-132444-study-grid-structured-0.2-70756-c002-five-systems-r0/s01.md) · [s02](20261204-132444-study-grid-structured-0.2-70756-c002-five-systems-r0/s02.md)

## The agent's notes at the end

```
Episode 2 reran the fitted swing + phase-delta hybrid and confirmed validation one-step R²=0.58832, matching submission #1 at 0.5883 and narrowly beating the VAR reference 0.5880. A global all-pair sine/cosine frequency regression was slightly worse; exact phase updates were slightly worse than the fitted direct phase deltas. Keep the sparse six-line candidate graph (1-2, 1-5, 2-3, 2-4, 3-4, 4-5), and graph w1 and wi -> phi_i explicitly for phase kinematics. See playbook.md for episode 2 update.
```
