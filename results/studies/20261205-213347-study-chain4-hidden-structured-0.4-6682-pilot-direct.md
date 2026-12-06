# Study: chain4-hidden · `20261205-213347-study-chain4-hidden-structured-0.4-6682-pilot-direct`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0540 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.625 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.020 | 0.011 | 0.625 | – | Observed short-horizon drift is weak and approximately linear. HAC-adjusted, state-conditional finite-difference evidence supports u2 → u1 positively and u3 → u2 negatively across all three training recordings. The remai |
| 2 | 2 | 0.020 | 0.011 | 0.750 | – | The observed dynamics are best represented by a weak, noisy linear drift in current u1,u2,u3, with the one-step prediction X + 0.1 f(X). Conditional HAC tests support u2→u1 positively, u3→u2 negatively, u1→u2 negatively, |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (4 supported, 2 refuted, 2 inconclusive), 8 tests, 2 decisions; 164 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train and validation each contain separate evenly sampled recordings with 0.1 time step, positive dimensionless u1,u2,u3 and no missing values. Train has 3 recordings x 2500, ranges u1 [0.7557,2.8636], u2 [0.001,2.1183], u3 [0.001,1.0272]. Validation 2 x 2500, ranges u1 [0.6347,2.8011], u2 [0.001,1. | inconclusive |
| H1 | 1 | hypothesis | u2 directly positively drives u1's drift (u2 → u1), beyond u1's own state and recording-specific baseline. · predicts: In the pooled derivative regression d(u1)/dt ~ u1+u2+u3+recording indicators, the coefficient of u2 is positive with Newey–West HAC (lag 20) two-sided p < 0.01. | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: HAC coefficient u2=0.19093, SE=0.02974, t=6.4196, two-sided p=1.3662e-10; unadjusted within-run slopes were +0.153,+0.192,+0.237. | supported |
| H2 | 1 | hypothesis | u3 directly negatively drives u2's drift (u3 → u2). · predicts: In d(u2)/dt ~ u1+u2+u3+recording indicators, the u3 coefficient is negative and HAC two-sided p < 0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: HAC coefficient u3=-0.24902, SE=0.02544, t=-9.7874, two-sided p=1.2751e-22; unadjusted per-run slopes -0.209,-0.277,-0.267. | supported |
| H3 | 1 | hypothesis | Adding quadratic and pairwise state terms to the linear drift law improves prediction of observed one-step changes on an unseen recording. · predicts: Leave-one-recording-out training evaluation will show mean across-variable R² gain > 0.005 for a quadratic polynomial derivative model versus linear. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Leave-one-recording-out mean R² was 0.0162567 (linear) and 0.0154409 (quadratic), gain=-0.0008159. | refuted |
| H4 | 2 | hypothesis | u1 directly affects u2's drift (u1 → u2) conditional on the other observed states and recording baselines. · predicts: In the pooled derivative regression d(u2)/dt ~ u1+u2+u3+recording indicators, the u1 coefficient is nonzero with HAC two-sided p < 0.0025. | inconclusive |
| H5 | 2 | hypothesis | u2 directly affects u3's drift (u2 → u3) conditional on the other observed states and recording baselines. · predicts: In the pooled derivative regression d(u3)/dt ~ u1+u2+u3+recording indicators, the u2 coefficient is nonzero with HAC two-sided p < 0.0025. | inconclusive |
| H6 | 2 | hypothesis | u1 directly affects u3's drift (u1 → u3) conditional on the other observed states and recording baselines. · predicts: In the pooled derivative regression d(u3)/dt ~ u1+u2+u3+recording indicators, the u1 coefficient is nonzero with HAC two-sided p < 0.0025. | inconclusive |
| H7 | 2 | hypothesis | u3 directly affects u1's drift (u3 → u1) conditional on the other observed states and recording baselines. · predicts: In the pooled derivative regression d(u1)/dt ~ u1+u2+u3+recording indicators, the u3 coefficient is nonzero with HAC two-sided p < 0.0025. | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: coef=-0.06534064734353483, HAC SE=0.015242896748172736, t=-4.2866292688998, p=1.81404658697729e-05; run slopes [-0.041865,-0.047729,-0.104830]. | supported |
| T5 | 2 | test | tests H5 with `test_h5.py`: coef=0.05031707879078638, HAC SE=0.015426254797027599, t=3.2617819070693495, p=0.001107142867025472; run slopes [0.016921,0.083628,0.060644]. | supported |
| T6 | 2 | test | tests H6 with `test_h6.py`: coef=0.00670181299780167, HAC SE=0.013589850390928198, t=0.49314840156558415, p=0.6219077332845678; run slopes [0.019606,0.008377,-0.003499]. | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: coef=-0.06888156258306259, HAC SE=0.043512664280834806, t=-1.5830233271512528, p=0.11341614763183147; run slopes [-0.134317,-0.074673,-0.017210]. | inconclusive |
| D1 | 2 | decision | The new conditional HAC screens support two additional links (u1→u2 and u2→u3), while the tests for u1→u3 and u3→u1 are inconclusive rather than evidence of absence. Retain the parsimonious linear drift family because the earlier whole-recording holdout test found no quadratic benefit; preserve unce | inconclusive |
| D2 | 2 | decision | The training-only check found the current linear one-step model stable under 1- and 3-SD pushes (largest 10-step moves 0.15 and 0.21 data ranges) and improved change R² over a 10-step rollout; it has full graph coverage. Keep the same parsimonious fitted linear equations. Update graph ranking to pla | inconclusive |
| H8 | 2 | hypothesis | Halving the pooled linear state-dependent drift coefficients while retaining the fitted intercept improves prediction of one-step changes on unseen recordings, by reducing estimation variance in this weak-signal system. · predicts: Leave-one-recording-out mean across-variable R² gain for slope-shrun | inconclusive |
| T8 | 2 | test | tests H8 with `test_h8.py`: LO-recording-out mean R² was 0.016256720776816835 for ordinary linear drift and -0.029842301588129505 for half-shrunk slopes; gain=-0.04609902236494634. | refuted |

Sessions: [s01](20261205-213347-study-chain4-hidden-structured-0.4-6682-pilot-direct/s01.md) · [s02](20261205-213347-study-chain4-hidden-structured-0.4-6682-pilot-direct/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

## Study summary
- Continued from Episode 1; did not redo the data report. There are 3 training recordings and 2 validation recordings, each 2500 samples at dt=0.1, with positive, complete dimensionless observations.
- H1 and H2 remain supported from Episode 1: conditional finite-difference regressions with Newey–West HAC lag 20 found positive u2→u1 (p=1.3662e-10) and negative u3→u2 (p=1.2751e-22), with matching signs across the three training recordings.
- Tested the four remaining ordered pairs with a familywise Bonferroni criterion (p<0.0025), controlling for the other observed states and recording intercepts and resetting HAC products at recording boundaries. H4 u1→u2 was negative and supported (p=1.8140e-5; negative slopes in all runs). H5 u2→u3 was positive and supported (p=0.001107; positive slopes in all runs). H6 u1→u3 (p=0.622) and H7 u3→u1 (p=0.113) were inconclusive, not refutations of existence.
- Quadratic/pairwise drift terms had already failed the LO-recording-out predictive-gain criterion in Episode 1 (gain -0.000816 over linear). In Episode 2, fixed half-shrinkage of linear slopes also failed to improve LO-recording-out R²: ordinary linear mean R² 0.01626, half-shrunk -0.02984, gain -0.04610.
- Kept the linear derivative model and all six graph pairs (uncertain ones ranked low rather than omitted). Training-only check: change R² 0.027 at one step and 0.128 at ten steps; largest ten-step moves under 1 SD and 3 SD pushes were 0.15 and 0.21 data ranges. No rollout instability was flagged.
- Final submission in this episode scored validation one-step R² 0.0198, matching the VAR(1) reference and the prior submission.

## Artifacts/scripts
- `test_h4.py`–`test_h7.py`: conditional HAC tests for remaining ordered pairs.
- `test_h8.py`: fixed half-slope shrinkage, leave-one-recording-out prediction test.
- `equations.json`, `model.py`: pooled linear drift fitted to training data; `graph.json`: all six pairs with supported links ranked above inconclusive links.
- `report.py` is the Episode 1 data report. `test_h1.py`, `test_h2.py`, `test_h3.py`, `screen.py` also contain earlier work.

## What to try next
- If another episode is available, investigate whether the weak one-step signal is largely observation/process noise or a missing state; avoid interpreting non-significant conditional coefficients as proof of no edge.
- Try a second robustness approach that preserves run separation (for example, estimate slopes per recording and combine run-level estimates, or use block resampling), while respecting the small number of independent runs.
- Do not adopt the tested quadratic expansion or fixed 0.5 slope shrinkage without a new held-out-recording improvement. Preserve a rollout/stability check before final submission.
```
