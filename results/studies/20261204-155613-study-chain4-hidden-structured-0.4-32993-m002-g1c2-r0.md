# Study: chain4-hidden · `20261204-155613-study-chain4-hidden-structured-0.4-32993-m002-g1c2-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0544 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.750 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.020 | 0.011 | 0.750 | – | The observed series support modest repeatable one-step predictability from current states. Leave-one-recording-out tests support u2→u1 and u3→u2 as conditional predictive effects; unobserved common drivers remain possibl |
| 2 | 2 | 0.020 | 0.011 | 0.625 | – | Conservative linear state-to-change dynamics provide modest cross-recording predictive information. Conditional leave-one-recording-out tests support u2→u1 (H1) and u3→u2 (H2); the full observed state linear predictor ge |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (4 supported, 1 refuted, 3 inconclusive), 8 tests, 3 decisions; 155 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 samples each; validation has 2 x 2500. All three variables are complete and positive, with observed ranges u1 0.756–2.864, u2 0.001–2.118, u3 0.001–1.027 in train; dimensionless at dt=0.1. All are strongly autocorrelated (lag-1 self-corr .983–.993); cross l | inconclusive |
| H1 | 1 | hypothesis | u2 directly drives the next-step change in u1, beyond the other observed state variables. · predicts: A model including current u2 and u3 plus u1 will lower out-of-recording squared prediction error for Δu1 compared with the same model omitting u2; the block-bootstrap 95% lower bound on normalized e | inconclusive |
| H2 | 1 | hypothesis | u3 directly drives the next-step change in u2, beyond u1 and u2. · predicts: A model including u1 and u3 will lower out-of-recording squared prediction error for Δu2 compared with the model omitting u3; the block-bootstrap 95% lower bound on normalized error reduction will exceed zero. | inconclusive |
| H3 | 1 | hypothesis | The current observed state has repeatable predictive information for one-step changes beyond persistence, and a linear state-to-change model generalizes across runs. · predicts: Leave-one-recording-out linear regression of each Δu on all three current variables will achieve pooled R² above 0.01 on h | inconclusive |
| T1 | 1 | test | tests H1 with `edge_test.py`: LO-recording Δu1 loss reduction=0.01389117 of target variance; block-bootstrap 90% interval [0.00845689, 0.01940479], lower bound=0.00845689, 72 blocks. | supported |
| T2 | 1 | test | tests H2 with `edge_test.py`: LO-recording Δu2 loss reduction=0.01353345 of target variance; block-bootstrap 90% interval [0.00920794, 0.01792956], lower bound=0.00920794, 72 blocks. | supported |
| T3 | 1 | test | tests H3 with `prediction_test.py`: Pooled leave-one-recording-out R²=0.01681261; per-variable R² [u1=0.02057200, u2=0.01952017, u3=0.00867799]. | supported |
| D1 | 1 | decision | Whole-recording tests support predictive links u2→u1 and u3→u2; the linear state-to-change model also modestly beats persistence out of recording. Because nonlinear state-polynomial models did not improve derivative fits in exploratory within-run checks, use a conservative linear drift model, retain | inconclusive |
| H4 | 2 | hypothesis | u1 directly predicts the next-step change in u2 beyond u2 and u3. · predicts: The leave-one-recording-out normalized Δu2 MSE reduction from including u1 will have a one-sided 95% block-bootstrap lower bound above zero. | inconclusive |
| H5 | 2 | hypothesis | u1 directly predicts the next-step change in u3 beyond u1 and u2. · predicts: The leave-one-recording-out normalized Δu3 MSE reduction from including u1 will have a one-sided 95% block-bootstrap lower bound above zero. | inconclusive |
| H6 | 2 | hypothesis | u2 directly predicts the next-step change in u3 beyond u1 and u3. · predicts: The leave-one-recording-out normalized Δu3 MSE reduction from including u2 will have a one-sided 95% block-bootstrap lower bound above zero. | inconclusive |
| H7 | 2 | hypothesis | u3 directly predicts the next-step change in u1 beyond u1 and u2. · predicts: The leave-one-recording-out normalized Δu1 MSE reduction from including u3 will have a one-sided 95% block-bootstrap lower bound above zero. | inconclusive |
| T4 | 2 | test | tests H4 with `screen_remaining.py`: u1→u2 point normalized reduction=0.002203825; one-sided 95% block-bootstrap lower bound=0.000175993, upper 95%=0.004296484, 72 blocks. | supported |
| T5 | 2 | test | tests H5 with `screen_remaining.py`: u1→u3 point normalized reduction=-0.000091987; one-sided 95% block-bootstrap lower bound=-0.000386316, upper 95%=0.000201424, 72 blocks. | inconclusive |
| T6 | 2 | test | tests H6 with `screen_remaining.py`: u2→u3 point normalized reduction=0.000435272; one-sided 95% block-bootstrap lower bound=-0.001184513, upper 95%=0.002022554, 72 blocks. | inconclusive |
| T7 | 2 | test | tests H7 with `screen_remaining.py`: u3→u1 point normalized reduction=0.000312499; one-sided 95% block-bootstrap lower bound=-0.001608722, upper 95%=0.002160968, 72 blocks. | inconclusive |
| D2 | 2 | decision | Screened the four unaddressed ordered pairs with leave-one-recording-out conditional linear loss reductions and block-bootstrap intervals. Only u1→u2 has a positive lower bound (small effect); the other three remain unresolved, not absent. I will preserve a conservative full linear drift as initial  | inconclusive |
| H8 | 2 | hypothesis | A regularized quadratic state-to-change model predicts one-step changes better across independent recordings than the pooled linear drift model. · predicts: Leave-one-recording-out pooled Δ-state R² for standardized quadratic features with fixed ridge penalty 0.01 will exceed the linear-model R² by  | inconclusive |
| T8 | 2 | test | tests H8 with `nonlinear_cv.py`: LO-recording pooled R² linear=0.016817644; quadratic ridge=0.015623501; difference=-0.001194144. | refuted |
| D3 | 2 | decision | The initial training-only check found no failed rollout, push-response stability, or graph-coverage consequence (10-step change R²=0.128; 3-SD push moved at most 0.21 data range; all six ordered pairs listed). The targeted model-selection test found no justification for a quadratic revision, so I re | inconclusive |

Sessions: [s01](20261204-155613-study-chain4-hidden-structured-0.4-32993-m002-g1c2-r0/s01.md) · [s02](20261204-155613-study-chain4-hidden-structured-0.4-32993-m002-g1c2-r0/s02.md)

## The agent's notes at the end

```
int train recordings and two 2500-point validation recordings, dt=0.1, no missing values, all three dimensionless variables positive. Lag-1 self-correlations are about 0.983–0.993, so naive random row splits would leak temporal structure.
- `report.py` captured lengths, ranges, missingness, autocorrelation, and cross-lag correlations.
- `edge_test.py` used leave-one-recording-out nested OLS on one-step changes and 100-sample block bootstrap. H1 u2→u1 supported: normalized heldout MSE reduction 0.01389, 90% bootstrap interval [0.00846,0.01940]. H2 u3→u2 supported: reduction 0.01353, interval [0.00921,0.01793]. These establish conditional predictive dependence beyond measured contemporaneous states, but hidden common causes/latent state remain plausible.
- H3 linear state-to-change model had pooled leave-one-recording-out R² 0.01681 (per variable 0.02057, 0.01952, 0.00868), just above its pre-registered 0.01 criterion. `explore.py` polynomial derivative fits were poor/unstable; retained linear equations.
- Submitted graph ranks u2→u1 and u3→u2 highest, retains all other pairs at low confidence because their absences were not tested. Submitted linear derivative equations were pooled OLS. Validation one-step R² = 0.0198, essentially equal to stated VAR(1) reference, indicating no gain over a linear VAR baseline. No `check` was run due the episode step budget.
- Next episode: begin from this evidence, not from scratch. If possible, spend steps on `check` before submit; evaluate whether any principled alternate model improves held-out changes without overfitting. Treat graph directness as provisional and do not convert untested pairs to absent.

## Episode 2 findings

- Continued from the episode-1 notebook; did not repeat O1.
- Conditional leave-one-recording-out/block-bootstrap screening of the four previously unaddressed distinct pairs: u1→u2 normalized loss reduction 0.00220, one-sided 95% lower bound 0.000176 (supported as a small predictive association); u1→u3 reduction -0.000092 (CI crosses zero); u2→u3 +0.000435 (CI crosses zero); u3→u1 +0.000312 (CI crosses zero). The latter three remain inconclusive, not absent. All tests condition on other observed variables but cannot eliminate latent drivers.
- A fixed standardized quadratic ridge model performed slightly worse than linear in LO-recording CV (R² .01562 vs .01682; difference -.00119), so kept the linear model. Training `check` passed: 10-step rollout-change R² .128; push tests moved ≤.21 data range at 3 SD; all six ordered pairs listed. Rechecked after graph rank update with same result.
- Updated graph scores to rank u2→u1 and u3→u2 strongest, u1→u2 next; unresolved edges remain lower-ranked and included (no absence claims).
- Submission #2 validation one-step R² .0198, equal to VAR(1) reference .0198. Model is stable and modestly predictive but does not outperform the stated simple baseline; graph directness remains provisional given only three training runs and potential latent dynamics.
```
