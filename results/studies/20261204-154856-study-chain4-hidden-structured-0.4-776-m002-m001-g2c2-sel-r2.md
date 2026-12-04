# Study: chain4-hidden · `20261204-154856-study-chain4-hidden-structured-0.4-776-m002-m001-g2c2-sel-r2`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0506 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.500 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.011 | 0.005 | 0.875 | – | The observed dynamics appear weakly predictable at a one-step horizon and are consistent with slow, approximately linear rates plus substantial noise or omitted forcing. Smoothed derivative regressions across training ru |
| 2 (chosen) | 2 | 0.020 | 0.011 | 0.500 | – | Observed dynamics are weakly predictable from the current state. The final equations use a pooled linear raw one-step-delta VAR fit to all training runs (Euler step 0.1). Conditional held-out smoothed-derivative screens  |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (4 supported, 2 refuted), 6 tests, 1 decisions; 139 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | data/train.csv rows 7500 recordings 3 lengths {0: 2500, 1: 2500, 2: 2500}
ranges {'u1': (np.float64(0.755731), np.float64(2.86357)), 'u2': (np.float64(0.001), np.float64(2.11827)), 'u3': (np.float64(0.001), np.float64(1.02715))}
missing {'recording': 0, 't': 0, 'u1': 0, 'u2': 0, 'u3': 0}
means {'u1' | inconclusive |
| H1 | 1 | hypothesis | u3 has a nonzero direct inhibitory effect on the rate of u2 (larger u3 lowers du2/dt after conditioning on u1,u2). · predicts: Within-run circular-shift randomization of the u3 signal, preserving its serial structure while breaking its local alignment with the u2 derivative, will give a one-sided p- | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: observed incremental held-out R²=0.2307758421; full model R²=0.3670874398, reduced=0.1363115977; shifted-null 95th percentile=0.0105616438; one-sided randomization p=0.005 (199 circular shifts). | supported |
| H2 | 1 | hypothesis | u3 directly suppresses the rate of u1, conditional on the present observed state. · predicts: Adding u3 to a model of smoothed du1/dt conditioned on u1,u2 yields a positive held-out-recording improvement beyond the circular-shift null, with one-sided p<0.01. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: observed incremental held-out R²=0.1009260213; full R²=0.1008316983, reduced R²=-0.0000943231; shifted-null 95th percentile=0.0056213120; one-sided randomization p=0.005 (199 circular shifts). | supported |
| H3 | 1 | hypothesis | u2 directly increases the rate of u3 conditional on u1 and u3. · predicts: Adding u2 to smoothed du3/dt prediction conditioned on u1,u3 improves leave-one-recording-out performance beyond the within-run circular-shift null, p<0.01. | inconclusive |
| T3 | 2 | test | tests H3 with `test_h3.py`: observed_delta_R2=-0.00468694; full_R2=0.11970454; reduced_R2=0.12439148; null_95pct=0.00800794; pvalue=0.455 | refuted |
| H4 | 2 | hypothesis | u1 directly changes the rate of u2 after conditioning on u2 and u3. · predicts: Adding u1 to a smoothed derivative model for du2/dt improves leave-one-recording-out held-out R² beyond the circular-shift null (p<0.01). | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: observed_delta_R2=0.09972894; full_R2=0.36708744; reduced_R2=0.26735850; null_95pct=0.00863180; pvalue=0.005 | supported |
| H5 | 2 | hypothesis | u2 directly affects the rate of u1 after conditioning on u1 and u3. · predicts: Adding u2 improves held-out-run prediction of smoothed du1/dt beyond circular-shift null (p<0.01). | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: observed_delta_R2=0.01846792; full_R2=0.11929962; reduced_R2=0.10083170; null_95pct=0.00331547; pvalue=0.005 | supported |
| H6 | 2 | hypothesis | u1 directly affects the rate of u3 after conditioning on u2 and u3. · predicts: Adding u1 improves held-out-run prediction of smoothed du3/dt beyond the circular-shift null (p<0.01). | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: observed_delta_R2=0.00903071; full_R2=0.11970454; reduced_R2=0.11067382; null_95pct=0.00732522; pvalue=0.025 | refuted |
| D1 | 2 | decision | Completed the three remaining ordered-pair screens. H4 and H5 show strong conditional predictive increments; H3 and H6 did not meet their registered existence threshold, so keep these as lower-confidence possibilities rather than asserting their absence. For submission switch from the episode-1 smoo | inconclusive |

Sessions: [s01](20261204-154856-study-chain4-hidden-structured-0.4-776-m002-m001-g2c2-sel-r2/s01.md) · [s02](20261204-154856-study-chain4-hidden-structured-0.4-776-m002-m001-g2c2-sel-r2/s02.md)

## The agent's notes at the end

```
Episode 1 summary: Positive dimensionless u1,u2,u3, 3×2500 train and 2×2500 validation, dt=.1, no missing. Observed high state persistence (~.98–.99) and noisy one-step changes (~.04 SD). H1 supported u3 -> u2 as inhibitory predictive association, with smoothed-derivative held-out-run incremental R²=.2308 and circular-shift p=.005 (199 shifts). H2 supported u3 -> u1 similarly, incremental R²=.1009, p=.005. Important caveat: shift randomization does not rule out shared hidden forcing; these are predictive links, not definitive causal effects. No other edges were formally tested. A global linear derivative fit to sigma=20 Gaussian-smoothed training states was submitted as Euler model. Validation one-step R²=.0107, below VAR(1) reference .0198. For episode 2, build on these findings but do not overtrust smoothing-derived derivatives or the causal interpretation. Try raw one-step-change regressions with recording-aware validation, and compare scale choices/smoothing; screen the remaining pairs, especially u2->u3 and u1->u2. Consider directly optimizing training one-step delta prediction with regularization and testing generalization by leaving out whole recordings. Keep all graph pairs unless their absence is actually tested. Run truth-free check before submit if budget allows; prioritize validation performance over polished unsupported structure.
```
