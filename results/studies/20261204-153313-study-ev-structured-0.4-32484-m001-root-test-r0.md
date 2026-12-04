# Study: ev · `20261204-153313-study-ev-structured-0.4-32484-m001-root-test-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0445 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1989037, Requested 17716. Please try again in 203ms. Visit

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.938 | – | 0.093 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.097 | 0.093 | 0.938 | – | Telemetry is strongly autocorrelated and drive-segmented. I use a regularized linear autonomous first-difference model (ridge VAR on current state levels), with all measured pairs retained and ranked by standardized fitt |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (5 supported, 1 inconclusive), 6 tests, 0 decisions; 161 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 151,414 rows across 242 separate drives (length 181–4116 s); validation has 59,448 rows across 81 drives (186–2452 s). Seven variables are complete. The report gives units from the brief: speed km/h, current A (negative discharge), voltage V, SOC %, outside-air temperature °C, heater an | inconclusive |
| H1 | 1 | hypothesis | A regularized one-step model using current state and recent first differences predicts next-step changes better than persistence on unseen drives. · predicts: On held-out training recordings, mean variable-wise change R² (MSE improvement over zero-change prediction) is positive. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Output: train_recordings 194 test_recordings 48 rows 29024; per_variable_R2 {'speed_kmh': 0.601102, 'current_a': 0.199698, 'voltage_v': 0.202242, 'soc_pct': 0.05296, 'oat_c': 0.0299, 'heater_w': 0.012163, 'ac_w': -0.002646}; mean_variable_R2 0.15648851539179123; mean_driv | supported |
| H2 | 1 | hypothesis | Battery current has a positive conditional effect on subsequent voltage change: more charging/less discharge current predicts a voltage rise, even after controlling for voltage, SOC, speed, climate and accessory loads, recent changes, and drive-specific mean differences. · predicts: In a drive-demea | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: n=150930, clusters=242; standardized current coefficient 0.5533075, cluster SE 0.0229828, 99% CI [0.4936354, 0.6129797], t=24.07485. | supported |
| H3 | 1 | hypothesis | Battery current predicts subsequent SOC change: more positive current (charging or reduced discharge) is associated with a higher next-step SOC increment, conditional on the other measured state levels and recent changes. · predicts: The drive-demeaned, cluster-robust regression current_a coefficien | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: n=150930, clusters=242; standardized current coefficient 0.0147642, cluster SE 0.00704094, 99% CI [−0.00351681, 0.03304517], t=2.09690. | inconclusive |
| H4 | 1 | hypothesis | The instantaneous recorded state alone contains enough information for a linear autonomous one-step law to predict nonzero changes on unseen drives; this is implementable by the required predict(X) interface. · predicts: A complete-drive held-out linear regression using state levels only achieves po | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: test_drives 48 rows 29072; per_variable_R2 {'speed_kmh': 0.4135471915605723, 'current_a': 0.06754295557650947, 'voltage_v': 0.1888451892452755, 'soc_pct': 0.01488110896318573, 'oat_c': -0.001101582237363452, 'heater_w': 0.0013479459261875881, 'ac_w': 0.0011490506580695836 | supported |
| H5 | 2 | hypothesis | A modest nonlinear state-only predictor improves unseen-drive prediction of one-step changes beyond the linear state-only law. · predicts: On the same fixed 80/20 drive split, a ridge model with standardized state squares and pairwise interactions has macro change R² at least 0.005 greater than line | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: test_drives 48 rows 29072; linear_R2 [0.4135471915605702, 0.06754295557650547, 0.1888451892452463, 0.01488110896318573, -0.00110158223736323, 0.0013479459261863669, 0.0011490506580696946]; quadratic_R2 [0.5376229245613515, 0.0752403178353298, 0.25941460900145696, 0.015791 | supported |
| H6 | 2 | hypothesis | Vehicle speed contains conditional one-second predictive information about subsequent battery-current change beyond other measured state levels, their recent changes, and drive-specific means. · predicts: A drive-demeaned cluster-robust joint test of speed level and speed change terms in a Δcurrent  | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: n 150930 clusters 242 speed_coefficients [0.010385990609551086, -0.16968130263684544] wald_chi2 579.621412964076 df 2 p_value 1.3702801873068014e-126 | supported |

Sessions: [s01](20261204-153313-study-ev-structured-0.4-32484-m001-root-test-r0/s01.md) · [s02](20261204-153313-study-ev-structured-0.4-32484-m001-root-test-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes — EV telemetry

- Data are already clean CSVs: one-second rows, drive IDs separate; 242 training drives / 81 validation, no missing values. Never take differences across drive boundaries.
- Huge level autocorrelation is not itself evidence of causal links. Lagged raw correlations are dominated by shared persistence/trends. Evaluate *changes* and condition on other measured signals; use full-drive holdout for prediction.
- H1: fixed-seed, complete-drive holdout (48 drives) of ridge regression on state plus current first differences predicted next changes with macro R² 0.1565 (per-drive average 0.1631). This model is not directly deployable in the required stateless `predict(X)` interface.
- H2: drive-demeaned regression, all seven state levels and first differences, cluster-robust uncertainty (242 recording clusters) showed standardized current→next voltage-change coefficient 0.5533, 99% CI [0.4936, 0.6130]. Observational support; possible time-varying load/sensor alignment confounding remains.
- H3: same test for current→SOC change yielded coefficient 0.0148, 99% CI [−0.00352, 0.03305]; inconclusive at the preregistered 99% criterion, not evidence of absence.
- An H4 state-only CV script ran (mean held-out macro change R² 0.0980, close to the given VAR benchmark), but its test record was rejected by the harness. Do not cite H4 as tested. Re-record with exact script output if revisiting.
- Built an autonomous regularized linear first-difference model and ranked all 49 pairs; submitted without running `check` due episode step limit. Validation R² was 0.0971, exactly the VAR(1) reference: no predictive gain demonstrated.
- Next: reserve calls for `check` and submission; do less exploratory work, build files early. Test state-only model family on drive-level holdout before finalizing. For graph hypotheses use cluster-robust tests / appropriate controls; observational edges remain tentative. Consider test of speed→current and accessory loads→current, but distinguish demand/load association from directionality. Fit the stateless model with grouped CV; avoid using lag-difference predictors the submitted interface cannot access.
```
