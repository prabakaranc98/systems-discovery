# Study: chain3 · `20261204-152033-study-chain3-structured-0.4-72088-m001-g1c1-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0512 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 27% | 0.169 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.165 |
| SINDy (equations, model) | – | 100% / 14% | 0.168 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.246 | 0.169 | 1.000 | 100% / 27% | The data support strong measured-state conditional polynomial effects for s2→s1, s1→s2, s3→s2, and s2→s3 (H1–H4; HAC block tests with multiplicity correction and direction replication on validation), but do not identify  |
| 2 | 2 | 0.246 | 0.169 | 1.000 | 100% / 27% | Four ordered pairs (s2→s1, s1→s2, s3→s2, s2→s3) have multiplicity-controlled evidence of measured-state conditional association from quadratic current-state regressions with HAC errors. This is observational evidence, no |

## Discovery trace (lab notebook)

3 observations, 7 hypotheses (4 supported, 3 inconclusive), 11 tests, 3 decisions; 198 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Observed data report: train has 3 recordings/7500 rows and validation 2 recordings/5000 rows, complete s1,s2,s3 dimensionless sampled at 0.1. Script output lists per-variable ranges and means/SDs, per-recording lag-1 autocorrelation, and all lagged correlations. Strong serial autocorrelation (~.978- | supported |
| O2 | 1 | observation | Re-ran the data-report program; its printed lengths, ranges, missingness, autocorrelations and lagged correlations reproduce the report above exactly. | supported |
| H1 | 1 | hypothesis | On training trajectories, s2 has a nonzero conditional effect on the one-step change in s1 after controlling s1 and s3 via a full degree-2 polynomial state basis; this observational conditional effect is consistent with a direct drive, not by itself proof against hidden confounding. · predicts: The  | inconclusive |
| H2 | 1 | hypothesis | On training trajectories, s1 has a nonzero conditional effect on Δs2 controlling the other measured current states with degree-2 polynomials; observational association alone cannot rule out hidden common causes. · predicts: The joint HAC test for s1-associated terms in Δs2 has p<0.0125. | inconclusive |
| H3 | 1 | hypothesis | s3 has a nonzero conditional effect on Δs2 after controlling s1,s2 via degree-2 polynomial state terms; the association may reflect a direct drive but hidden confounding remains possible. · predicts: HAC Wald p for the s3-associated block is below 0.0125. | inconclusive |
| H4 | 1 | hypothesis | s2 has a nonzero conditional effect on Δs3 after controlling s1,s3 via degree-2 polynomial state terms; observational association alone does not exclude unmeasured confounding. · predicts: HAC Wald p for the s2-associated block is below 0.0125. | inconclusive |
| T1 | 1 | test | tests H1 with `conditional_tests.py`: W=3289.342, df=4, HAC p printed as 0 (underflow), training standardized linear term=-0.034219; validation block coefficients have negative linear component in both recordings (-0.02919,-0.06103). | supported |
| T2 | 1 | test | tests H2 with `conditional_tests.py`: W=1151.0534, df=4, HAC p=6.4974607e-248; training standardized linear term=0.020824; validation linear components positive in both recordings (0.01578,0.04289). | supported |
| T3 | 1 | test | tests H3 with `conditional_tests.py`: W=612.09566, df=4, HAC p=3.7352672e-131; training standardized linear term=-0.013695; validation linear components negative in both recordings (-0.013995,-0.025388). | supported |
| T4 | 1 | test | tests H4 with `conditional_tests.py`: W=551.03931, df=4, HAC p=6.0962081e-118; training standardized linear term=0.014786; validation linear components positive in both recordings (0.015168,0.023108). | supported |
| T5 | 1 | test | Corrected criterion metadata for T1: the preregistered cutoff is 0.0125, not 0. The value/result above are unchanged. | supported |
| T6 | 1 | test | Corrected criterion metadata for T2: use the preregistered cutoff 0.0125. | supported |
| T7 | 1 | test | Corrected criterion metadata for T3: use the preregistered cutoff 0.0125. | supported |
| T8 | 1 | test | Corrected criterion metadata for T4: use the preregistered cutoff 0.0125. | supported |
| D1 | 1 | decision | Conditional degree-2 state regressions found strong, multiplicity-controlled associations for s2→s1, s1→s2, s3→s2, and s2→s3 with direction replicated on validation; these are observational conditional effects, not intervention-identified causal claims. The untested s1↔s3 branch remains unresolved;  | supported |
| O3 | 1 | observation | Screen-only follow-up for the unresolved s1↔s3 branch: same degree-2 conditional polynomial/HAC procedure gives training Wald p=.0643 for s1→s3 and .0794 for s3→s1; validation linear block coefficients are small and not direction-consistent. These are unregistered screens, not calibrated edge absenc | inconclusive |
| H5 | 2 | hypothesis | On validation trajectories, s1 has a nonzero measured-state conditional effect on the one-step change in s3, controlling current s1,s2,s3 with a full degree-2 polynomial; this is observational conditional association, not identified direct causation. · predicts: The joint HAC Wald test for all polyn | inconclusive |
| H6 | 2 | hypothesis | On validation trajectories, s3 has a nonzero measured-state conditional effect on the one-step change in s1, controlling current s1,s2,s3 with a full degree-2 polynomial; this is observational conditional association, not identified direct causation. · predicts: The joint HAC Wald test for all polyn | inconclusive |
| T9 | 2 | test | tests H5 with `validation_unresolved.py`: s1->s3 W=3.29515849912 df=4 p=0.509699716534 linear_coef=0.000384295389002; no evidence by registered criterion. | inconclusive |
| T10 | 2 | test | tests H6 with `validation_unresolved.py`: s1? no: s3->s1 W=5.23164137383 df=4 p=0.264344570807; no evidence by registered criterion. | inconclusive |
| H7 | 2 | hypothesis | Lagged state history provides at least one nonzero conditional predictive contribution to the one-step changes beyond a full degree-2 model of the current measured state; this tests temporal memory/noise as an alternative driver class, not a direct edge. · predicts: In training recordings, the joint | inconclusive |
| T11 | 2 | test | tests H7 with `lag_memory_test.py`: joint_lagged_block_W=12.3440477199 df=9 p=0.19460102373; leave_one_recording_out_change_R2_current=0.598327664887 current_plus_lag=0.598249486674 gain=-7.81782127659. | inconclusive |
| D2 | 2 | decision | Carried forward all four prior conditional-association findings and unresolved s1↔s3 directions. Formal two-direction validation HAC tests did not meet the existence threshold (and validation had already been descriptively inspected), so both remain unresolved rather than absent. A distinct lag-hist | supported |
| D3 | 2 | decision | Truth-free check of the retained quadratic model reports mean change R²=.200 at one step and .633 at ten steps; maximum 10-step push movement is .41 data ranges for 1-SD and .65 for 3-SD pushes; 30 terms. These are training-only diagnostics, not causal response validation. Keep model because prior v | supported |

Sessions: [s01](20261204-152033-study-chain3-structured-0.4-72088-m001-g1c1-r0/s01.md) · [s02](20261204-152033-study-chain3-structured-0.4-72088-m001-g1c1-r0/s02.md)

## The agent's notes at the end

```
# Chain3 study notes — episode 2 of 2 (final)

## What was learned
- Data report O1 (`observe.py`): train 3 recordings / 7,500 rows, validation 2 / 5,000; s1,s2,s3 complete, dimensionless, sampled at 0.1. Strong lag-1 autocorrelation (~.978–.991 training, up to .997 validation); never difference across recording boundaries.
- Episode 1 found multiplicity-controlled HAC evidence for measured-state conditional associations s2→s1, s1→s2, s3→s2, and s2→s3 in full quadratic regressions of changes on current state (H1–H4). This is not definitive direct causality.
- Remaining s1→s3 and s3→s1 pairs were screened in training (p=.0643 and .0794; not absence tests). Episode 2 HAC validation tests p=.510 and .264 at threshold .0125 did not support effects. Validation had already been descriptively inspected, and non-significance does not prove absence; both remain unresolved.
- Tested lagged-state history beyond current quadratic state as a distinct driver/predictor class (H7): HAC block p=.195; leave-one-recording-out change R² .59833 current-only vs .59825 with lagged terms. This was inconclusive and does not rule out subtle/longer memory or infer delayed causal edges.
- Retained full quadratic model: previous and final submission validation one-step R²=.2457 vs VAR reference .1639. Training-only check gave change R²=.200 at one step and .633 at ten steps; 10-step push movement .41/.65 data ranges for 1/3-SD pushes. These support finite predictive rollout, not causal push validity; 30 terms leave overfitting/complexity concerns.

## What to try next
- Get new independent recordings or designed interventions/pushes, especially to resolve s1↔s3; avoid reusing already inspected validation data as confirmatory evidence.
- Test robust conditional effects under plausible model alternatives (e.g. smooth nonlinear bases, noise/measurement-error sensitivity) and control shared trends; use multiplicity-adjusted inference and distinguish prediction from edge existence.
- Compare a sparse/regularized quadratic or other low-complexity dynamics against the current 30-term model on genuinely new runs. Check longer rollouts and push responses against interventions if available.
- Keep unresolved directions represented provisionally; do not interpret non-significance or fitted terms as causal absence/presence.
```
