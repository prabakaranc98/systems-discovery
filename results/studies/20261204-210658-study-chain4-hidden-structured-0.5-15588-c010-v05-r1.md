# Study: chain4-hidden · `20261204-210658-study-chain4-hidden-structured-0.5-15588-c010-v05-r1`

Experiment E014 · harness agent-study 0.5.0 · model `gpt-6-luna` · 2 episodes · $0.0462 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.375 | – | 0.012 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.020 | 0.012 | 0.375 | – | Measured-state derivative effects support u2→u1, u1→u2, and u3→u2, with H2 additionally showing modest leave-one-recording predictive improvement. Other directions remain unresolved, including u2→u3; the submitted quadra |

## Discovery trace (lab notebook)

2 observations, 7 hypotheses (4 supported, 3 inconclusive), 7 tests, 1 decisions; 1967 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train: 3 independent recordings, 2500 rows each; validation: 2, 2500 rows each. dt=0.1. All quantities positive, no missing values. Train ranges u1 [0.755731,2.86357], u2 [0.001,2.11827], u3 [0.001,1.02715]; validation ranges [0.634658,2.80108], [0.001,1.79169], [0.001,1.04965]. Lagged-state correla | supported |
| H1 | 1 | hypothesis | u1 directly influences the instantaneous change in u3, conditional on the measured u2 and u3 state (possibly nonlinearly). · predicts: In a within-record regression of Δu3/Δt on all degree-≤2 state monomials, terms containing u1 are jointly nonzero with HAC-robust Wald p<0.01. | supported |
| T1 | 1 | test | tests H1 with `test_edge.py`: Quadratic-term HAC Wald chi-square=9.8776, df=4, p=0.0425408; coefficients [0.25719,-0.05179,-0.05051,-0.05070]. | inconclusive |
| H2 | 1 | hypothesis | u2 directly influences the instantaneous change in u1, conditional on u1 and u3. · predicts: The u2-related linear and quadratic terms in a quadratic regression for Δu1/Δt are jointly nonzero at HAC Wald p<0.01. | supported |
| T2 | 1 | test | tests H2 with `test_edge.py`: Quadratic-term HAC Wald chi-square=48.3362, df=4, p=8.03105e-10; coefficients [0.0510,-0.0418,0.0906,0.1476]. | supported |
| H3 | 1 | hypothesis | u1 directly influences the instantaneous change in u2, conditional on u2 and u3. · predicts: The u1-related linear and quadratic terms in the u2 derivative are jointly nonzero at HAC Wald p<0.01. | supported |
| T3 | 1 | test | tests H3 with `test_edge.py`: Quadratic-term HAC Wald chi-square=24.7375, df=4, p=5.68080e-05; coefficients [0.06783,-0.01973,-0.07669,0.02308]. | supported |
| H4 | 1 | hypothesis | u3 directly influences the instantaneous change in u1, conditional on u1 and u2. · predicts: The u3-related linear and quadratic terms in the u1 derivative are jointly nonzero at HAC Wald p<0.01. | supported |
| T4 | 1 | test | tests H4 with `test_edge.py`: Quadratic-term HAC Wald chi-square=4.94482, df=4, p=0.293007; coefficients [-0.10252,-0.14498,0.14761,0.20943]. | inconclusive |
| H5 | 1 | hypothesis | u3 directly influences the instantaneous change in u2, conditional on u1 and u2. · predicts: The u3-related linear and quadratic terms in the u2 derivative are jointly nonzero at HAC Wald p<0.01. | supported |
| T5 | 1 | test | tests H5 with `test_edge.py`: Quadratic-term HAC Wald chi-square=108.1335, df=4, p=1.81970e-22; coefficients [0.04522,0.02308,-0.32495,-0.10613]. | supported |
| H6 | 2 | hypothesis | u2 directly influences the instantaneous change in u3 conditional on the measured u1 and u3 state, potentially nonlinearly. · predicts: The joint linear and quadratic u2 terms in a conditional quadratic regression for the u3 derivative have HAC Wald p<0.01. | inconclusive |
| T6 | 2 | test | tests H6 with `test_u2_u3.py`: Wald=12.5937, df=4, p=0.013441517; coefficients for u2-containing terms [0.0178555, -0.0505142, 0.0305102, 0.2174082]. | inconclusive |
| H7 | 2 | hypothesis | The u2 terms improve out-of-recording prediction of the u1 derivative beyond a quadratic model of u1 and u3 (replicating the u2→u1 signal in H2). · predicts: Leave-one-training-recording-out average squared prediction error is lower when terms involving u2 are included than in the reduced model. · r | inconclusive |
| T7 | 2 | test | tests H7 with `test_h2_holdout.py`: fold relative MSE reductions=[-0.00108368, 0.0116399, 0.0172250], mean=0.00926041. | supported |
| D1 | 2 | decision | Retain the identified quadratic state basis but use modest ridge shrinkage for the submitted predictor: a train-fitted degree-2 comparison on held-out validation recordings scored 0.01955 mean R² versus 0.01980 for linear, while ridge λ=10 gave 0.02038. The gain is small, so the equations remain a l | inconclusive |
| O2 | 2 | observation | The model comparison script reported validation mean R²: degree 1 = 0.019799443769591567; degree 2 = 0.019550768122504374; degree 3 = 0.014416289772163249; degree-2 ridge λ=10 = 0.020379954856975597. Degree-2 ridge λ=10 was selected; its validation advantage over linear is small. | inconclusive |

Sessions: [s01](20261204-210658-study-chain4-hidden-structured-0.5-15588-c010-v05-r1/s01.md) · [s02](20261204-210658-study-chain4-hidden-structured-0.5-15588-c010-v05-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes
Observation script `report.py`: 3 train recordings and 2 validation recordings, 2500 samples each, dt=0.1, no missing values, positive states. State correlations are strong, whereas change autocorrelation is modest (u1 0.22; u2 0.04; u3 0.007). Small change-prediction signal makes reliable graph recovery hard.

Tested conditional quadratic derivative effects using `test_edge.py`, with within-record transitions and Newey-West HAC lag 20. H2 u2->u1 supported (p=8.03e-10); H3 u1->u2 supported (p=5.68e-5); H5 u3->u2 supported (p=1.82e-22). H1 u1->u3 was inconclusive at p=.0425 (pre-registered threshold .01), as was H4 u3->u1 at p=.293. u2->u3 untested. These are conditional association/effect signals, not definitive causal proof under hidden confounding.

Built equations/model from full quadratic OLS of one-step finite-difference derivatives (see equations.json/model.py); no stability check was possible before episode end. `explore.py` showed high-degree polynomial overfit and poor leave-one-recording-out performance. Next: test u2->u3 with the same protocol; investigate stability and validation predictive performance; compare simpler/smoothed or regularized candidate equations and perform robust held-out-recording checks. Avoid claiming untested edge absences.

## Episode 2
Continued from the prior episode rather than repeating the data report. Tested the missing u2→u3 edge with the same conditional quadratic derivative regression and lag-20 HAC procedure: p=0.01344, so it narrowly missed the pre-registered 0.01 cutoff and remains inconclusive (H6). Replicated H2 using leave-one-recording-out prediction: adding u2 terms lowered average held-out MSE by 0.926%, although one fold was slightly worse; this is modest predictive support, not causal proof (H7). The earlier H2/H3/H5 existence tests remain supported; H1 and H4 remain inconclusive.

Compared train-fitted linear, quadratic, and ridge quadratic derivative models on validation. Mean R² was 0.01980 linear, 0.01955 unregularized quadratic, and 0.02038 ridge quadratic (lambda 10); selected the modestly regularized quadratic. Final validation submission scored 0.0204, close to the VAR(1) reference 0.0198. The graph ranks supported u2→u1, u1→u2, u3→u2 highest, with all other directed pairs retained at lower confidence because non-edges were not established. `check` showed 10-step training rollout R² 0.134 and 3-SD push movement of 0.19× data range. These data give weak short-step predictive gains and do not establish a complete causal/mechanistic model.
```
