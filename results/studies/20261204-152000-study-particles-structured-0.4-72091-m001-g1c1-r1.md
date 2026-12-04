# Study: particles · `20261204-152000-study-particles-structured-0.4-72091-m001-g1c1-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0617 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 64% / 58% | 0.515 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.516 | 0.515 | 1.000 | 64% / 58% | Observed dynamics are consistent with near-kinematic position updates (supported in training and independently replicated in validation for all particles), plus a linear position-based acceleration approximation. Validat |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (3 supported, 4 inconclusive), 7 tests, 0 decisions; 260 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report: train has 12,000 rows across three independent 4,000-row recordings; validation has 8,000 rows across two 4,000-row recordings; dt exactly 0.05 s. No missing values. Positions are length units, velocities length/s. Ranges on train: x1 [-1.718,1.688], x2 [-1.840,1.706], x3 [-1.620,1.611] | inconclusive |
| H1 | 1 | hypothesis | For each particle i=1..4, current v_i has a positive direct conditional effect on its own one-step position change, after controlling the other seven state variables; every listed edge v_i -> x_i exists in the sampled-state conditional-mean equation. · predicts: In each of four multi-state linear re | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: OLS own-velocity slopes [1.000773, 1.000775, 1.001347, 1.000295]; simultaneous 99% block-bootstrap lower bounds [0.999561, 0.999676, 1.000215, 0.999069]; minimum lower bound 0.999069. | supported |
| H2 | 1 | hypothesis | Each nearest-neighbor position has a positive direct conditional linear effect on the adjacent particle's next acceleration: for i=1,2,3, x_{i+1}->v_i and x_i->v_{i+1}, controlling all other positions and velocities. This is a six-edge, every-edge claim about the conditional linear component, not al | inconclusive |
| H3 | 1 | hypothesis | The same six nearest-neighbor position -> adjacent acceleration conditional effects specified in H2 are positive in independent validation recordings; this is a confirmation in a distinct recording population, not a test that the full dynamical mechanism is causal. · predicts: All six validation con | inconclusive |
| T2 | 1 | test | tests H3 with `test_h3.py`: Validation slopes [0.318321, 0.341925, 0.163204, 0.187286, 0.290517, 0.253082]; familywise 99% lower bounds [0.080294, 0.100544, -0.068403, -0.043820, 0.047231, 0.001510]; minimum -0.068403. Thus the registered all-six positive-edge confirmation was not met; validation is | inconclusive |
| H4 | 1 | hypothesis | Conditioning on all positions and velocities, every current velocity has no practically large direct linear effect on any particle's next acceleration: all 16 velocity coefficients have magnitude below 0.20 per second in the sampled-state conditional linear mean. · predicts: A familywise 90% simulta | inconclusive |
| T3 | 1 | test | tests H4 with `test_h4.py`: All 16 velocity slopes were close to zero, but simultaneous 90% intervals were too wide for the registered equivalence margin: maximum absolute interval endpoint 0.258088, exceeding 0.20. Thus meaningful velocity effects are unresolved, not refuted. | inconclusive |
| H5 | 2 | hypothesis | Adding cubic nearest-neighbor position-gap terms to a linear all-position acceleration predictor improves next-step acceleration prediction by at least 0.5% in held-out validation recordings. This is a predictive rival to the linear-force form, not a claim that any individual gap causes acceleration | inconclusive |
| T4 | 2 | test | tests H5 with `test_h5.py`: Validation acceleration SSE was 514286.258 for the linear all-position model and 514131.801 with six adjacent-gap cubics; relative reduction was 0.000300. The registered one-sided 95% block-bootstrap lower bound was -0.000708 (upper bound 0.001304), so the pre-registered  | inconclusive |
| T5 | 2 | test | tests H2 with `test_h2.py`: The six pooled training slopes were [0.370864, 0.337926, 0.332975, 0.314009, 0.314934, 0.324705]. Familywise 99% block-bootstrap lower bounds were [0.141269, 0.127060, 0.095667, 0.104607, 0.092317, 0.097770]; their minimum, the registered statistic, was 0.092317. The requ | inconclusive |
| H6 | 2 | hypothesis | In the independent validation runs, x2 has a positive direct conditional linear association with v1's next acceleration, conditional on all four positions and all four velocities at the midpoint state. This observational conditional-effect claim is not equivalent to intervention-identified causation | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: In validation, the conditional x2->v1 acceleration slope was 0.318321. The six-way simultaneous 99% block-bootstrap lower bounds were [0.080294, 0.100544, -0.068403, -0.043820, 0.047231, 0.001510]; for x2->v1 the registered lower bound was 0.080294, above zero. | supported |
| H7 | 2 | hypothesis | The four same-particle velocity-to-position-change effects found in training replicate as positive direct conditional linear effects in validation, each larger than 0.5, controlling all other positions and velocities. · predicts: The minimum one-sided 99% familywise block-bootstrap lower confidence  | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: Validation own-velocity slopes for dx_i/dt were [1.000699, 1.001160, 1.001076, 1.001688]. Simultaneous 99% lower bounds were [0.998725, 0.999251, 0.999031, 0.999836], with minimum 0.998725, exceeding 0.5. | supported |

Sessions: [s01](20261204-152000-study-particles-structured-0.4-72091-m001-g1c1-r1/s01.md) · [s02](20261204-152000-study-particles-structured-0.4-72091-m001-g1c1-r1/s02.md)

## The agent's notes at the end

```
istence; supported): independent validation supports a positive all-state conditional linear x2->v1 acceleration coefficient, estimate 0.318321 and six-edge familywise 99% lower bound 0.080294 > 0. This is an observational direct conditional association under the model and sampled state space; hidden confounding remains possible. Do not extend to all adjacency edges.
- H4/T3 (magnitude; inconclusive): the 16 all-state linear velocity->acceleration effects did not meet the registered equivalence margin 0.2; max absolute endpoint of familywise 90% intervals was 0.2581. Do not call velocities absent.
- H5/T4 (prediction; inconclusive): adding six adjacent-gap cubics to the all-position acceleration predictor gave held-out relative SSE reduction 0.000300; paired block-bootstrap 95% interval approx [-0.000708, 0.001304]. No evidence of a useful >=0.5% gain for this specific cubic feature set; this is neither a causal absence test nor a test of all nonlinearities.

## Model / scores
- Submitted linear Euler-style position/acceleration model. Validation one-step change R² = 0.5157, versus provided VAR(1) reference 0.5231; not a predictive improvement over that reference.
- Training truth-free check: rollout R² 0.524 at 1 step and 0.439 at 10 steps. Pushes of 1 SD and 3 SD for 10 steps produced largest moves 0.54 and 0.80 of data range. 24 equation terms. Graph file lists all 64 source-target entries (including self pairs), with all 56 distinct ordered pairs covered; graph ranks beyond supported findings are screening/provisional only.
- Current equation coefficients were fitted position-only acceleration terms; terms do not individually establish causal edges. Validation did not validate pushed responses or long rollouts.

## Coverage ledger and next priorities
- Supported: v_i->x_i sampled conditional kinematic effects (H1,H7); x2->v1 positive conditional acceleration association in validation (H6).
- Not decided: remaining five neighboring position->acceleration effects, including their edgewise existence/absence; any practical linear velocity->acceleration effects; long-range position effects; nonlinear force forms beyond the one cubic-gap prediction test; other pairs among the 8 variables; causal identification under hidden confounding.
- Next: first investigate a genuinely untested branch rather than tuning the submitted predictor. Prefer preregistered, multiplicity-controlled edgewise effects for selected non-neighbor position->acceleration pairs or velocity-dependent acceleration nonlinearities, with validation recording confirmation where feasible. Preserve group-vs-pair distinctions and control autocorrelation. Consider independent push/intervention-style predictive tests if available. Then refit a stable/simple dynamical model, compare with persistence and VAR, inspect rollout/push checks, and do not promote its terms into causal graph edges. The one-step submitted score was slightly below VAR, so avoid claiming overall predictive superiority.
```
