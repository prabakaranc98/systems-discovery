# Study: common-cause · `20261204-154842-study-common-cause-structured-0.4-773-m002-m001-g2c2-sel-r2`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0613 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.013 | 0.013 | 1.000 | – | The evidence supports at least one cross-variable predictive effect, with u2->u3 the strongest but still provisional candidate: the prior familywise screen supported H2, while an independent validation check of this spec |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (2 supported, 2 refuted, 1 inconclusive), 5 tests, 3 decisions; 282 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 rows and validation 2×2500; dt=0.1 throughout, dimensionless, no missing values. Train ranges u1[-2.992,2.498], u2[-2.500,3.625], u3[-1.061,1.277]; validation ranges u1[-2.662,3.589], u2[-2.151,3.568], u3[-1.411,1.208]. ACFs per series are high (u1/u2 about | inconclusive |
| H1 | 1 | hypothesis | u1 and u2 jointly have a nonzero direct effect on the instantaneous change in u3, beyond u3's own state. · predicts: The observed joint held-out-recording improvement from adding u1 and u2 to a cubic u3-change model is unusually large under circular shifts that break their alignment with u3; randomi | inconclusive |
| T1 | 1 | test | tests H1 with `test_joint.py`: Observed relative held-out gain = -0.002036; circular-shift null mean = -0.004664, 95th percentile = -0.001013; 46/199 shifted cases at least as large; Monte Carlo p = 0.235. | refuted |
| D1 | 1 | decision | The first nonlinear joint screen found no cross-recording predictive gain from adding u1 and u2 to u3's own state; inclusion worsened prediction slightly. I will not turn that association into a graph edge. Next I will screen all six directed pairs with a conditional quadratic model and a circular-s | inconclusive |
| H2 | 1 | hypothesis | At least one of the six observed directed cross-variable links has a nonzero conditional effect on its target's instantaneous change. · predicts: For at least one directed pair, quadratic models that include the source have held-out-recording gain unlikely under circularly shifted sources; the famil | inconclusive |
| T2 | 1 | test | tests H2 with `screen_edges.py`: relative_gain {'u1->u2': 0.0004169, 'u1->u3': 0.0001998, 'u2->u1': -0.000494, 'u2->u3': 0.0009041, 'u3->u1': -0.0007367, 'u3->u2': -0.000462}; p_values {'u1->u2': 0.016, 'u1->u3': 0.008, 'u2->u1': 0.333, 'u2->u3': 0.001, 'u3->u1': 0.498, 'u3->u2': 0.343}; minimum_p 0 | supported |
| D2 | 1 | decision | The quadratic screen ranks u2->u3 first, but its held-out gain is only 0.09% of the u3 residual sum of squares and the joint cubic screen did not support adding both other variables to u3. For dynamics prediction, training cross-validation favors a parsimonious linear one-step change model (R² about | inconclusive |
| H3 | 2 | hypothesis | The previously identified candidate u2 -> u3 has a reproducible conditional predictive contribution to u3's one-step change in independent validation recordings, beyond u1, u3, and an intercept. · predicts: A linear change model fitted only on training recordings will have lower validation SSE for u | inconclusive |
| T3 | 2 | test | tests H3 with `confirm_u2u3.py`: observed_relative_gain -6.614717362317657e-05; null_95pct -0.0008957907347760778; p_value 0.001 | inconclusive |
| H4 | 2 | hypothesis | A quadratic midpoint-state model predicts one-step changes on unseen recordings better than the current linear model, averaging equally over u1, u2, and u3. · predicts: When fitted on all training recordings, the degree-2 polynomial change model will have higher mean validation R² than the linear mo | inconclusive |
| T4 | 2 | test | tests H4 with `compare_poly.py`: degree 1 per_target_R2 [0.0016276622481395941, 0.0026130102258580257, -7.868184837223069e-06], mean_R2 0.0014109347630534657; degree 2 per_target_R2 [-0.002391019433882313, 0.0009258137897705243, -0.0007777470118282004], mean_R2 -0.0007476508853133298; mean_differenc | refuted |
| H5 | 2 | hypothesis | Fitting the linear change equation on the observed state at time t, rather than the midpoint of t and t+1, improves one-step change prediction from the state available at prediction time. · predicts: The endpoint-state linear model trained on all training runs will have higher average per-variable v | inconclusive |
| T5 | 2 | test | tests H5 with `endpoint_compare.py`: endpoint per_target_R2 [0.00210051084013263, 0.014380776317941324, 0.020960720281958833], mean_R2 0.012480669146677595; midpoint per_target_R2 [-0.004492783111715859, 0.00626544139469376, 0.0016199827566188985], mean_R2 0.0011308803465322665; difference 0.0113497 | supported |
| D3 | 2 | decision | The earlier midpoint-fit equation used the wrong input convention for forward forecasting. On independent validation recordings, the linear regression fitted to x[t] obtains mean change R² 0.01248, versus 0.00113 when midpoint-fit coefficients are applied to x[t]. Degree-2 terms reduce validation sc | inconclusive |

Sessions: [s01](20261204-154842-study-common-cause-structured-0.4-773-m002-m001-g2c2-sel-r2/s01.md) · [s02](20261204-154842-study-common-cause-structured-0.4-773-m002-m001-g2c2-sel-r2/s02.md)

## The agent's notes at the end

```
.1, no missing values. All observed variables are highly autocorrelated; cross-correlations are not by themselves evidence of direct causation.
- H1 (joint u1,u2 -> u3 cubic conditional model): refuted. Leave-one-recording-out gain was negative (-0.00204); circular-shift p=.235.
- H2 (any cross-link): supported by familywise circular-shift screen. The leading candidate is u2 -> u3 (quadratic conditional model relative held-out gain=.000904, randomization p=.001; Bonferroni cutoff=.001667). This is a very small gain and hidden common causes remain a serious alternative. The other candidate directions were not supported by that screen, but absence is not established.
- Linear one-step delta model has leave-one-recording-out R² around .012; degree 2-4 did worse. Submitted dynamics are therefore a parsimonious provisional linear model. Equation coefficients are fitted delta coefficients scaled by 10 for the derivative representation.

## Next episode
- Revisit u2 -> u3 with a stronger independent/run-robust test; check whether lagged source state predicts target changes after controlling all observed states and within-run autocorrelation. Avoid overclaiming direct causation because hidden variables can confound.
- Compare linear and carefully regularized nonlinear models on grouped/temporal validation, not random row splits. Inspect multi-step stability and use `check` before submission. If adding nonlinearity, require a repeatable out-of-run gain and avoid fitting high-degree polynomials to noisy differences.
- Read playbook.md Strategy; there was no playbook file at episode start.

## Episode 2 findings
- Confirmatory endpoint test H3 for u2->u3 was inconclusive: on validation, full-minus-reduced relative SSE gain was -6.61e-5 (the full model did worse); its circular-shift p=.001 reflected being less poor than shifted-source fits, not an actual gain. Treat H2's edge as weak/provisional, with hidden confounding unresolved.
- H4: degree-2 polynomial change equations performed worse than linear on validation (mean R² difference -0.00216). H5: endpoint-state linear fitting substantially outperformed applying midpoint-fit coefficients to observed x[t] (mean R² 0.01248 vs 0.00113).
- Submitted linear endpoint-fit equations, all six graph pairs ranked (u2->u3 highest), and stability check passed. Validation one-step R²=0.0125, matching the reported VAR(1) reference.

## Next steps
- Treat graph claims as conditional prediction, not direct causality. Seek another independent replication or a model/test that controls latent shared dynamics before promoting u2->u3.
- If a further episode is available, audit how the harness defines the change objective and forecast input, keep the endpoint-state linear fallback, and only add terms if whole-recording holdouts show gains.
- Circular-shift significance should be reported alongside observed gain versus the reduced predictor; if directionality fails, call the edge inconclusive even when the shift p-value is small.
```
