# Evidence pack: c005-v04-luna

Training systems only. Held-out systems are not shown. Scores: graph AUROC against the true graph; equation term precision/recall; causal check: interventional R² under a 3 SD push (particles, grid; 1 = perfect, VAR(1) gets 0.30 on particles and 0.99 on grid) or correlation with measured knockouts (biology; VAR(1) 0.02).

## biology, replicate 0 (`20261204-141501-study-biology-structured-0.4-90388-c005-v04-luna-r0`)

Tree: 5 hypotheses, 1 roots, max depth 2; calls: 38 (18 bash, 3 check, 2 submit).

Spent $0.050; 2 submissions; refusals: [observation] Protocol: re-running observe.py (exit 0) did not reproduce the numbers you recorded. Recor

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | A regularized first-order state-based model of expression changes generalizes across perturbation recordings better than persisten | leave-one-recording-out pooled change R² > 0 | -0.60895 | refuted | – |
| H2 | 1 | H1 | prediction | A smooth nonlinear state-to-increment map captures regulation that the failed linear ridge model misses, and generalizes across di | pooled leave-one-recording-out R² vs persistence > 0 | 0.006485 | supported | – |
| H3 | 1 | H2 | prediction | Quadratic pairwise expression terms add useful cross-gene predictive structure to next-step increments beyond persistence, and gen | pooled leave-one-recording-out R² vs persistence > 0 | -12.7777 | refuted | – |
| H4 | 2 | H2 | prediction | A strongly regularized own-gene linear mean-reversion map from expression level to next-step increment predicts held-out perturbat | pooled leave-one-recording-out R² vs persistence for diagonal linear d > 0 | -0.18951 | refuted | – |
| H5 | 2 | H2 | prediction | A broader, more strongly regularized RBF state-to-increment model retains positive whole-recording predictive skill, providing a r | pooled leave-one-recording-out R² vs persistence for fixed broad RBF k > 0 | 0.028839 | supported | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 | 1 | -0.0433 | 0.548 | – | 0.289 | A compact nonlinear state-to-increment kernel gives only a marginal out-of-recording predictive gain (pooled R² 0.0065 versus persistence) on the three training |
| #2 (chosen) | 2 | 0.0227 | 0.548 | – | 0.21 | The short, perturbed trajectories support only a cautious predictive account: a broad, regularized smooth state-to-increment model showed modest positive leave- |

## biology, replicate 1 (`20261204-141501-study-biology-structured-0.4-90399-c005-v04-luna-r1`)

Tree: 6 hypotheses, 4 roots, max depth 1; calls: 40 (22 bash, 3 check, 1 submit).

Spent $0.054; 1 submissions; refusals: none

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | The current expression state contains reproducible information about the next expression change beyond persistence, even when an e | leave-one-recording-out aggregate change R² > 0.0 | -1.68344 | refuted | – |
| H2 | 1 |  | prediction | A strongly regularized pooled state-to-change linear model predicts held-out recording changes better than persistence. | minimum of the three held-out recording change R² values at λ=100 > 0.0 | -0.03435 | refuted | – |
| H3 | 1 |  | prediction | A highly shrunken linear mapping from the current expression state to one-step changes yields a small but consistent recording-hel | minimum held-out recording change R² at λ=300 > 0.0 | 0.0376 | supported | – |
| H4 | 2 | H3 | prediction | With λ fixed at 300, the pooled ridge state-to-change model generalizes better than a training-fold constant-change predictor on e | minimum held-recording fractional SSE reduction vs training-mean chang > 0 | 0.039314 | supported | – |
| H5 | 2 |  | prediction | The λ=300 ridge model predicts held-out recording changes better than persistence (zero predicted change) under the score's zero-c | minimum leave-one-recording-out fractional SSE reduction vs zero-chang > 0 | 0.038758 | supported | – |
| H6 | 2 | H5 | prediction | A more strongly regularized pooled ridge model (λ=1000) retains a held-recording gain over zero-change prediction, providing a sim | minimum held-recording fractional SSE reduction vs zero-change predict > 0 | 0.014422 | supported | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 2 | 0.0009 | 0.47 | – | -0.184 | The data support only modest predictive structure: fixed ridge state-to-change models beat zero-change prediction on each of the three leave-one-recording-out f |

## particles, replicate 0 (`20261204-141507-study-particles-structured-0.4-90401-c005-v04-luna-r0`)

Tree: 7 hypotheses, 4 roots, max depth 2; calls: 40 (20 bash, 2 check, 2 submit).

Spent $0.057; 2 submissions; refusals: none

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | The acceleration dynamics contain reproducible position-dependent forces, beyond velocity-only damping/noise. | grouped-CV Δv R² gain (position+velocity vs velocity-only) > 0.1 | 0.052442 | refuted | – |
| H2 | 1 |  | prediction | Each particle's position derivative is its own recorded velocity, with negligible direct contributions from other state variables. | pooled R² for Δx predicted by linear velocities > 0.9 | 0.988301 | supported | 4/4 |
| H3 | 1 |  | prediction | Neighboring particle positions exert reproducible coupling forces on adjacent particles' velocities (in addition to own-position r | grouped-CV Δv R² gain of adjacent-position terms > 0.01 | 0.004569 | refuted | 0/6 |
| H4 | 2 |  | prediction | A sparse acceleration model using each particle's own and adjacent positions plus own velocity predicts held-out recordings better | LO-recording-out Δv R²(banded) - Δv R²(full OLS) > 0.001 | 0.000868 | refuted | – |
| H5 | 2 | H2 | prediction | The kinematic mapping from each particle's velocity to its position increment generalizes to a recording not used to estimate the  | LO-recording-out pooled Δx R² > 0.98 | 0.988289 | supported | 4/4 |
| H6 | 2 | H3 | existence | At least one nearest-neighbor position directly contributes to a particle's acceleration after controlling for the complete curren | HAC Wald chi-square joint p-value for six adjacent position coefficien < 0.01 | 1.008348 | supported | 6/6 |
| H7 | 2 | H5 | prediction | A training-estimated position increment coefficient generalizes better than fixing the discrete update to exactly Δx=0.05v. | LO-recording-out Δx R² gain of fitted self-velocity slope over fixed 0 > 0.0001 | 9.703079 | refuted | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 1 | 0.5228 | 1.0 | 0.45 / 0.82 | 0.303 | The system is well described as four kinematic position updates (ẋᵢ=vᵢ) and noisy, approximately damped coupled-oscillator velocity dynamics. The position-velo |
| #2 | 2 | 0.5228 | 1.0 | 0.45 / 0.82 | 0.303 | The dynamics are a near-kinematic position update xdot_i≈v_i plus noisy, approximately linear acceleration. Recording-held-out evidence confirms the kinematics  |

## grid, replicate 0 (`20261204-141507-study-grid-structured-0.4-90400-c005-v04-luna-r0`)

Tree: 4 hypotheses, 2 roots, max depth 1; calls: 41 (26 bash, 2 check, 1 submit).

Spent $0.069; 1 submissions; refusals: [hypothesis] Unknown rival Phase changes are independent local drift processes or are driven by absolut

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | Each relative phase phi_i advances according to the local frequency difference w_i-w1 at the sampling interval, with a common kine | pooled held-recording R² for phase increments > 0.9 | 0.988417 | supported | 8/8 |
| H2 | 1 |  | prediction | Frequency changes are driven in part by pairwise sinusoidal phase-difference terms, in addition to local frequency damping; a mode | mean leave-one-recording-out held-out R² of coupled frequency-incremen > 0.15 | 0.259614 | supported | 14/20 |
| H3 | 1 | H2 | prediction | The phase difference across buses 1 and 4 contributes directly to both endpoint frequency changes (the bus-1 endpoint enters throu | mean held-out R²(full) minus R²(model with 1-4 coupling removed) > 0.02 | 2.394050 | refuted | 1/2 |
| H4 | 2 | H2 | prediction | The 2–3 phase coupling is predictively important in the joint pairwise swing model beyond the other candidate phase terms. | mean LOO frequency-increment R²(full) minus R²(with 2-3 coupling remov > 0.02 | 0.021331 | supported | 4/4 |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 2 | 0.5873 | 0.913 | 0.68 / 0.87 | 0.998 | Relative phase angles advance by the observed local frequency differences at each sample (H1). Frequency increments have substantial predictive dependence on si |

## particles, replicate 1 (`20261204-141507-study-particles-structured-0.4-90403-c005-v04-luna-r1`)

Tree: 8 hypotheses, 7 roots, max depth 1; calls: 43 (19 bash, 3 check, 2 submit).

Spent $0.056; 2 submissions; refusals: none

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | Each position's one-step change is primarily its own current velocity times dt (kinematic relation), with a velocity-only predicto | minimum held-out R² across x1..x4 > 0.9 | 0.987544 | supported | 4/4 |
| H2 | 1 |  | prediction | At least one other particle's position directly contributes to a particle's acceleration beyond own position and velocity, consist | pooled held-out acceleration R² augmented minus base > 0.03 | 0.004111 | refuted | 6/12 |
| H3 | 1 |  | existence | The four particles have positive nearest-neighbor position-to-acceleration effects (x2→v1, x1→v2, x3→v2, x2→v3, x4→v3, x3→v4), aft | minimum Bonferroni-adjusted 95% lower block-bootstrap bound among six  > 0 | 0.120348 | supported | 6/6 |
| H4 | 1 |  | existence | Each particle's own position and velocity have negative conditional coefficients in its acceleration (restoring force and drag), c | maximum simultaneous upper confidence bound across 8 self restoring/dr < 0 | -0.44177 | supported | 4/4 |
| H5 | 2 |  | prediction | Other particles' current velocities provide useful additional prediction of acceleration beyond all current positions and the targ | pooled held-out acceleration R² gain from adding non-target velocities > 0.002 | -0.00040 | refuted | – |
| H6 | 2 |  | prediction | A parsimonious nearest-neighbor acceleration model predicts held-out runs better than the all-position linear acceleration model,  | pooled held-out acceleration R² gain of nearest-neighbor model over al > 0.002 | 0.000459 | refuted | – |
| H7 | 2 | H1 | prediction | Position one-step changes are predicted better by a state-dependent linear correction to the kinematic rule than by own velocity a | held-out pooled position-change R² gain over exact own-velocity kinema > 0.001 | 0.000564 | refuted | – |
| H8 | 2 |  | prediction | Mild ridge shrinkage of the all-position acceleration regression improves held-out prediction relative to ordinary least squares. | best fixed-grid ridge pooled held-out acceleration R² gain over OLS > 0.001 | 0.000192 | refuted | – |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 1 | 0.5228 | 1.0 | 0.64 / 0.82 | 0.304 | The system is well described by kinematics xdot_i≈v_i and damped, linearly coupled accelerations: each particle has a restoring self-position term, damping, and |
| #2 | 2 | 0.5228 | 1.0 | 0.64 / 0.82 | 0.304 | Four damped oscillators with near-kinematic position updates and acceleration set primarily by own restoring position, nearest-neighbor positions and own veloci |

## grid, replicate 1 (`20261204-141507-study-grid-structured-0.4-90406-c005-v04-luna-r1`)

Tree: 4 hypotheses, 2 roots, max depth 2; calls: 42 (28 bash, 0 check, 1 submit).

Spent $0.072; 1 submissions; refusals: [hypothesis] Unknown rival A sparse network with apparent dense effects induced by phase collinearity o; [test] Unknown hypothesis H2; record the hypothesis first.; [test] Protocol: re-running test_edges.py (exit 0) did not reproduce the numbers you recorded. Re; [hypothesis] about: unknown variable in {'source': 'bus1', 'target': 'bus2', 'present': True}; use the 

| id | ep | parent | type | claim | criterion | value | verdict | edge claims right vs truth |
|---|---|---|---|---|---|---|---|---|
| H1 | 1 |  | prediction | Each phase difference evolves kinematically as d(phi_i)/dt = w_i - w1 (i=2..5), in the recorded units. | held-out pooled R² for phase derivatives > 0.95 | 0.988343 | supported | – |
| H2 | 1 |  | existence | All five buses have nonzero pairwise phase-coupling effects in the frequency equations (a complete interaction graph); the corresp | maximum HAC two-sided p-value among 20 directional endpoint sine coeff < 0.0025 | 0.805209 | refuted | – |
| H3 | 2 | H2 | existence | The swing-like frequency dynamics have a sparse symmetric coupling topology with active links 1–2, 1–4, 1–5, 2–3, 2–4, 3–4, and 4– | maximum HAC two-sided p-value for the seven proposed symmetric edge co < 0.005 | 2.888280 | supported | 14/15 |
| H4 | 2 | H3 | existence | Each of the seven candidate links supported by the prior phase-only screen has nonzero phase coupling in both endpoint frequency e | maximum HAC p-value among 14 selected endpoint sine coefficients < 0.0036 | 0.459021 | refuted | 1/15 |

| submission | episode | val R² (seen) | graph AUROC | terms P / R | causal check | its account |
|---|---|---|---|---|---|---|
| #1 (chosen) | 2 | 0.5872 | 0.599 | 0.48 / 0.93 | 0.997 | Frequency changes follow a damped, cross-frequency-coupled model with pairwise sinusoidal phase interactions; the seven-link physical candidate obtained from an |
