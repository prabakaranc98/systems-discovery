# Study: grid · `20261204-152000-study-grid-structured-0.4-72076-m001-g1c1-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0470 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1986572, Requested 15216. Please try again in 54ms. Visit 

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| agent | no valid submission | – | – |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (1 open, 4 supported, 1 inconclusive), 5 tests, 0 decisions; 189 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report: 3 train recordings and 2 validation recordings, each 4000 samples (dt=0.05 s), all 0 missing. w1..w5 ranges train roughly [-1.51,1.45], validation [-1.60,1.51] (frequency units unspecified); phi2..phi5 radians roughly train [-1.21,0.58], validation [-1.36,0.53]. Within-recording lag-1 a | inconclusive |
| H1 | 1 | hypothesis | The first-order phase update law predicts phase changes on an unused recording with R² > 0.95. · predicts: On training recording 2, pooled R² of fixed Δphi_i=0.05(w_i-w1) exceeds 0.95. | inconclusive |
| T1 | 1 | test | The fixed phase kinematics law passes a recording-held-out prediction check. This supports using Δphi_i≈dt(w_i-w1) in equations, but the prediction statistic does not independently decide any individual edge's causal existence. | supported |
| H2 | 1 | hypothesis | All eight stated frequency-to-phase conditional effects are nonzero with the predicted signs after adjustment for the other measured state variables. · predicts: In held-out recording 2, minimum signed Newey-West t statistic among the eight target coefficients exceeds 4.5. · refines H1 | inconclusive |
| T2 | 1 | test | All eight conditional frequency-to-phase effects passed the pre-registered familywise directional criterion in the untouched recording. Coefficients are close to -1 for w1 and +1 for local wi (per second), strongly consistent with the kinematic law. These are conditional effects in measured-state eq | supported |
| H3 | 1 | hypothesis | At least one direct pairwise phase-difference coupling drives a frequency derivative in the measured 5-bus state equations. · predicts: In full symmetric 10-edge swing regression on recording 2, minimum Bonferroni-adjusted two-sided HAC p-value across pair parameters is below 0.01. | inconclusive |
| T3 | 1 | test | The familywise group test rejects the null of no symmetric sine coupling: at least one pairwise coupling is conditionally nonzero in the measured-state swing regression. Several individual fit terms are extremely strong in this screening recording, while others are weak; because all were tested in t | supported |
| H4 | 1 | hypothesis | Each of the six screened bus-pair couplings has a nonzero conditional symmetric sine effect on the corresponding frequency equations in recordings 0 and 1. · predicts: The largest Bonferroni-adjusted two-sided HAC p-value among the six named pair parameters is below 0.01. · refines H3 | inconclusive |
| T4 | 1 | test | Independent recording confirmation supports all six preregistered candidate connections. In the full 10-term symmetric model fitted jointly to recordings 0 and 1, each of the six coefficients is ≈1.92–2.02 and has a Bonferroni-adjusted 20-lag HAC p-value below 2e-240. This decides those six conditio | supported |
| H5 | 2 | hypothesis | At least one of the 20 cross-bus frequency-to-frequency conditional effects is nonzero in the measured-state frequency derivative law, after controlling for all five current frequencies, intercepts, and all 10 candidate phase-difference sine terms; this is a group claim of AT LEAST ONE, not a claim  | inconclusive |
| T5 | 2 | test | tests H5 with `test_cross_w.py`: Minimum Bonferroni-adjusted p=0.1427847 for w4→w5. Other coefficients also fail familywise significance; see printed coefficient/p table. | inconclusive |
| H6 | 2 | hypothesis | Each of the four bus pairs not confirmed in H4 (1–3, 1–4, 2–5, 3–5) has a conditional symmetric sine-coupling coefficient practically equivalent to zero (absolute value <0.20 in the chosen frequency-derivative model), controlling for intercepts, own frequency damping, and all 10 candidate phase-diff | inconclusive |

Sessions: [s01](20261204-152000-study-grid-structured-0.4-72076-m001-g1c1-r1/s01.md) · [s02](20261204-152000-study-grid-structured-0.4-72076-m001-g1c1-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes — power network

## Data / methods
- 3 train recordings and 2 validation recordings, 4000 samples each, dt=.05s, no missing values. Frequency units unspecified; phases radians. Strong lag-1 autocorrelation (w about .975, phases about .994–.996), so naïve independent-row standard errors are inappropriate.
- `report.py` reproduces ranges, units, missingness, autocorrelation and lagged-correlation screening. The lag screen is association only.
- H1/T1: fixed phase kinematics Δphi_i=.05(w_i-w1), held-out train recording 2, R²=.98834. H2/T2: conditional regressions on all measured states in recording 2 had all eight expected frequency-to-phase coefficients near ±.99 and minimum signed 1-second HAC t=396.8; supports conditional dynamic effects, not intervention evidence.
- H3/T3: symmetric all-pair sine swing regression on recording 2 found at least one conditional coupling (min Bonferroni p=1.6e-112), but this was group-level screening only.
- H4/T4: independent recordings 0 and 1 confirmed all six screened pair coefficients (1-2, 1-5, 2-3, 2-4, 3-4, 4-5), conditional on all ten phase-difference features; six-adjusted p max=1.84e-240. This does not decide the four other bus pairs (1-3,1-4,2-5,3-5); do not call them absent.
- `model.py` uses exact Euler phase updates and symmetric sine terms for the six confirmed pairs, with fitted bus intercepts and damping. `check`: one-step change R²=.579, 10-step rollout R²=.859; 1-SD and 3-SD pushes stable by reported bounds (largest move .61 and .77 data ranges). 30 terms. Graph lists all 72 non-self ordered variable pairs; supported variable edges scored highest, other scores are provisional screening rankings only. The equation/intercept fit is predictive; it does not prove unsupported graph edges.

## What to try next (episode 2)
1. Explicitly test the four unresolved bus pairs, preferably with recording-held-out confirmation and an equivalence/confidence-bound design if attempting absence (nonsignificance alone is not absence). Analyze each pair conditionally on all other pair terms; account for multiplicity.
2. Investigate an unexamined branch/rival: robust nonlinear/lagged or common-load effects; compare the symmetric sine law with less constrained target-specific models and recording-specific estimates. Check longer-lag residual dependence and whether coupling estimates replicate across all recordings.
3. Compare the fitted physical model with VAR(1) (reference validation R²=.588), and inspect validation one-step R² through submission. Current check's 1-step training R²=.579 is close to VAR reference but not itself a validation result.
4. Before final submission, revisit graph scoring: top entries include tested conditional effects; all remaining pairs are unverified, not decided absent. Keep model terms restricted to tested dynamics and run `check` after revisions.
```
