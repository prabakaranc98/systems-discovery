# Study: chain3 · `20261204-151345-study-chain3-structured-0.4-42368-m001-minimal-sel-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0430 · stop: episodes done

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
| 1 (chosen) | 2 | 0.246 | 0.169 | 1.000 | 100% / 27% | The dynamics are moderately nonlinear; one-step quadratic polynomial transition models generalize across recordings better than a linear model. Four conditional influences have strong smoothed-derivative HAC evidence (s2 |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (5 supported, 3 refuted), 8 tests, 2 decisions; 147 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings ×2500, validation 2×2500, dt=0.1, no missing values. s1/s2/s3 dimensionless; train ranges s1 [1.06984,3.76316], s2 [0.0762755,2.40953], s3 [0.658411,2.68492], validation ranges [0.0792,5.0334], [0.001,3.861], [0.001,2.6897]. Within-recording lag-1 autocorrelations  | inconclusive |
| H1 | 1 | hypothesis | s2 directly influences the instantaneous rate of change of s1, conditional on current s1 and s3. · predicts: Adding all polynomial degree≤3 terms involving s2 to a smoothed ds1/dt model yields a nonzero conditional effect; Newey–West joint Wald p-value is below 0.01. | inconclusive |
| T1 | 1 | test | tests H1 with `edge_tests.py`: target s1, source s2: df=10, Wald chi2=4574.638, HAC p=0.0 | supported |
| H2 | 1 | hypothesis | s1 directly influences the instantaneous rate of change of s2 conditional on s2 and s3. · predicts: The joint HAC test for terms involving s1 in a cubic-state model of smoothed ds2/dt has p<0.001. | inconclusive |
| T2 | 1 | test | tests H2 with `edge_tests.py`: target s2, source s1: df=10, Wald chi2=2220.585, HAC p=0.0 | supported |
| H3 | 1 | hypothesis | s3 directly influences the instantaneous rate of change of s2 conditional on s1 and s2. · predicts: Terms involving s3 in the cubic-state ds2/dt model are jointly significant under Newey–West lag-20 covariance, p<0.001. | inconclusive |
| T3 | 1 | test | tests H3 with `edge_tests.py`: target s2, source s3: df=10, Wald chi2=692.866, HAC p=2.13416e-142 | supported |
| H4 | 1 | hypothesis | s2 directly influences the instantaneous rate of change of s3 conditional on s1 and s3. · predicts: Terms involving s2 in the cubic-state ds3/dt model are jointly significant under Newey–West lag-20 covariance, p<0.001. | inconclusive |
| T4 | 1 | test | tests H4 with `edge_tests.py`: target s3, source s2: df=10, Wald chi2=724.764, HAC p=3.02580e-149 | supported |
| H5 | 1 | hypothesis | Quadratic state terms improve one-step change prediction over a linear VAR(1), and the gain generalizes to an unseen run. · predicts: Leave-one-recording-out mean R² for state-increment prediction improves by more than 0.003 with a degree-2 polynomial model versus linear. | inconclusive |
| T5 | 1 | test | tests H5 with `cv_compare.py`: linear fold R²=[0.161095,0.199735,0.200642]; quadratic=[0.167938,0.203177,0.217647]; mean gain=0.00909693 | supported |
| H6 | 2 | hypothesis | s1 directly influences the instantaneous rate of change of s3, conditional on current s2 and s3. · predicts: In a pooled cubic state regression for smoothed ds3/dt, the HAC joint Wald test for all terms containing s1 has p < 0.001. | inconclusive |
| H7 | 2 | hypothesis | s3 directly influences the instantaneous rate of change of s1, conditional on current s1 and s2. · predicts: In a pooled cubic state regression for smoothed ds1/dt, the HAC joint Wald test for all terms containing s3 has p < 0.001. | inconclusive |
| T6 | 2 | test | tests H6 with `edge_tests.py`: target s3, source s1: df=10, Wald chi-square=9.439489206079159, HAC p=0.4909629173244603 | refuted |
| T7 | 2 | test | tests H7 with `edge_tests.py`: target s1, source s3: df=10, Wald chi-square=11.205572620779378, HAC p=0.3417279825087244 | refuted |
| D1 | 2 | decision | Keep the existing degree-2 ridge transition model: its prior leave-one-recording-out gain is supported by H5, and the training-only check shows useful rollout prediction (10-step change R²=0.633) with moderate pushed-state movement (≤0.65 data range at 3 SD). Retain all six ranked graph pairs; put t | supported |
| H8 | 2 | hypothesis | For the quadratic one-step transition model, stronger ridge regularization (λ=0.1 rather than λ=0.01) improves prediction on unseen training recordings. · predicts: Leave-one-recording-out mean aggregate change R² at λ=0.1 exceeds the λ=0.01 score by more than 0.003. · refines H5 | inconclusive |
| T8 | 2 | test | tests H8 with `ridge_cv.py`: lambda_0.01_fold_R2=[0.1679380298466001, 0.20317718416540365, 0.21764705358309033]; lambda_0.1_fold_R2=[0.16793398040012597, 0.20318783842131116, 0.2176423938297325]; mean_gain=6.483520251787667e-07 | refuted |
| D2 | 2 | decision | Retain the submitted degree-2 ridge model for the final hand-in. It obtained validation change R²=0.2457 versus the stated linear VAR reference 0.1639. The only new regularization comparison (H8) found essentially zero grouped-CV gain from λ=.1 over .01, so there is no training-only justification to | supported |

Sessions: [s01](20261204-151345-study-chain3-structured-0.4-42368-m001-minimal-sel-r0/s01.md) · [s02](20261204-151345-study-chain3-structured-0.4-42368-m001-minimal-sel-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

## What we learned
- The training split has 3 independent recordings ×2500 samples and validation 2×2500, dt=0.1, no missing values. Variables are dimensionless and positive. Training autocorrelations are high (~.978–.991), so raw lagged correlations are not causal evidence.
- Smoothed derivatives (Savitzky–Golay window 11, order 3) with cubic polynomial state controls and Newey–West HAC lag 20 gave strong conditional dependence evidence: s2→s1 (Wald χ²=4574.6, p underflowed 0), s1→s2 (2220.6, p underflowed 0), s3→s2 (692.9, p=2.13e-142), and s2→s3 (724.8, p=3.03e-149). This is conditional predictive evidence, not an intervention proof. Screening for s3→s1 and s1→s3 was not significant (p=.491 and .342); do not interpret as established absences.
- Held-one-recording-out prediction of one-step changes supported mild nonlinearity: quadratic polynomial mean R² .1963 vs linear .1872, gain .00910, with improvement in all three folds. Cubic was slightly worse than quadratic in exploratory CV. Training baseline R² is only moderate.
- Built `model.py` as a ridge-regularized degree-2 next-state polynomial model, `equations.json` as its corresponding change-rate polynomial (divide increments by dt=.1), and `graph.json` ranks the four supported screened links highest while retaining the two weak, unexcluded pairs.

## Next episode
- First inspect this notebook and the files; keep the training-only analysis intact. Run `check` before submission to assess rollout stability and graph coverage, then adjust if necessary. Submit a model and assess the validation score (only score feedback is available).
- If doing further identification, test more robustly across smoothing windows and derivatives / one-step increment regressions, and assess coefficient stability across recordings. A non-significant screening p-value is not evidence that an edge is absent. Keep independent recordings separate for lag construction.
- Potentially compare a lower-complexity shrunk quadratic model with a selectively sparse model. Avoid adding cubic terms merely because in-sample fit rises; the training-held-out-recording results favored degree 2.
```
