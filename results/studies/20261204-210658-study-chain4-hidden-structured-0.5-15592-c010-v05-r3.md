# Study: chain4-hidden · `20261204-210658-study-chain4-hidden-structured-0.5-15592-c010-v05-r3`

Experiment E014 · harness agent-study 0.5.0 · model `gpt-6-luna` · 2 episodes · $0.0457 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.500 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | -2.854 | -2.409 | 0.500 | – | The observable dynamics have strong conditional cubic derivative associations u2→u1, u1→u2, and u2→u3 (supported by HAC joint tests); other directions remain unconfirmed. The submitted cubic polynomial one-step change mo |
| 2 (chosen) | 2 | 0.020 | 0.011 | 0.500 | – | Observed dynamics have modest but repeatable one-step predictability from current states. Conditional cubic derivative tests support candidate direct effects u2→u1 (H1), u1→u2 (H2), u2→u3 (H4), and u3→u2 (H6); each remai |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (5 supported, 2 inconclusive), 7 tests, 1 decisions; 1965 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 samples and validation 2 of 2500; all variables complete, dimensionless, dt=0.1. Train ranges u1 .756–2.864, u2 .001–2.118, u3 .001–1.027; validation ranges u1 .635–2.801, u2 .001–1.792, u3 .001–1.050. Lag-1 autocorrelations are .9931,.9932,.9834; lagged cr | inconclusive |
| H1 | 1 | hypothesis | u2 directly drives u1: conditional on u1 and u3, the instantaneous rate of change of u1 depends on u2. · predicts: A cubic polynomial derivative model including u2-dependent terms significantly improves over a model using only u1,u3; the HAC-robust joint Wald test for the u2 block gives p<0.01. | inconclusive |
| T1 | 1 | test | tests H1 with `edge_test.py`: HAC lag-20 joint Wald=28.9669103541, p=0.00126150643089, 10 terms, n=7497 | supported |
| H2 | 1 | hypothesis | u1 directly drives u2 conditional on u2 and u3. · predicts: The cubic polynomial model for d(u2)/dt has significant u1-containing terms under the pre-registered HAC joint test (p<0.01). | inconclusive |
| T2 | 1 | test | tests H2 with `edge_u1_u2.py`: HAC lag-20 joint Wald=72.3185824388, p=1.57844804405e-11, 10 terms, n=7497 | supported |
| H3 | 1 | hypothesis | u1 directly drives u3 conditional on u2 and u3's own state. · predicts: The cubic polynomial model for d(u3)/dt has significant u1-containing terms under the pre-registered HAC joint test (p<0.01). | inconclusive |
| T3 | 1 | test | tests H3 with `edge_u1_u3.py`: HAC lag-20 joint Wald=11.2149891656, p=0.341015597529, 10 terms, n=7497 | inconclusive |
| H4 | 1 | hypothesis | u2 directly drives u3 conditional on u1 and u3's own state. · predicts: The cubic polynomial model for d(u3)/dt has significant u2-containing terms under the pre-registered HAC joint test (p<0.01). | inconclusive |
| T4 | 1 | test | tests H4 with `edge_u2_u3.py`: HAC lag-20 joint Wald=46.2296647035, p=1.30315524010e-06, 10 terms, n=7497 | supported |
| H5 | 1 | hypothesis | u3 directly drives u1 conditional on u1 and u2. · predicts: The cubic polynomial model for d(u1)/dt has significant u3-containing terms under the pre-registered HAC joint test (p<0.01). | inconclusive |
| T5 | 1 | test | tests H5 with `edge_u3_u1.py`: HAC lag-20 joint Wald=9.16223842240, p=0.516778995514, 10 terms, n=7497 | inconclusive |
| H6 | 2 | hypothesis | u3 directly drives u2 conditional on u1 and u2's own state. · predicts: In the midpoint cubic regression for du2/dt, the joint HAC lag-20 test of all u3-containing terms has p<0.01. | inconclusive |
| T6 | 2 | test | tests H6 with `edge_u3_u2.py`: HAC lag-20 joint Wald=33.1431458334, p=0.0002577003594433816, 10 terms, n=7497 | supported |
| H7 | 2 | hypothesis | A low-complexity linear state-to-change model predicts unseen recordings better than persistence. · predicts: Leave-one-recording-out pooled training will produce mean held-out one-step change R² above zero across the three training recordings. | inconclusive |
| T7 | 2 | test | tests H7 with `cv_linear.py`: Held-out recording R² values 0.0124430, 0.0172467, 0.0206802; mean_LOO_R2=0.0167899913 | supported |
| D1 | 2 | decision | Abandon the full cubic change model: episode 1 scored validation R²=-2.8545, while a simple linear current-state-to-change model had positive leave-one-recording-out R²≈0.0168 and validation exploration near 0.02. Fit a linear predictor for submission, keeping graph confidence separate from equation | inconclusive |

Sessions: [s01](20261204-210658-study-chain4-hidden-structured-0.5-15592-c010-v05-r3/s01.md) · [s02](20261204-210658-study-chain4-hidden-structured-0.5-15592-c010-v05-r3/s02.md)

## The agent's notes at the end

```
Episode 1 summary / agenda for episode 2

Data: train 3x2500, validation 2x2500, dt=.1, no missing values. u1/u2/u3 highly persistent (lag-1 AC .993/.993/.983). Lag correlations are trend-confounded. Recorded report is observe.py.

Tests: edge_test.py family fits cubic midpoint derivative polynomial with Newey-West lag 20; u2 terms in du1 p=.00126 (H1 supported), u1 terms in du2 p=1.58e-11 (H2 supported), u1 terms in du3 p=.341 (H3 inconclusive), u2 terms in du3 p=1.30e-6 (H4 supported), u3 terms in du1 p=.517 (H5 inconclusive). HAC only partly addresses dependence; associations are not proof of causal edges. u3→u2 was not tested. All details in lab.jsonl.

Submission 1 used degree-3 polynomial next-change regression with all terms. Validation change R2=-2.8545 (worse than persistence and VAR). We skipped check because of step budget. Clear failure: unstable/overfit extrapolation or polynomial fit under strong autocorrelation/noise; do not reuse this model as-is. Graph and equations submitted had too many unvalidated terms.

Episode 2 agenda: start with episode brief and notebook; recover exact files/result. Preserve the report and hypotheses, but test whether local derivatives can be estimated more robustly (smooth within recordings, avoid boundaries, assess multiple lags / held-out recordings). Examine trajectories and possibly underlying oscillatory/hidden-driver effects. Prefer regularized low-complexity model and recording-held-out validation, fit one-step changes directly; compare persistence/VAR. Use check early, then one submission. Test u3→u2 and improve evidence for absences rather than treating nonsignificant p as refutation. Avoid high-degree full polynomial coefficients unless validation supports them.

Episode 2 completion (submission #2): Added H6 for u3→u2; cubic midpoint derivative HAC lag-20 joint p=0.0002577, supported with hidden-confounding caveat. Added H7; pooled linear current-state→change model had leave-one-recording-out R² 0.0124, 0.0172, 0.0207 (mean 0.01679), modestly above persistence. Replaced previous unstable cubic model with linear VAR-style one-step predictor. `check` reported 1-step change R² 0.027, 10-step R² 0.128; a 3-SD push moved max 0.21 data ranges over 10 steps. Submission #2 scored validation R² 0.0198, matching the stated VAR(1) benchmark. Graph ranks H1/H2/H4/H6 edges highly; u1→u3 and u3→u1 remain low-confidence/inconclusive, not omissions. Linear equations are prediction-regularized and should not be mistaken for exact mechanism. No submissions remain.
```
