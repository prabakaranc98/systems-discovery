# Study: ev · `20261204-150035-study-ev-structured-0.4-87375-c009-gen3-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0636 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.438 | – | 0.093 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.097 | 0.093 | 0.438 | – | A fitted linear next-state model is a predictive candidate, not a causal mechanism. The only individually supported edge-like claim is that current_a improves held-out-drive prediction of voltage_v change conditional on  |
| 2 | 2 | 0.097 | 0.093 | 0.438 | – | The recorded telemetry supports conditional predictive usefulness of current_a for next-step voltage change (H1) and held-out predictive usefulness of a joint nonlinear speed basis for next-step current change (H3); it d |

## Discovery trace (lab notebook)

1 observations, 3 hypotheses (2 supported, 1 inconclusive), 3 tests, 3 decisions; 191 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | FILE data/train.csv rows 151414 recordings 242 length min/median/max {'min': 181.0, 'median': 525.0, 'max': 4116.0}
CLEANING: CSV used as supplied, sorted recording,t, no imputation; cross-recording transitions excluded
RANGE speed_kmh km/h 0.0 132.08 missing 0
RANGE current_a A (negative=discharge) | inconclusive |
| H1 | 1 | hypothesis | Adding battery current at time t improves prediction of voltage change at t+1 beyond a linear model using all the other recorded state variables. This is a conditional predictive association, not an identified intervention effect. · predicts: On recordings reserved by id modulo 4 == 3, the full mode | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: 182 training-fit recordings; 60 confirmation recordings (43,418 transitions). Baseline MSE 1.7314564; full model MSE 1.3957871; normalized gain 0.1938653. Recording-bootstrap 95% interval [0.1462152, 0.2496936]. | supported |
| H2 | 1 | hypothesis | Speed at time t adds conditional linear predictive information about battery-current change at t+1, beyond the other six recorded state variables. This is a predictive association, not an identified causal effect of speed. · predicts: On whole training recordings reserved by id mod 4 == 3, adding sp | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: 182 training-fit recordings; 60 confirmation recordings. Baseline MSE 117.6681704, full MSE 117.5877725; normalized gain 0.0006833. Recording-bootstrap 95% interval [-0.0009981, 0.0020202]. | inconclusive |
| H3 | 2 | hypothesis | The episode-1 unresolved speed/current rival is nonlinear rather than adequately represented by one linear speed term: adding a quadratic and cubic speed basis to a model for next-second current change improves held-out-recording prediction beyond the other six recorded state variables. This is a pr | inconclusive |
| T3 | 2 | test | tests H3 with `test_h3.py`: 182 fit recordings, 60 confirmation recordings, 43,418 confirmation transitions. Baseline MSE 117.6681704; nonlinear-speed MSE 116.4039492; normalized gain 0.01074395. Recording-bootstrap 95% interval [0.00525376, 0.01538138]; registered lower percentile statistic 0.00525 | supported |
| D1 | 2 | decision | Episode 2 begins by testing the unresolved H2 nonlinear-speed rival rather than re-screening the already reported data. H3/T3 supports a held-out predictive gain from joint polynomial speed terms, but this is not a causal edge. Next I will audit the existing linear candidate with the training-only c | inconclusive |
| D2 | 2 | decision | The baseline candidate's truth-free check shows good multi-step diagnostic behavior (1-step change R² 0.100; 10-step 0.124), bounded but nontrivial pushes (largest move 0.41 and 0.63 data ranges after 10 steps at 1/3 SD), all 56 equation terms and full 42-pair graph coverage. No glaring stability fa | inconclusive |
| D3 | 2 | decision | First targeted cubic revision exposed a consequential pushed-state failure: 3-SD push over 10 steps moved 5.02 data ranges, despite acceptable 1-SD push, rollout and full graph coverage. The fitted cubic extrapolated poorly. I replaced it with a quadratic-only fit for current change (no added valida | inconclusive |

Sessions: [s01](20261204-150035-study-ev-structured-0.4-87375-c009-gen3-r1/s01.md) · [s02](20261204-150035-study-ev-structured-0.4-87375-c009-gen3-r1/s02.md)

## The agent's notes at the end

```
 (min/median/max). The report covered ranges, units, missingness, autocorrelation and lagged correlations; the rendered brief only retained the speed range explicitly. No validation result was used to test a hypothesis.
- Variables, in order: `speed_kmh`, `current_a`, `voltage_v`, `soc_pct`, `oat_c`, `heater_w`, `ac_w`. Time step 1 s. Current is negative on discharge.
- `test_h3.py` is standalone/reproducible and prints the per-recording gains as well as the registered statistic. It reuses the same reserved drives used for the earlier H2 test; treat H3 as a promising conditional predictive result, not a fresh independent replication or an identified causal relation.

## Candidate model and checks

- Episode-1 model was a linear OLS level-to-increment model (`build.py`); it included all 42 off-diagonal graph pairs, ranked by descriptive lagged correlation. Only H1 was individually tested then. Scores and edge inclusion are not causal verification.
- Baseline `check`: 1-step change R² 0.100; 10-step 0.124; push movement 0.41 and 0.63 data ranges at 1/3 SD; 56 equation terms; 42/42 pairs.
- A cubic-speed revision of the current-change equation failed the 3-SD push check (5.02 data ranges over 10 steps), although 1-SD push was 0.37 ranges. This is an extrapolation/stability warning, not evidence about real intervention behavior.
- Targeted quadratic-only revision (`revise_quadratic.py`) rechecked successfully: 1-step R² 0.100; 10-step 0.124; 1/3-SD pushes 0.41/0.63 ranges; 57 terms; 42/42 pairs. Keep the distinction clear: H3 tested a quadratic+cubic predictive model; the submitted candidate uses quadratic only as a safer approximation. The check tests model behavior on training data, not causal truth.
- Submission #1 (episode 1) validation one-step R² 0.0971. Submission #2 (episode 2) score 0.0970, compared with the stated VAR(1) reference 0.0971. Validation score is prediction-only and did not confirm any claim.

## Next run

1. First use the Strategy section of `playbook.md`; do not restart the study or repeat O1.
2. Start by revisiting a rival or unexamined pair/class. For H1, a useful next question is robustness to load/demand proxies or a second independent whole-drive confirmation. Observational controls still do not establish intervention causality.
3. If investigating H3, use new confirmation recordings if possible and pre-register a meaningful comparison; do not reuse the same candidate/split and call it independent confirmation. Consider time lags and nonlinear alternatives only with selection separated from confirmation.
4. Audit all individual graph claims. H1/H3 support conditional predictive claims only; H2 remains inconclusive; all other pairs remain untested. Do not omit any pair as an established absence.
5. Keep checking rollout and both 1/3-SD pushes after any model change. Avoid the cubic extrapolation pathology unless a principled bounded/stable representation is tested. Track terms, graph coverage, and model/equation agreement.
```
