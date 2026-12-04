# Study: fhn2 · `20261204-152737-study-fhn2-structured-0.4-5051-m001-g2c2-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0473 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | 100% / 100% | 0.559 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.312 |
| SINDy (equations, model) | – | 69% / 17% | 0.546 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.550 | 0.545 | 1.000 | 100% / 100% | The system is consistent with two reciprocally coupled FitzHugh–Nagumo-like oscillators: a_i has cubic activation, is inhibited by its own b_i recovery variable, and receives coupling from the other activator; each b_i r |
| 2 (chosen) | 2 | 0.563 | 0.559 | 1.000 | 100% / 100% | The system is well described by two locally FHN-like activator-recovery pairs: each activator has a cubic self-response and is driven by its own recovery variable; each recovery variable depends on its local activator an |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (4 supported), 4 tests, 2 decisions; 240 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Three independent 3000-row train recordings, sampled exactly every 0.1; four dimensionless variables, no missing values. Values occupy similar ranges: a1/a2 about [-2.05,1.95], b1/b2 about [-0.49,1.61]. Lag-1 autocorrelations are ~0.9995-0.9996. Strong lagged associations include a1↔a2 (~0.98), b1↔b | inconclusive |
| H1 | 1 | hypothesis | A FHN-like cubic intrinsic response is needed for the activator variables: adding own-state cubic terms to a linear derivative model improves held-out derivative prediction substantially. · predicts: Across leave-one-recording-out tests, the mean across variables of R² improvement (cubic model minus | inconclusive |
| T1 | 1 | test | tests H1 with `test_cubic.py`: Mean ΔR² = 0.241524; leave-out folds 0,1,2 gave 0.242558, 0.237553, 0.244461. Mean linear R² 0.3360; cubic R² 0.5775. | supported |
| H2 | 1 | hypothesis | The two activator states have direct predictive coupling in their derivatives: a2 contributes beyond a1 and b1 to a1', and a1 contributes beyond a2 and b2 to a2'. · predicts: For both directions, the 97.5% block-bootstrap lower confidence bound on the held-out R² gain from including the other activa | inconclusive |
| T2 | 1 | test | tests H2 with `test_coupling.py`: a2→a1 mean ΔR² 0.03869, Bonferroni lower 97.5% block-bootstrap bound 0.02311; a1→a2 mean ΔR² 0.03298, bound 0.01895. Statistic min lower bound 0.01895. | supported |
| H3 | 1 | hypothesis | Each FHN pair has reciprocal local activation-recovery dependence: b1 contributes to a1', a1 contributes to b1', b2 contributes to a2', and a2 contributes to b2'. · predicts: Each edge yields a positive conditional held-out derivative-prediction gain with a Bonferroni-adjusted block-bootstrap lower  | inconclusive |
| T3 | 1 | test | tests H3 with `test_recovery.py`: b1→a1 gain ΔR² 0.8481, lower 98.75% bound 0.6681; b2→a2 0.8510, 0.6545; a1→b1 0.3020, 0.2578; a2→b2 0.3060, 0.2616. Minimum lower bound 0.25776. | supported |
| D1 | 2 | decision | Episode 2 will extend the prior supported FHN-like model rather than redo the data report. I will screen the six unresolved directed pairs by adding each source to the target's structured derivative equation in leave-one-recording-out prediction, with block-bootstrap uncertainty; then retain the alr | inconclusive |
| H4 | 2 | hypothesis | None of the six unresolved cross-pair inputs (a1→b2, b1→a2, b1→b2, a2→b1, b2→a1, b2→b1) materially improves held-out derivative prediction once the established local FHN terms and activator-to-activator coupling are included. · predicts: For every screened edge, the simultaneous Bonferroni 99.17% bl | inconclusive |
| T4 | 2 | test | tests H4 with `test_cross_screen.py`: Incremental held-out ΔR² and Bonferroni 99.17% upper bounds: a1→b2 −0.000029 / 0.000091; b1→a2 −0.000051 / 0.000015; b1→b2 0.000006 / 0.000092; a2→b1 −0.001076 / −0.000256; b2→a1 −0.000004 / 0.000042; b2→b1 −0.000275 / 0.000329. Maximum upper bound 0.00032861822 | supported |
| D2 | 2 | decision | Adopt pooled structured least-squares coefficients instead of the rounded first-submission coefficients. The equations preserve the tested sparse FHN structure; the training-only truth-free check showed stable rollouts (10-step change R² 0.908), and submission #2 improved validation one-step change  | inconclusive |

Sessions: [s01](20261204-152737-study-fhn2-structured-0.4-5051-m001-g2c2-r1/s01.md) · [s02](20261204-152737-study-fhn2-structured-0.4-5051-m001-g2c2-r1/s02.md)

## The agent's notes at the end

```
## Learned

The best submission was the sparse FHN-like vector field with pooled training OLS coefficients; validation one-step change R² was 0.5632, versus 0.5503 for the earlier coefficient set and 0.3142 for the linear VAR(1) reference. The training-only check showed a 10-step rollout change R² of 0.908. H1–H3 support cubic activator dynamics, reciprocal activator prediction, and local activation-recovery dependence. H4 found no material gain from the six remaining cross-pair inputs (largest corrected bootstrap upper bound ΔR² = 0.000329); interpret this only as practical exclusion at the 0.01 scale, not proof of no causal effect.

## Try next

Replicate the coupling screen with an independent method or more independent recordings. Test coefficient robustness by fitting each run separately and comparing pooled estimates. Consider modest measurement-noise-aware or continuous-time integration models only if they improve recording-held-out prediction; avoid broad interactions without such evidence. Preserve recording boundaries, block-bootstrap serial data, and use `check` before any new submission.
```
