# Study: particles · `20261204-210635-study-particles-structured-0.5-15594-c010-v05-r1`

Experiment E014 · harness agent-study 0.5.0 · model `gpt-6-luna` · 2 episodes · $0.0518 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| agent | no valid submission | – | – |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | – | – | – | – | Four-particle motion is approximately kinematic in position (v_i drives x_i) with nonlinear, coupled, damped accelerations. Training analysis supports a positive x2→v1 effect and negative v1 self-damping; leave-one-recor |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (1 open, 4 supported), 5 tests, 0 decisions; 2008 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train and validation each contain independent recordings (3×4000 and 2×4000 rows), sampled uniformly at 0.05 s; all 8 variables complete. Positions span roughly [-1.8,1.7], velocities roughly [-3.1,3.4]. Position lag-1 autocorrelations ≈0.998–0.999 and velocity ≈0.968–0.978. State-to-next-change cor | inconclusive |
| H1 | 1 | hypothesis | Position x2 has a positive direct linear effect on particle 1 acceleration (and therefore an x2 → v1 causal edge), conditional on all current positions and velocities. · predicts: In a linear regression of Δv1/0.05 on all eight current state variables and an intercept, the x2 coefficient is positive | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: OLS acceleration coefficient x2=0.36800213; HAC SE=0.06409990, z=5.741072, two-sided p=9.40790627873e-09. | supported |
| H2 | 1 | hypothesis | Particle 1 has a negative self-velocity effect on its acceleration (linear damping), corresponding to v1 → v1 in the first-order state dynamics. · predicts: Conditional on all current state variables, the coefficient of v1 in Δv1/0.05 is negative and nonzero. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: v1 coefficient=-0.51350298; HAC SE=0.05072077, z=-10.124117, two-sided p=4.31859203893e-24. | supported |
| H3 | 1 | hypothesis | Nonlinear cubic position forces materially improve acceleration prediction over a linear state model, consistent with nonlinear particle interactions. · predicts: Leave-one-recording-out normalized acceleration MSE will be at least 10% lower for the specified cubic-feature model than for the linear  | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Held-out normalized-MSE ratios by recording were 0.78445508, 0.77935788, and 0.77628731; mean ratio=0.78003342 (22.0% lower MSE). | supported |
| H4 | 1 | hypothesis | Particle 1's velocity directly drives its position change: the derivative of x1 depends positively on current v1, conditional on the complete measured state. · predicts: In a regression of Δx1/0.05 on the eight current state variables, the v1 coefficient is near one and significantly positive. | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: coef=-0.51350298 se=0.05072077 z=-10.124117 p=4.31859203893e-24 | supported |
| T5 | 2 | test | tests H4 with `test_h4.py`: Corrected response to Δx1/Δt: coef=0.99044697 se=0.00076623 z=1292.626205 p=0 | supported |
| H5 | 2 | hypothesis | The dominant positional coupling is a directed four-particle ring: x2 drives v1, x3 drives v2, x4 drives v3, and x1 drives v4 through positive linear acceleration terms, conditional on other states and cubic force terms. · predicts: In acceleration regressions with all linear state variables, self-c | inconclusive |

Sessions: [s01](20261204-210635-study-particles-structured-0.5-15594-c010-v05-r1/s01.md) · [s02](20261204-210635-study-particles-structured-0.5-15594-c010-v05-r1/s02.md)

## The agent's notes at the end

```
# Notes
```
