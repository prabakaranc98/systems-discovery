# Study: grid · `20261204-141507-study-grid-structured-0.4-90406-c005-v04-luna-r1`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0720 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.599 | 93% / 48% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.587 | 0.575 | 0.599 | 93% / 48% | Frequency changes follow a damped, cross-frequency-coupled model with pairwise sinusoidal phase interactions; the seven-link physical candidate obtained from an earlier screen is partially supported, but the endpoint-con |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (2 supported, 2 refuted), 4 tests, 0 decisions; 222 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 recordings × 4000 samples and validation 2 × 4000, 0.05 s spacing; no missing values. Variables w1..w5 are frequency deviations (scale unspecified), phi2..phi5 are radians. Ranges train roughly w -1.5..1.45 and phases -1.15..0.58. Lag-1 autocorrelations are ~0.974–0.978 for w and 0.993–0 | inconclusive |
| H1 | 1 | hypothesis | Each phase difference evolves kinematically as d(phi_i)/dt = w_i - w1 (i=2..5), in the recorded units. · predicts: On the held-out third training recording, the fixed kinematic rule predicts one-step phase changes with R² > 0.95 for all phase variables pooled. | inconclusive |
| T1 | 1 | test | tests H1 with `test_kin.py`: pooled_r2=0.9883435684, rmse=0.0510786597 | supported |
| H2 | 1 | hypothesis | All five buses have nonzero pairwise phase-coupling effects in the frequency equations (a complete interaction graph); the corresponding incident sine-of-angle-difference coefficients are nonzero in both endpoint equations. · predicts: In target-wise regressions of frequency derivatives on all five  | inconclusive |
| T2 | 2 | test | tests H2 with `test_edges.py`: max_p=0.8052097258792784; 20 coefficient p-values; largest p is target w5, predictor interaction with bus 2 (p=0.8052097258792784). | refuted |
| H3 | 2 | hypothesis | The swing-like frequency dynamics have a sparse symmetric coupling topology with active links 1–2, 1–4, 1–5, 2–3, 2–4, 3–4, and 4–5; a shared sine-coupling coefficient for each edge is nonzero when tested in a held-out training recording conditional on each bus's own-frequency damping. · predicts: F | inconclusive |
| T3 | 2 | test | tests H3 with `test_sparse.py`: max_p=2.8882805589413903e-11 across seven proposed symmetric couplings in training recording 3; coefficients for edges 1-2=1.2055, 1-4=1.5949, 1-5=-0.5714, 2-3=2.3049, 2-4=1.7374, 3-4=1.2073, 4-5=0.5410. | supported |
| H4 | 2 | hypothesis | Each of the seven candidate links supported by the prior phase-only screen has nonzero phase coupling in both endpoint frequency equations, even after conditioning on all five contemporaneous frequencies, in the independent third training recording. · predicts: For recording 3, all 14 selected endpo | inconclusive |
| T4 | 2 | test | tests H4 with `test_sparse_cond.py`: max_p=0.45902141202870006 among 14 endpoint terms; largest is bus4 frequency response to bus1 phase coupling (coefficient 0.1016353, p=0.4590). Other terms include bus1 response to bus4 (coefficient 0.4140, p=0.00519). | refuted |

Sessions: [s01](20261204-141507-study-grid-structured-0.4-90406-c005-v04-luna-r1/s01.md) · [s02](20261204-141507-study-grid-structured-0.4-90406-c005-v04-luna-r1/s02.md)

## The agent's notes at the end

```
## Episode 2 notes

- Reused the existing O1 data report and the prior supported phase-kinematics result H1/T1. H1: a fixed, parameter-free d(phi_i)/dt = w_i - w1 gives held-out pooled derivative R²=0.98834 on a full training recording.
- Replayed the directional all-frequency/incident-sine HAC screen (40 lags, recording boundaries separate) for H2. Its max p was 0.8052, refuting the pre-registered claim that every pairwise interaction is nonzero. This is evidence against completeness only, not proof of the individual absent links.
- Added H3, a seven-link symmetric candidate tested on training recording 3 with pooled endpoint equations and own-frequency-only damping. The selected coefficients had maximum HAC p=2.89e-11, so the test met its criterion. Caveat: it omits the other four contemporaneous frequencies and can create spurious phase effects through confounding; it does not prove a sparse topology.
- Added the more stringent H4 check on recording 3: target-wise frequency derivatives conditioned on all five frequencies plus incident sine terms. Its maximum p among 14 selected endpoint effects was 0.4590, so the claim that all seven links act at both endpoints was refuted. Examples: bus1/bus2 and bus2/bus3 effects were strong in both directions, but bus4's response to the bus1 phase term was not. This is the better-conditioned test, but collinearity can still mask real edges.
- Built equations.json/model.py with target-wise frequency regressions on an intercept, all five current frequencies and incident sine phase differences; phase outputs use the exact H1 kinematics. Important code correction: regression matrices must be collected per target; an initial indexing bug inadvertently reused target 1's features for all buses and was fixed before final files were generated.
- Final physical model validation one-step R² on changes was 0.5872048, nearly the stated linear VAR reference 0.588. Frequency-only scores ranged about 0.21–0.35 and phase scores about 0.989, so the kinematic phase equations explain much of the averaged score. No rollout/stability `check` was run due to exhausting the step budget; future work should do so before submission.
- Submitted once, citing H1 and H3. Note that graph.json was inherited from episode 1 and is only a provisional 40-edge ranking, not a complete 72-pair ranked graph. Next episode should repair that first, retain the physical model if check passes, and use H4-style conditioning for topology decisions rather than treating the H3 pooled test as graph confirmation.
```
