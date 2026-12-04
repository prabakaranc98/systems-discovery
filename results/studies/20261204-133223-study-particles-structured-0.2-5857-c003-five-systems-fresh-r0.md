# Study: particles · `20261204-133223-study-particles-structured-0.2-5857-c003-five-systems-fresh-r0`

Experiment E007 · harness agent-study 0.2.2 · model `gpt-6-luna` · 2 episodes · $0.0714 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 100% | 0.622 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.622 | 0.622 | 1.000 | 100% / 100% | Four coupled Duffing-type oscillators in a path: xdot_i=v_i and vdot_i≈3.91*x_i−3.92*x_i^3−0.558*v_i+0.308*sum_{j adjacent}(x_j−x_i), with path links 1–2–3–4. |
| 2 | 2 | 0.622 | 0.622 | 1.000 | 100% / 100% | Four damped Duffing-like oscillators with xdot_i≈v_i and a nearest-neighbor chain of linear spring coupling: vdot_i≈3.9*x_i−3.9*x_i^3−0.56*v_i+0.31*sum_adjacent(x_j−x_i). The supplied predictor uses the pooled chain mode |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (1 open, 2 supported, 1 refuted), 3 tests, 0 decisions; 222 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 200 s recordings (4000 samples each) and validation 2 recordings; state ranges roughly positions ±1.7 and velocities ±3.3. Time step 0.05 s. Need infer accelerations from velocity increments while respecting recording boundaries; positions evolve smoothly but observed noise m | inconclusive |
| H1 | 1 | hypothesis | Positions obey xdot_i≈v_i; accelerations are driven predominantly by the four particle positions and velocities, with a shared pairwise interaction law and linear damping. · predicts: Regressing finite-difference accelerations on v_i, own/relative positions and pairwise nonlinear functions should pr | inconclusive |
| T1 | 1 | test | tests H1 with `fitcheck.py`: Leave-one-recording-out acceleration R²: linear state model ≈0.065; pairwise-relative polynomial/sine library ≈0.12; self-coordinate odd polynomial plus velocities ≈0.270 (0.266–0.274 across folds). Broad unregularized feature models gave validation acceleration R² ≈0.25 | supported |
| H2 | 1 | hypothesis | The dominant equation is an independent damped quartic-well oscillator for each particle, approximately vdot_i = -k*x_i^3 - gamma*v_i; cross-particle forces are negligible. · predicts: A per-particle regression on 1, x_i, x_i^3 and v_i will achieve nearly the same held-out acceleration R² as broader | inconclusive |
| T2 | 1 | test | tests H2 with `singlefit.py`: Per-coordinate 1+x_i+x_i^3+v_i fits gave mean recording-held-out accel R²=0.266 and validation 0.24–0.27; coefficients averaged across particles were x: 3.38–3.81, x³: −3.84 to −4.01, v: −0.54 to −0.59. Adding other positions raised CV to ≈0.271 and produced repeatable  | refuted |
| H3 | 1 | hypothesis | The dynamics are a chain of four Duffing oscillators: xdot_i=v_i and vdot_i≈4*x_i−4*x_i^3−0.55*v_i+0.30*sum_{j adjacent to i}(x_j−x_i), with links 1–2–3–4 and no 1–4 link. · predicts: A shared-parameter spring-difference model should recover coefficients near (4,−4,−0.55,0.30) and outperform an unco | inconclusive |
| T3 | 1 | test | tests H3 with `spring.py`: Pooled path-relative model recovers coefficients 3.84–3.96 for x, −3.87 to −3.95 for x³, −0.55 to −0.57 for v and +0.304 to +0.314 for neighbor relative displacement. Recording-held-out acceleration R² ≈0.272 versus 0.266 uncoupled. topology.py shows path CV≈0.27153, ring  | supported |
| O2 | 2 | observation | The workspace carries forward episode-1 analysis and a first submission scoring validation one-step R²=0.6224. Each recording has 4,000 samples at 0.05 s; three train and two validation recordings. Position ranges are roughly ±1.7. Prior evidence in notes/lab suggests noisy four-oscillator Duffing d | inconclusive |
| H4 | 2 | hypothesis | The current physics-formula predictor is not necessarily optimal for the one-step score because observed increments include thermal noise and finite-step effects; directly fitting the conditional mean of each state increment from the current measured state can improve validation prediction, especial | inconclusive |

Sessions: [s01](20261204-133223-study-particles-structured-0.2-5857-c003-five-systems-fresh-r0/s01.md) · [s02](20261204-133223-study-particles-structured-0.2-5857-c003-five-systems-fresh-r0/s02.md)

## The agent's notes at the end

```
Episode 1 notes

For a noisy particle time series sampled at a known small dt, estimate acceleration from within-recording velocity differences, never spanning recording boundaries. Compare candidate acceleration libraries by leave-one-recording-out validation; random row splits would leak adjacent time points. A broad library alone can be unstable because position, relative position, and nonlinear features are collinear. Use physically structured, small candidate models, report coefficients across folds, and compare topology variants. Position differences divided by dt closely track the measured velocities, so include that as a consistency check. One-step model submission scored R²=0.6224 (VAR reference 0.5231).

For this system the evidence favored a four-site chain of Duffing-like oscillators: xdot_i=v_i, with a cubic restoring term, damping, and nearest-neighbor spring differences. Pooled fit gave (linear x, cubic x, velocity, neighbor-relative displacement) ≈(3.91,−3.92,−0.558,0.308). Path held-out acceleration R² was about 0.272 versus 0.266 uncoupled; ring/complete fits showed negligible wrap/non-neighbor coefficients. Check whether the high validation score can be improved by using a more accurate one-step integrator or fitting directly to state increments, while avoiding overfitting the noisy velocity differences.
```
