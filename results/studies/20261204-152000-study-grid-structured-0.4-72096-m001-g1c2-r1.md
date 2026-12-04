# Study: grid · `20261204-152000-study-grid-structured-0.4-72096-m001-g1c2-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0473 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1997874, Requested 13715. Please try again in 348ms. Visit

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

1 observations, 6 hypotheses (3 supported, 1 refuted, 2 inconclusive), 6 tests, 1 decisions; 183 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report: 3 train and 2 validation recordings, each 4000 samples, no missing values. dt=0.05 s; w1..w5 frequency deviations (units unspecified), phi2..phi5 phases relative to bus 1 in radians. Variables range roughly -1.6 to 1.5. Lag-1 autocorrelations are very high (w about 0.974–0.979, phases 0 | inconclusive |
| H1 | 1 | hypothesis | At least one of the five frequency derivatives has a nonzero conditional response to the contemporaneous phase-difference sine features, after controlling for all five current frequencies; this is an existence claim for the group, not support for every pairwise angle edge. · predicts: For at least o | inconclusive |
| H2 | 1 | hypothesis | At least one phase derivative has a conditional dependence on current bus frequencies after controlling for the other current frequencies; the test concerns the group and does not establish each of the eight candidate links separately. · predicts: At least one target phi2..phi5 rejects the joint nul | inconclusive |
| T1 | 1 | test | tests H1 with `conditional_dynamics.py`: Adjusted min p=0.0 (underflow; all five HAC joint tests are overwhelmingly significant; Wald statistics 3361.91–6576.34). Conclude existence of conditional phase-feature association for one or more frequency derivatives in training data. The group test does n | supported |
| T2 | 1 | test | tests H2 with `conditional_dynamics.py`: Adjusted minimum p=0.0 (underflow). All four phase targets have enormous HAC joint-Wald statistics (2.01e6–2.97e6). Frequency coefficients in each derivative closely match -w1 + w_bus: phi2 [-0.988,-1? output coeff list begins -0.988462,0.988127,...], phi3 [- | supported |
| H3 | 1 | hypothesis | At least one specific contemporaneous bus-pair sine contrast has a nonzero conditional coefficient in a frequency derivative, controlling for current frequencies and all other pairwise sine contrasts. · predicts: The smallest Bonferroni-adjusted one-coefficient HAC p-value over 50 (5 frequency targe | inconclusive |
| T3 | 1 | test | tests H3 with `pair_contrasts.py`: Training minimum Bonferroni p=0.00796352 (one of 50 terms passes familywise 0.01), but independent validation minimum Bonferroni p=0.779172 (zero pass). Registered max adjusted p=0.779172. The leading train term w1 sin(bus1-phi5) has beta -2.408; validation estimat | inconclusive |
| H4 | 1 | hypothesis | A compact physics-shaped one-step predictor (frequency changes from current frequencies plus sine phase-difference features; phase changes from frequency differences) predicts validation state changes better than a linear VAR(1) fit on training recordings. · predicts: Mean validation R² of predicted | inconclusive |
| T4 | 1 | test | tests H4 with `predict_compare.py`: VAR mean validation change R²=0.587959. Physics-shaped model mean=0.587024; gain=-0.000935 (frequency R² mostly 0.20–0.35; phase R² about 0.989–0.990). Thus it does not beat VAR by the registered 0.01 threshold; VAR phase prediction benefits from state information | refuted |
| H5 | 1 | hypothesis | Each measured phase's one-step increment is approximately Δt times (its own bus frequency minus w1), with no material contribution from other bus frequencies or an intercept, in both train and validation recordings. · predicts: Across the four phase targets and two data splits, the maximum coefficie | inconclusive |
| T5 | 1 | test | tests H5 with `kinematics_magnitude.py`: Maximum coefficient deviation was 0.0005081 in train and 0.0005004 in independent validation; all eight expected coefficients are within 0.00051 of their expected increment values (other-frequency terms and intercepts also close to zero). | supported |
| D1 | 2 | decision | Episode 2 carry-forward: retain H1/H2/H5 as group/magnitude evidence, but do not infer individual H1 edges from H1. H3 remains an unresolved validation failure and H4 only rejects the registered +0.01 prediction improvement, not causal edges. Ledger has no tested ordered pair absences (72 provisiona | inconclusive |
| H6 | 2 | hypothesis | At least one of the 20 cross-bus previous-sample frequency terms has a nonzero conditional coefficient in a frequency derivative on unused validation recordings, given all five contemporaneous frequencies and all ten contemporaneous sine phase contrasts. This is evidence of incremental lagged predic | inconclusive |
| T6 | 2 | test | tests H6 with `lagged_freq_test.py`: Validation minimum Bonferroni-adjusted HAC p-value across 20 cross-bus lagged-frequency terms was 1.0. The smallest unadjusted p-value was 0.13817 (w1 lagged to Δw5); none passed family-wise .01. | inconclusive |

Sessions: [s01](20261204-152000-study-grid-structured-0.4-72096-m001-g1c2-r1/s01.md) · [s02](20261204-152000-study-grid-structured-0.4-72096-m001-g1c2-r1/s02.md)

## The agent's notes at the end

```
ss-correlate.
- Investigated phase-to-frequency derivative effects, frequency-to-phase kinematics, individual sine contrast stability, and one-step nonlinear-vs-linear prediction.

## Evidence and statuses
- H1 supported (conditional association only): phase-difference sine feature family is jointly associated with one or more frequency derivatives after controlling current frequencies; HAC lag 20, Bonferroni-adjusted group p underflowed to 0. It does not decide individual bus links or intervention causality.
- H2 supported (group existence): current frequencies associate with phase derivatives. The regression coefficients are descriptively close to w_i-w1 but group test alone is not individual edges.
- H5 supported (magnitude replication): forward phase increments fit Δphi_i≈0.05(w_i-w1), with max coefficient error .000508 in train and .000500 in independent validation. Highest-confidence individual links are w1→phi2..phi5 and w2→phi2, w3→phi3, w4→phi4, w5→phi5.
- H3 inconclusive: among 50 conditional sine contrast coefficients, one passes train Bonferroni (.00796), none passes in validation (min adjusted p .779); no specific phase-to-frequency contrast is independently verified. Do not call other candidates absent.
- H4 refuted as a useful-prediction claim: phase-physics / sine-feature model did not beat VAR by registered +.01; VAR validation mean change R² .58796 vs candidate .58702.

## Submission/model state
- `model.py` and `equations.json`: training-fitted linear VAR(1) written as derivative coefficients, used as a predictive model rather than a causal assertion.
- `graph.json`: all 72 non-self directed pairs retained; the 8 kinematic links rank .99, remaining edges ranked provisionally using absolute VAR coefficients. Do not treat provisional ranks as causal support or omission as tested absence.
- `check`: 1-step change R² .580; 10-step rollout change R² .860; 1 SD pushes maximum move .69× data range, 3 SD pushes 1.04×; 90 equation terms. VAR transition max eigenvalue magnitude .9921.

## Unresolved / next episode agenda
1. Submit/check files if not already submitted. Preserve distinctions between observational association, specific conditional edges, and prediction.
2. Investigate a different driver branch before further tuning: conditional frequency-frequency effects and residual dependence after current frequencies; use preregistered recording-held-out tests.
3. For phase→frequency, reparameterize with physically interpretable angle contrasts, address collinearity/latent load noise, and confirm edge candidates on unused recordings; never promote H1 group result to every pair.
4. Test if frequency damping/other bus couplings are stable conditional effects using block/recording-level confirmation and multiplicity correction. No absence claims yet.
5. Improve rollout/push model if feasible, comparing simple VAR baseline against stable constrained models on held-out recordings. Keep kinematic phase relation in equations where appropriate.
```
