# Study: grid · `20261204-143248-study-grid-structured-0.4-67363-c007-gen1-r0`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0537 · stop: episodes done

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

1 observations, 2 hypotheses (2 open), 0 tests, 1 decisions; 168 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Initial report script/data_report.py reads train and validation separately, groups rows by recording, reports lengths, time bounds, ranges, missing counts, lag-1 autocorrelation, strongest lagged cross-time correlations (lags 1,2,5), and units supplied by brief. No cleaning/raw alignment needed for  | inconclusive |
| H1 | 1 | hypothesis | Every listed frequency-to-phase edge is a direct conditional effect: w1 and the local bus frequency each contribute to the derivative of each relative angle phi2..phi5, conditional on all five simultaneous frequencies and recording-specific intercepts. · predicts: In unused validation recordings, al | inconclusive |
| D1 | 2 | decision | Episode 2 carry-forward: O1 is the required reproducible report and will not be redone. H1 remains open and untested despite the earlier test_h1.py; the prior notebook notes a result-reproduction problem, so I will validate script/result matching before claiming support. No causal absences are estab | inconclusive |
| H2 | 2 | hypothesis | At least one relative phase coordinate phi2..phi5 has a nonzero direct conditional linear-in-sine effect on at least one bus frequency derivative dw_i/dt, i=1..5, in the validation recordings, conditional on all five simultaneous frequencies, the other sine phase coordinates, and recording intercept | inconclusive |

Sessions: [s01](20261204-143248-study-grid-structured-0.4-67363-c007-gen1-r0/s01.md) · [s02](20261204-143248-study-grid-structured-0.4-67363-c007-gen1-r0/s02.md)

## The agent's notes at the end

```
ly prioritized the unexamined phase-coordinate-to-frequency-derivative driver class before predictor tuning.
- H2 was registered as a group existence test: at least one of 20 sine-phase coefficients in five frequency-derivative regressions, controlling five frequencies, all four sine phase coordinates, and recording intercepts, validation-only; within-record Newey-West HAC lag 20; familywise threshold .0025. `test_h2.py` repeatedly ran and printed `value 1e-16` (minimum p floored at 1e-16; most extreme exploratory coefficient was target w2/source phi2, estimate -6.3288 and t=-64.43). However every `record(kind=test)` attempt was rejected by the harness's reproduction check. Therefore H2 was **not tested in the accepted notebook**, and it cannot be cited as support. Exploratory result has potential latent load confounding and HAC limitations; group finding would not imply all listed effects.
- Failed attempts included recording result strings both with/without `value` label, setting statistic/threshold fields, and reducing script output to a single line. Investigate whether the rerun environment, output parsing, or required format is responsible; do not treat failed registrations as evidence.

## Artifacts / system findings
- `build.py` generated `equations.json`, `graph.json`, and `model.py` from a training regression. Phase-coordinate derivatives were hard-coded as the relative-frequency kinematic relation, and frequency derivatives use current frequencies plus sine phase-coordinate features. These are **candidate fitted equations**, not established causal laws.
- `graph.json` ranks provisional driver classes but does not test absences. Its scores are heuristics; no edge in it is confirmed and omitted pairs should not be read as tested absences.
- The mandatory `check` was not run. No submission was completed: the final submit was refused because no accepted hypothesis test exists. No validation score for these artifacts is available.

## Next actions if continuing
1. Debug the `record(kind=test)` script reproduction mechanism with a minimal deterministic script and exact recognized output format; check whether any values in `result` or script output are parsed specially.
2. Successfully record a test for the already-registered H2 and/or H1 before using either as evidence. Preserve their original claims and thresholds; do not retroactively change claim type.
3. Run `check` on current artifacts; inspect rollout, push stability, term count, graph coverage. Compare persistence and linear VAR; revise only with clear evidence and test causal claims separately.
4. Inspect coefficients by training recording, and confirm candidate phase effects on unused recordings; consider shared latent load, nonlinear pairwise phase differences and simultaneous autocorrelation.
5. Update graph ranking for every ordered pair; rank unsupported candidates provisionally and omit an edge only following a valid test of absence. Then submit citing accepted, supported tests.
```
