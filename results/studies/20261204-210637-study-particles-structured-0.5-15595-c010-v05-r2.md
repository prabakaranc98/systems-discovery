# Study: particles · `20261204-210637-study-particles-structured-0.5-15595-c010-v05-r2`

Experiment E014 · harness agent-study 0.5.0 · model `gpt-6-luna` · 2 episodes · $0.0568 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 73% / 62% | 0.620 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.621 | 0.620 | 1.000 | 73% / 62% | Four overdamped/noisy particles follow approximately Duffing-like double-well dynamics: dx_i/dt=v_i and dv_i/dt has a positive linear restoring term, negative cubic confinement, velocity damping, and local nearest-neighb |
| 2 | 2 | 0.621 | 0.620 | 1.000 | 73% / 62% | The system is a chain of four nonlinear oscillators: each position is advanced kinematically by its own velocity; each acceleration has a Duffing-like self-restoring term, linear damping, and sinusoidal coupling to adjac |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (3 supported, 2 refuted), 5 tests, 1 decisions; 1550 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training report: 12,000 rows, three independent 4,000-sample recordings at dt=0.05 (no missing values). x1–x4 range roughly -1.84 to 1.71; v1–v4 roughly -3.08 to 3.44. Positions have lag-1 autocorrelation 0.9986 and velocities about 0.972–0.975. Lagged position-position correlations are strongest fo | supported |
| H1 | 1 | hypothesis | Nearest-neighbor positions have direct effects on particle accelerations, beyond each particle's own position and all velocities (a chain interaction). · predicts: In a pooled linear acceleration regression, adding the adjacent-particle position terms to self-position and velocity predictors yields  | supported |
| T1 | 1 | test | tests H1 with `test_h1.py`: joint partial F=56.0871, p=2.13905e-69, df=(6,47973), SSE reduction=0.006966 | supported |
| H2 | 1 | hypothesis | Each particle's velocity directly drives its own position change (kinematic relation dx_i/dt = v_i). · predicts: A pooled regression of within-recording position differences on current velocities, with particle-specific intercepts, has a highly significant positive coefficient for each matched v_i;  | supported |
| T2 | 1 | test | tests H2 with `test_h2.py`: joint partial F=1010417.085, p=0 (floating-point underflow), df=(4,47968), matched coefficients=[0.990582, 0.990484, 0.989917, 0.989226], SSE reduction=0.988271 | supported |
| H3 | 1 | hypothesis | Acceleration is better predicted by a nonlinear self-restoring force including x_i^3 than by a linear state-dependent acceleration model. · predicts: Leave-one-recording-out acceleration R² improves by more than 0.10 on average when cubic self terms are added to a linear all-state model. | supported |
| T3 | 1 | test | tests H3 with `test_h3.py`: mean held-out R² improvement=0.205761; linear mean R²=0.064746; nonlinear mean R²=0.270507. The nonlinear alternative improved in each of the 12 held-out target/fold comparisons. | supported |
| H4 | 2 | hypothesis | The four particles share a common Duffing-like self-force, damping, and nearest-neighbor coupling law; pooling the acceleration equations across particles predicts held-out recordings better than particle-specific coefficients. · predicts: In leave-one-recording-out validation of acceleration, the p | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: delta_r2=0.0003415484849768428; pooled_r2=0.2707629796517278; individual_r2=0.270421431166751 | refuted |
| H5 | 2 | hypothesis | The coefficient on velocity in each position update is measurably below the nominal dt-based value, so estimating it from training recordings improves held-out one-step position-change prediction over using exactly 0.05. · predicts: Leave-one-recording-out position-change R² averaged over four posit | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: delta_r2=0.00010028454813049148; fitted_r2=0.9881105605319984; fixed_r2=0.9880102759838679; slopes=[0.04954905,0.04950017,0.04949724,0.04945933,0.04954903,0.04953209,0.04942501,0.04946349,0.04955494,0.04946572] | refuted |
| D1 | 2 | decision | Keep the episode-1 nonlinear chain equations and exact 0.05 kinematic update: shared particle coefficients did not meet a pre-registered held-out prediction gain, and fitting position slopes improved R² by only 0.00010. Retain individualized coefficients. Removed same-variable diagonal entries from  | inconclusive |

Sessions: [s01](20261204-210637-study-particles-structured-0.5-15595-c010-v05-r2/s01.md) · [s02](20261204-210637-study-particles-structured-0.5-15595-c010-v05-r2/s02.md)

## The agent's notes at the end

```
# Episode 1 handoff

- Data: 3 train recordings × 4000 samples, dt=0.05, eight state variables, no missing data. Do not difference across recording boundaries.
- Tested H1: nearest-neighbor positions add significant contributions to accelerations conditional on own position and velocities (joint F=56.09, p=2.14e-69; coefficients positive, ~0.31–0.36 in the screen). Treat nominal p cautiously because of serial dependence.
- Tested H2: matched velocity drives position changes; coefficients ~0.989–0.991, joint F=1,010,417 (p underflowed to 0).
- Tested H3: nonlinear acceleration model with self-cubic and local sine terms beat an all-state linear model in leave-one-recording-out prediction by mean R²=0.2058 (all 12 target/fold comparisons improved).
- Current interpretation/model files: Duffing-like self-force, damping, nearest-neighbor sinusoidal coupling; see equations.json, graph.json and model.py. Validation submission #1 achieved one-step change R²=0.6209, above VAR reference 0.5231. Did not run `check` before the episode's submission deadline; run it early in episode 2 and revise if stability/rollout diagnostics show problems.
- Next: run `check`; inspect its rollout and perturbation stability. If improvement is needed, test whether shared/rounded force coefficients improve generalization and whether small constants are noise. Use the remaining submission for a measured variant, not an untested wholesale rewrite. Keep all recording boundaries respected and cite supported H1/H2/H3.

# Episode 2 closeout

- Re-ran `check`: training one-step change R²=0.640 and 10-step rollout R²=0.850. Push stability is imperfect outside the data distribution (1-SD push moved up to 1.49× data range; 3-SD diverged up to 11.57×). Keep this as a caveat, not a reason to discard the well-supported cubic over observed states.
- H4 tested shared parameters via leave-one-recording-out acceleration prediction. Pooling improved mean R² by only 0.00034 (0.27076 vs 0.27042), below preregistered 0.005; retain particle-specific coefficients.
- H5 tested fitting the x-update slope instead of dt=0.05; gain was only 0.00010 in held-out position-change R², so retain the simple exact kinematic update.
- Cleaned graph.json to rank exactly 56 distinct-variable ordered pairs (no diagonal self-links). Supported chain position→velocity and matched velocity→position edges rank highest; untested pairs are retained at low score rather than omitted.
- Final submission #2 reproduced validation one-step change R²=0.6209 (VAR reference 0.5231); cites H1–H3. Final equations and implementation remain in equations.json and model.py.
```
