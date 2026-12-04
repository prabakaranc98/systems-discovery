# Study: particles · `20261204-132444-study-particles-structured-0.2-70750-c002-five-systems-r0`

Experiment E007 · harness agent-study 0.2.1 · model `gpt-6-luna` · 2 episodes · $0.0384 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 85% | 0.622 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.623 | 0.622 | 1.000 | 100% / 85% | Four particles form an open nearest-neighbor chain with shared damped nonlinear onsite restoring forces. Each position is driven by its own velocity; each acceleration depends on its own position (linear and cubic), own  |

## Discovery trace (lab notebook)

2 observations, 2 hypotheses (1 supported, 1 refuted), 3 tests, 1 decisions; 116 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 4,000-row recordings; validation has 2. State order is x1..x4,v1..v4 at dt=0.05. The playbook reports a shared damped onsite-cubic force plus nearest-neighbor coupling, with position driven by own velocity; prior whole-recording checks favored that compact physical model over | inconclusive |
| H1 | 1 | hypothesis | The dominant deterministic dynamics are shared across particles: acceleration is a constant plus linear damping in own velocity, onsite linear+cubic restoring force, and coupling to immediate spatial neighbors only. Position next-step change is nearly kinematic and uses own velocity, with an acceler | inconclusive |
| T1 | 1 | test | tests H1 with `check.py`: Leave-one-recording-out shared coefficients: (c0,gamma,alpha,beta,k)=[-0.0331,-0.5500,3.9246,-3.9354,0.3042], [-0.0166,-0.5727,3.9649,-3.9465,0.3141], [-0.0211,-0.5521,3.8428,-3.8696,0.3052]. Held-out acceleration R²=0.268, 0.273, 0.277. Kinematic c estimates=0.4007, 0.4009 | supported |
| D1 | 1 | decision | The three whole-recording holdouts consistently recover the same compact local force and kinematic correction, so retain pooled shared coefficients rather than fitting particle-specific or higher-order terms. Represent nearest-neighbor coupling explicitly in the graph and expand the shared force int | inconclusive |
| T2 | 1 | test | tests H1 with `model.py`: Submitted predictor achieved validation mean one-step change R²=0.6225; reference VAR(1)=0.5231. This is consistent with the held-out-training evidence; validation was used only for final score, not model selection. | supported |
| O2 | 2 | observation | The workspace contains 3 independent training recordings (4,000 samples each) and 2 validation recordings. Prior episode notes report a compact shared force model with own-velocity damping, onsite linear/cubic restoring force, and nearest-neighbor displacement coupling; an estimated position update  | inconclusive |
| H2 | 2 | hypothesis | The current pooled physical model is close to optimal, but modest particle-specific coefficients or additional local nonlinear terms may capture reproducible heterogeneity and improve unseen-recording one-step forecasts. · predicts: A candidate augmentation will improve leave-one-recording-out mean  | inconclusive |
| T3 | 2 | test | Evaluation of H2 using training recordings only. | refuted |

Sessions: [s01](20261204-132444-study-particles-structured-0.2-70750-c002-five-systems-r0/s01.md) · [s02](20261204-132444-study-particles-structured-0.2-70750-c002-five-systems-r0/s02.md)

## The agent's notes at the end

```
# Notes — Episode 2

- Reconfirmed that the three training runs are independent; always form transitions within each recording and hold out entire recordings.
- Tested modest extra force terms (onsite x², relative-neighbor velocity, summed cubic neighbor displacement, combined extras) in rotating recording holdouts. None improved the shared five-term force model: mean one-step change R² was 0.63111 baseline vs 0.63106, 0.63110, 0.63110 and 0.63102 respectively.
- Tested particle-specific force coefficients and particle-specific damping. Their mean held-out scores (0.63095 and 0.63102) were marginally below the shared model, with no consistent fold gain. Retain shared coefficients.
- Prior evidence remains best: a_i = c0 + gamma*v_i + alpha*x_i + beta*x_i^3 + k*sum_adjacent(x_j-x_i), with c0≈-0.024, gamma≈-0.558, alpha≈3.91, beta≈-3.917, k≈0.308; x_next≈x+dt*v+0.4*dt²*a, v_next≈v+dt*a.
- Do not use validation to tune. Prior submitted validation score was 0.6225; the newer training-only recording holdout score of about 0.631 is consistent with the model generalizing.
- Next steps only if additional independent recordings are available: test changes with preregistered whole-recording holdouts. Possible careful extension is alternative finite-time integration/position correction; no evidence supports broadening the local force basis or making coefficients particle-specific.
```
