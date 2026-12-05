# Study: common-cause · `20261205-111059-study-common-cause-structured-0.5-15596-c010-v05-r3`

Experiment E014 · harness agent-study 0.5.0 · model `gpt-6-luna` · 2 episodes · $0.0403 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.200 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.001 | 0.000 | 0.300 | – | The clearest measured drift associations are reciprocal: u1 and u2 each conditionally predict the other's changes. u3→u1 was not supported and was omitted; remaining graph links are lower-confidence screening candidates. |
| 2 (chosen) | 2 | 0.013 | 0.013 | 0.200 | – | Observed variables have predictive cross-coupling in their conditional dynamics: evidence supports u1→u2, u2→u1, and u3→u2, while the tested linear conditional drift effects u3→u1, u1→u3, and u2→u3 were not supported. Th |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (4 supported, 3 refuted), 7 tests, 1 decisions; 946 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 7,500 rows across three recordings (2,500 each), dt=0.1, no missing values; dimensionless ranges u1 [-2.99228,2.49838], u2 [-2.49997,3.62503], u3 [-1.06076,1.27743]. Lag-1 current-to-next correlations are [[0.995,0.816,0.407],[0.811,0.995,0.481],[0.405,0.476,0.967]]; high autocorrelatio | inconclusive |
| H1 | 1 | hypothesis | u3 directly drives u1, conditional on the current observed u1 and u2. · predicts: In a contemporaneous drift regression for Δu1/0.1 on [1,u1,u2,u3], the coefficient of u3 is nonzero. | inconclusive |
| T1 | 1 | test | tests H1 with `scripts/h1.py`: coef_u3 0.0009592252597479174 hac_se 0.032122400295942495 t 0.02986156859109563 p 0.9761774559922191 | refuted |
| H2 | 1 | hypothesis | u1 directly drives u2, conditional on current u2 and u3. · predicts: The coefficient of u1 in the midpoint-state linear drift regression for u2 is nonzero. | inconclusive |
| T2 | 1 | test | tests H2 with `scripts/h2.py`: coef_u1 0.07423221654173805 hac_se 0.0181858789908091 t 4.081860248781707 p 4.4676659860831e-05 | supported |
| H3 | 1 | hypothesis | u2 directly drives u1, conditional on current u1 and u3. · predicts: The u2 coefficient in the midpoint-state linear drift regression for u1 is nonzero. | inconclusive |
| T3 | 1 | test | tests H3 with `scripts/h3.py`: coef_u2 -0.07080638758647224 hac_se 0.017537832303329753 t -4.037351159585946 p 5.405812049218483e-05 | supported |
| H4 | 2 | hypothesis | u3 directly drives u2, conditional on current u1 and u2, as a linear conditional drift effect. · predicts: In the midpoint-state regression of Δu2/0.1 on u1,u2,u3, the u3 coefficient is nonzero; estimate and p-value are evaluated with Newey-West HAC lag 20 within recordings. | inconclusive |
| T4 | 2 | test | tests H4 with `scripts/h4.py`: coef_u3 -0.10933273924370081 hac_se 0.03420293951946992 t -3.1965889709995094 p 0.0013906293211507444; recording coefficients -0.0258758, -0.1240734, -0.1709123 | supported |
| H5 | 2 | hypothesis | u1 directly drives u3, conditional on current u2 and u3, as a linear conditional drift effect. · predicts: The u1 coefficient in the midpoint-state regression for u3 drift is nonzero. | inconclusive |
| T5 | 2 | test | tests H5 with `scripts/h5.py`: coef_u1 -0.01605266573327812 hac_se 0.01620944067646336 t -0.990328170705305 p 0.3220137415707325 | refuted |
| H6 | 2 | hypothesis | u2 directly drives u3, conditional on current u1 and u3, as a linear conditional drift effect. · predicts: The u2 coefficient in the midpoint-state regression for u3 drift is nonzero. | inconclusive |
| T6 | 2 | test | tests H6 with `scripts/h6.py`: coef_u2 0.026536248639590882 hac_se 0.01620944067646336 t 1.5435387412938308 p 0.12270011520789628 | refuted |
| H7 | 2 | hypothesis | A linear one-step transition model trained on other recordings predicts held-out recording changes better than persistence by a nontrivial amount. · predicts: Leave-one-recording-out pooled linear VAR with intercept will have mean held-out change R² above 0.002 across the three held-out runs. | inconclusive |
| T7 | 2 | test | tests H7 with `scripts/h7.py`: held-out R² 0.00874464, 0.01269963, 0.01434223; aggregate_r2 0.01195272007616166 | supported |
| D1 | 2 | decision | Submitted a train-only pooled linear VAR transition (written as Euler drift) instead of the earlier hand-transcribed midpoint drift coefficients. The model passed rollout/stability checks and matched the validation VAR(1) reference at R²=0.0125; given the weak overall signal and no demonstrated nonl | supported |

Sessions: [s01](20261205-111059-study-common-cause-structured-0.5-15596-c010-v05-r3/s01.md) · [s02](20261205-111059-study-common-cause-structured-0.5-15596-c010-v05-r3/s02.md)

## The agent's notes at the end

```
les are CSV (`recording,t,u1,u2,u3`); three training runs of 2500 states each, dt=0.1, two validation recordings. No missing data.
- One submitted linear Euler model scored validation one-step change R²=0.0006, below VAR(1) reference 0.0125. Thus the attempted linear drift model generalizes poorly; don't assume its coefficients are usable equations.
- Tested H2 (u1→u2) and H3 (u2→u1) via pooled linear midpoint-state drift regressions with lag-20 within-recording Newey-West errors. Both have strong conditional associations (p=4.47e-5 and 5.41e-5), but residual confounding/shared state is not ruled out. H1 (u3→u1) failed (p=.976; estimate near zero).
- Exploratory screen also found u3 term in u2 drift p≈.00139; not formally recorded/tested. Other linear u3-target drift terms were not significant. Screen coefficient estimates are in scripts/screen.py; full hypothesis scripts in scripts/h1.py, h2.py, h3.py.
- Simple cubic/quadratic expansions did not yield a clear signal; one-step changes are noisy (drift residual SD around .94 in derivative units). Long-term correlations of levels are not causal evidence.

## Next steps
1. Read the inherited lab and files first; do not repeat the initial observation.
2. Focus on improving change prediction: compare ridge/shrinkage linear drift, low-degree polynomial or saturating terms, and smooth/local conditional regressions using recording-separated folds. Keep the separate runs intact.
3. Evaluate changes on validation only through the allowed submission feedback, avoid overinterpreting a tiny score. Use `check` on candidate dynamics before submit to catch unstable rollouts.
4. Explore whether u3→u2 survives controls/robustness, and test the remaining links sequentially with preregistered error-controlled tests. Distinguish non-rejection from evidence of absence.
5. Reconsider midpoint derivatives: differencing amplifies measurement noise; test interval/smoothed approaches without leaking across recording boundaries. Avoid claiming direct causation from HAC regression alone.

## Episode 2 result
- Reused O1 and H1-H3. Added H4: u3→u2 linear conditional drift association supported (coef -0.1093, HAC SE .0342, p=.00139); recording coefficients all negative but heterogeneous.
- Added H5 u1→u3 (coef -0.0161, p=.322) and H6 u2→u3 (coef +.0265, p=.123); these failed the pre-registered p<.01 existence tests and do not prove absence.
- H7: pooled current-state linear VAR improved leave-one-recording-out changes over persistence: R² per held-out run .0087, .0127, .0143; aggregate .01195.
- Final equations use full-data train VAR transition coefficients converted to derivative units (divide change coefficients by dt). Model passed `check` and final validation R²=.0125, matching the linear VAR reference. The earlier model's .0006 was likely due to incomplete/incorrect equation specification. Graph ranks H2, H3 and H4 highest, with all ordered pairs listed; low-ranked tested nonsignificant edges are not conclusively absent.
```
