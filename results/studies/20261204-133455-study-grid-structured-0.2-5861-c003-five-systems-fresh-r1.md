# Study: grid · `20261204-133455-study-grid-structured-0.2-5861-c003-five-systems-fresh-r1`

Experiment E007 · harness agent-study 0.2.2 · model `gpt-6-luna` · 2 episodes · $0.0772 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.955 | 100% / 100% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.581 | 0.568 | 0.955 | 100% / 100% | The system follows swing-like dynamics: phase derivatives are relative frequencies, and frequency derivatives are net-injection constants plus weak self-damping and sparse sine-of-phase-difference coupling. The inferred  |
| 2 (chosen) | 2 | 0.587 | 0.575 | 0.955 | 100% / 100% | The phases obey d(phi_i)/dt = w_i - w1. Frequency derivatives have constant injections, strong local damping in the one-step forecast representation, and sparse sinusoidal phase-difference coupling over the supported bid |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (1 open, 3 supported), 3 tests, 1 decisions; 249 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 recordings of 4,000 samples each (200 s at 0.05 s); validation has 2 recordings of 4,000. Variables are five frequencies and four phases relative to bus 1. Values are bounded in moderate ranges (frequencies roughly around 0, phase angles near -0.5 to 0.5 rad); recordings must be handled  | inconclusive |
| H1 | 1 | hypothesis | The phases evolve approximately as d(phi_i)/dt = w_i - w_1, while frequency accelerations are driven by local damping and sparse pairwise sinusoidal phase-coupling terms (including a constant net injection). · predicts: Regression of one-step changes on the current state should predict phase changes | inconclusive |
| T1 | 1 | test | tests H1 with `fit1.py`: Within-recording finite-difference phase derivative identity dphi_i/dt = w_i-w_1 achieved R² 0.9885–0.9902. Frequency derivative regression on only linear frequency features gave poor held-out recording R² 0.006–0.013; adding all 10 sine phase-pair features raised held-out R | supported |
| H2 | 1 | hypothesis | Frequency dynamics have a sparse physical topology: each bus's acceleration is damping plus phase-difference sine terms from only directly connected buses; averaging over multi-sample windows will reduce load-noise contamination and expose stable edges. · predicts: For a small subset of bus-pair sin | inconclusive |
| H3 | 1 | hypothesis | The identified sparse topology forms the dominant frequency equations: each bus has a constant net injection, weak self-frequency damping, and coefficient about 2 on each directly connected neighbor's sine phase-difference term. The phase rates are the relative bus frequencies. · predicts: A structu | inconclusive |
| T2 | 1 | test | tests H3 with `fit4.py`: Constrained 0.5-s-window fits gave all neighbor-coupling magnitudes 1.92–2.22, constants [1.507,-0.493,-0.508,1.098,-1.572], and self-frequency coefficients [-0.028,-0.099,0.008,-0.018,-0.021]. The two validation recordings' per-variable one-step change R² averaged to 0.581  | supported |
| O2 | 2 | observation | Episode 2 begins with an existing physical-model submission at validation R² 0.581 (submission #1), just below the linear VAR reference 0.588. The workspace preserves prior tests and a fitted sparse topology: bidirectional links 1–2, 1–5, 2–3, 2–4, 3–4, 4–5; phase rates are relative frequencies. New | inconclusive |
| H4 | 2 | hypothesis | One-step frequency changes are more accurately predicted by a regularized linear combination of the current frequencies and relative phases (VAR/increment regression) than by the previous hand-structured physical coefficients; keeping exact phase-rate identities and selectively blending candidate mo | inconclusive |
| T3 | 2 | test | The VAR/increment-regression comparison found pooled linear-current-state derivative fits (all nine state inputs) gave validation frequency-change R² [0.200, 0.351, 0.246, 0.319, 0.210], versus the previous model's reported overall score 0.581. Exact relative-frequency phase updates remain ~0.989. L | supported |
| D1 | 2 | decision | For the final one-step predictor, use direct one-sample derivative fits with the supported local phase-coupling features and exact phase-rate identity, rather than long-window coefficients intended to identify the latent drift. The one-step fit's held-out-recording and validation scores consistently | inconclusive |

Sessions: [s01](20261204-133455-study-grid-structured-0.2-5861-c003-five-systems-fresh-r1/s01.md) · [s02](20261204-133455-study-grid-structured-0.2-5861-c003-five-systems-fresh-r1/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

## What was learned
- The prior sparse physical predictor scored 0.581; its long-window parameters represented latent smooth drift but were not optimal for one-step change prediction.
- Fit frequency increments directly at one sample (dt=0.05), using within-recording differences and current-state features. The local sine-coupling features plus each bus's own frequency fit yielded validation R² 0.58734 across variables, nearly matching the 0.588 VAR(1) reference. The five frequency R² values were [0.201, 0.351, 0.248, 0.319, 0.211]; relative-frequency phase updates scored about 0.989 each.
- Direct one-step fitting outperformed models fit at 2–20 sample windows when evaluated against one-step validation changes. Dense all-pair or higher-order features did not help consistently. Adding every frequency as a predictor offered no clear gain over each target's own frequency plus the local sine terms.
- The discovered physical graph from earlier tests remained a sparse bidirectional network: 1–2, 1–5, 2–3, 2–4, 3–4, 4–5. Phase rates are relative bus frequencies.
- One-step regressions produced self-frequency coefficients around -0.5, whereas multi-sample averaging produced weak damping around -0.03. This distinction likely reflects the one-step prediction objective/state noise rather than a revised interpretation of the latent smooth dynamics; don't conflate fitted forecast coefficients with the physical drift without additional noise analysis.

## Next ideas
- Test whether a modest blend of direct one-step and smoothed-window physical fits improves out-of-recording score; choose blend by leave-one-recording-out CV, then verify validation.
- Test simple regularization/shrinkage or per-target calibration of the one-step fit, but use held-out recordings to avoid tuning to the two validation recordings.
- When possible, estimate measurement/load-noise effects explicitly and distinguish predictive conditional means from the latent deterministic power-flow equations.
```
