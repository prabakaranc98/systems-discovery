# Study: chain4-hidden · `20261204-154857-study-chain4-hidden-structured-0.4-775-m002-m001-g2c2-sel-r0`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0600 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.688 | – | 0.012 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.020 | 0.012 | 0.688 | – | Observed variables appear to have conditional one-step associations in several directions. The working graph includes all six directed pairs because the two weak, nonsignificant directions (u1->u3 and u3->u1) were not te |
| 2 | 2 | 0.020 | 0.012 | 0.688 | – | The system's observed conditional state dynamics are represented provisionally by the submitted cubic raw-state derivative equations. The graph ranks the supported conditional predictive drivers u2->u1, u3->u2, u1->u2, a |
| 3 | 2 | 0.020 | 0.012 | 0.750 | – | Final account: the runnable cubic raw-state derivative model is a modest predictive approximation, not a uniquely identified mechanistic law. The highest-ranked conditional predictive edges are u3->u2, u2->u1, u1->u2, an |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (4 supported, 3 refuted), 7 tests, 3 decisions; 158 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 rows each; validation has 2 of 2500. u1/u2/u3 are dimensionless, all positive, no missing values. Train ranges are u1 0.756–2.864, u2 0.001–2.118, u3 0.001–1.027; validation ranges are 0.635–2.801, 0.001–1.792, 0.001–1.050. One-step autocorrelations are hig | inconclusive |
| H1 | 1 | hypothesis | u1 directly drives u2, beyond u2's own state and u3. · predicts: The full polynomial model's u2-change coefficients on features involving u1 are jointly nonzero after accounting for serial dependence. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: HAC Wald chi-square=26.1573 (5 df), p=8.31798e-05; standardized u1-associated coefficients=[0.1811,-0.3532,0.1718,-0.0636,0.0177]. | supported |
| H2 | 1 | hypothesis | u2 directly drives u1 and u3 directly drives u2, conditional on the other observed states. · predicts: The blocks of polynomial terms involving u2 for u1-change prediction and u3 for u2-change prediction are jointly significant under an autocorrelation-robust test. | inconclusive |
| T2 | 1 | test | tests H2 with `screen_edges.py`: u2->u1: Wald chi-square=84.0587 (5 df), p=1.18571e-16; u3->u2: Wald chi-square=126.1039 (5 df), p=1.59618e-25; family statistic=max p=1.18571e-16. | supported |
| H3 | 1 | hypothesis | u2 directly drives u3, conditional on u1 and u3's own state. · predicts: The u2-associated terms jointly predict u3's one-step change beyond u1 and u3 terms. | inconclusive |
| T3 | 1 | test | tests H3 with `screen_edges.py`: u2->u3: HAC Wald chi-square=15.9156 (5 df), p=0.00708926. | supported |
| D1 | 1 | decision | Use a pooled cubic polynomial equation for each observed derivative, with linear, quadratic, cubic univariate and pairwise interaction terms. Leave-one-recording-out training tests favored this compact polynomial basis over adding sin(variable differences) (mean one-step change R² 0.0135 vs 0.0111). | inconclusive |
| H4 | 2 | hypothesis | u1 directly drives u3 conditional on u2 and u3's own state under the cubic state-derivative screen. · predicts: The HAC joint test for five u1-associated terms in the u3 derivative has p<0.005, using Bonferroni control for the two previously untested ordered pairs. | inconclusive |
| H5 | 2 | hypothesis | u3 directly drives u1 conditional on u2 and u1's own state under the cubic state-derivative screen. · predicts: The HAC joint test for five u3-associated terms in the u1 derivative has p<0.005, using Bonferroni control for the two previously untested ordered pairs. | inconclusive |
| T4 | 2 | test | tests H4 with `screen_edges.py`: u1->u3 HAC chi-square=9.301207 (5 df), p=0.09763651121. | refuted |
| T5 | 2 | test | tests H5 with `screen_edges.py`: u3->u1 HAC chi-square=6.831820 (5 df), p=0.233451549. | refuted |
| H6 | 2 | hypothesis | A cubic derivative model built from log(u1), log(u2), and log(u3) states predicts one-step changes on unseen recordings better than the existing raw-state cubic model. · predicts: Leave-one-recording-out mean change R² for the log-state cubic basis exceeds the already measured raw-cubic benchmark 0. | inconclusive |
| T6 | 2 | test | tests H6 with `test_logbasis.py`: target_R2 [0.01761779, 0.01513897, 0.01881098], mean_R2 0.01718924807825765. | supported |
| H7 | 2 | hypothesis | A degree-5 univariate raw-state polynomial with pairwise quadratic interactions yields better whole-recording held-out prediction than the degree-3 polynomial benchmark. · predicts: Mean leave-one-recording-out change R² across all targets exceeds 0.013512. | inconclusive |
| T7 | 2 | test | tests H7 with `test_poly5.py`: fold_target_R2 [[0.00982169, -0.00314603, 0.01309906], [0.01272752, 0.01569864, 0.01530744], [0.01626199, 0.02570667, -0.03401698]], mean_R2 0.007939999623000812. | refuted |
| D2 | 2 | decision | The two previously unaddressed directions did not meet the preregistered cubic-screen existence criterion, but this is not evidence of absence. The log-state cubic basis improved leave-one-recording-out prediction under the stated metric while a degree-5 raw-state polynomial degraded it. Keep the pr | inconclusive |
| D3 | 2 | decision | The second-episode submission produced validation one-step R² 0.0197, essentially the VAR(1) reference 0.0198 and unchanged from the earlier cubic submission. Do not chase validation by refitting on it or use an equation basis unsupported by the required syntax. Keep the model, equations and graph c | inconclusive |

Sessions: [s01](20261204-154857-study-chain4-hidden-structured-0.4-775-m002-m001-g2c2-sel-r0/s01.md) · [s02](20261204-154857-study-chain4-hidden-structured-0.4-775-m002-m001-g2c2-sel-r0/s02.md)

## The agent's notes at the end

```
## Episode 2 update — three positive dimensionless quantities

- Continued from Episode 1; existing report O1 was not redone. Reused cubic derivative HAC screen (recording intercepts, Newey-West lag 50).
- Added H4/H5 for the two unaddressed directions using Bonferroni p<0.005 per direction. u1->u3 p=0.09764 and u3->u1 p=0.23345 did not meet existence thresholds; this is not evidence of absence. Graph retains both with low scores.
- Log-state cubic OLS produced mean leave-one-recording-out change R² 0.01719 under its specified pooled metric versus cited raw cubic prior benchmark 0.013512. Caution: aggregation differs from earlier CV result, only 3 folds, and the equation grammar does not support log terms; did not replace equations with an unrepresentable basis. Degree-5 raw polynomial CV was worse (0.00794).
- Kept the train-fitted cubic raw-state equations and model, because they are runnable and equation/model consistent. Training check: one-step change R² 0.032; 10-step 0.132; 3SD push movement 0.64 data range; all six graph directions included. Submission #2 yielded validation R² 0.0197, essentially the VAR(1) baseline (0.0198) and unchanged from submission #1.
- Supported edge evidence remains conditional predictive association only: u2->u1, u3->u2, u1->u2 and u2->u3. u1->u3 and u3->u1 are low-ranked, not ruled out. Latent confounding and measurement noise remain important caveats.

## Handoff / next experiments

If another analysis episode were available, first replicate key HAC edge tests with recording-wise estimates or block bootstrap; the present edge claims rest on one pooled cubic screen and only three runs. For functional form, compare log-state and raw-state models under one identical, predeclared cross-validation aggregation (and measure variability across held-out recordings); test splines or a small physically motivated basis without overfitting. Investigate whether measurement noise or omitted state/memory explains the very low one-step predictive score. Avoid tuning against validation data. Keep graph uncertainty explicit and equations/model consistent.
```
