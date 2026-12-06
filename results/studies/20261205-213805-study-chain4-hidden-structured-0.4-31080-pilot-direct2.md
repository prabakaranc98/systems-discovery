# Study: chain4-hidden · `20261205-213805-study-chain4-hidden-structured-0.4-31080-pilot-direct2`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0574 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.625 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.020 | 0.011 | 0.625 | – | The observed state has modest but repeatable short-horizon predictive structure captured by a linear change model. Blocked CV supports an incremental predictive link u1(t)→Δu2 (H3), and supports the linear one-step model |
| 2 | 2 | 0.020 | 0.011 | 0.438 | – | The observed data support predictive dependence of u1(t) for Δu2, but no observational test here identifies direct causation against hidden common causes. A pooled linear autonomous increment model is the best compact ca |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (3 supported, 5 refuted), 8 tests, 1 decisions; 149 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 rows and validation 2 recordings of 2500 rows; dt=0.1. Variables dimensionless, all positive. No missing values. Train ranges: u1 0.756–2.864 (mean 1.749, sd .368); u2 .001–2.118 (mean .914, sd .337); u3 .001–1.027 (mean .287, sd .204). Within-run lag-1 aut | inconclusive |
| H1 | 1 | hypothesis | Predictive claim (not a direct-edge claim): the current u3 value adds useful one-step prediction of the u1 change beyond the full previous observed state and current u1,u2. · predicts: On blocked cross-validation across the three training recordings, adding u3(t) to a linear model of Δu1 using all v | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: restricted_sse=13.112389986514112; full_sse=13.126239365194714; heldout_delta_R2=-0.0009858647304248145 (less than zero, and not above 0.002). | refuted |
| H2 | 1 | hypothesis | Predictive claim only: u2(t) improves prediction of the next u1 change beyond all variables at t−1 and u1(t),u3(t). · predicts: Blocked held-out ΔR² for adding current u2 exceeds 0.002. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: restricted_sse=13.133352903319773; full_sse=13.126239365194714; heldout_delta_R2=0.0005063755210803177 (not above 0.002). | refuted |
| H3 | 1 | hypothesis | Predictive claim only: u1(t) improves prediction of the next u2 change beyond all variables at t−1 and u2(t),u3(t). · predicts: Blocked held-out ΔR² for adding current u1 exceeds 0.002. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: restricted_sse=11.391102748128652; full_sse=11.329698008111482; heldout_delta_R2=0.005294148204502898 (>0.002). | supported |
| H4 | 1 | hypothesis | A shared linear autonomous state model using current u1,u2,u3 predicts one-step changes better than persistence on new temporal blocks of the training recordings. · predicts: The blocked 10-fold out-of-block average per-variable R² for Δu from current state exceeds 0.01. | inconclusive |
| T4 | 1 | test | tests H4 with `test_h4.py`: per_variable_R2=[0.02068225688871661, 0.019869697186015722, 0.00855832395627587]; mean_R2=0.016370092677002734 (>0.01). | supported |
| H5 | 2 | hypothesis | A compact quadratic state-dependent increment model predicts one-step changes better than the linear state model on held-out temporal blocks. · predicts: The blocked out-of-fold mean per-variable R² gain over the linear current-state model exceeds 0.003. · refines H4 | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: delta_r2_by_target=[-0.0013473098755326836, 0.0005536005873095623, 0.003762612030772688]; mean_delta_r2=0.0009896342475165223 (<0.003). | refuted |
| H6 | 2 | hypothesis | Predictive claim only: current u2 improves one-step prediction of Δu3 beyond previous state and current u1,u3. · predicts: Blocked out-of-fold incremental R² from adding current u2 exceeds 0.002. | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: restricted_sse=10.258498751488792, full_sse=10.260293700345635, heldout_delta_R2=-0.0001735129286734981 (<0.002). | refuted |
| H7 | 2 | hypothesis | Predictive claim only: current u1 adds one-step prediction of Δu3 beyond the full previous state and current u2,u3. · predicts: Blocked out-of-fold incremental R² from adding current u1 exceeds 0.002. | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: restricted_sse=10.259141468202465, full_sse=10.260293700345635, heldout_delta_R2=-0.00011138321457518131 (<0.002). | refuted |
| H8 | 2 | hypothesis | Predictive claim only: u1 current state improves prediction of Δu2 in a recording not used to fit, controlling the other current states. · predicts: Leave-one-recording-out ΔR² for adding u1 exceeds 0.002. · refines H3 | inconclusive |
| T8 | 2 | test | tests H8 with `test_h8.py`: restricted_sse=11.397969680393775, full_sse=11.37323096211659, delta_R2=0.0021327109661988366 (>0.002). | supported |
| D1 | 2 | decision | Retain the globally pooled linear increment equations: the training-only check indicates stable rollouts and modest improvement, and the quadratic blocked-CV refinement failed its pre-registered gain threshold. Revise edge scores to rank only u1→u2 as robustly predictive (replicated by leave-one-run | inconclusive |

Sessions: [s01](20261205-213805-study-chain4-hidden-structured-0.4-31080-pilot-direct2/s01.md) · [s02](20261205-213805-study-chain4-hidden-structured-0.4-31080-pilot-direct2/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

The data/report from episode 1 is retained: 3 training and 2 validation runs, 2500 points each, dt=0.1, no missing values, positive dimensionless states, very high lag-1 autocorrelation. Never cross run boundaries for lags.

## Tests and results
- Prior H1/H2: adding current u3/u2 respectively to conditional Δu1 prediction did not meet the prespecified blocked-CV improvement threshold (H1 -0.000986, H2 0.000506, threshold 0.002). This is not evidence of no direct effect.
- Prior H3: current u1 added predictive information for Δu2, held-out blocked ΔR² 0.00529. Predictive only; latent confounding remains.
- Prior H4: pooled linear current-state increment model passed blocked prediction test, average per-variable R² 0.01637.
- H5: quadratic state terms did not pass mean blocked-CV gain >0.003; observed gain 0.000990 (u1 -0.00135, u2 0.000554, u3 0.00376).
- H6: current u2 adding conditional prediction of Δu3 had held-out ΔR² -0.000174, below 0.002.
- H7: current u1 adding conditional prediction of Δu3 had held-out ΔR² -0.000111, below 0.002.
- H8: independent leave-one-recording-out replication of u1's predictive contribution to Δu2 narrowly passed, ΔR² 0.002133 > 0.002. The gain is small and only three training runs exist.

## Model and outcome
Kept the globally pooled linear increment/VAR model (equations.json and model.py). Training-only check: 1-step mean change R² 0.027, 10-step rollout change R² 0.128, stable under 1 and 3 SD pushes (largest move 0.15 and 0.21 data range), 12 equation terms. Submission #2 scored validation one-step R² 0.0198, equal to the VAR(1) reference and episode 1 submission. The quadratic model was not justified by the blocked-CV results. Graph scores rank u1→u2 highest; all other pair scores are tentative rather than tested absences. No direct causal direction can be identified from these passive time-series tests in the presence of possible unobserved causes.

Next steps if revisiting: test robustness of u1→u2 contribution across additional independent recordings / alternate nonlinear and derivative formulations; investigate hidden common drivers and measurement noise; do not convert predictive links into direct edges without an identification strategy. Consider regularized/continuous-time candidates only with grouped/blocked validation and retain stability checks.
```
