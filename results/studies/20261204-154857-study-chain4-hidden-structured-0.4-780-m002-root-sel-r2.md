# Study: chain4-hidden · `20261204-154857-study-chain4-hidden-structured-0.4-780-m002-root-sel-r2`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0460 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.625 | – | 0.011 |
| Granger (graph) · VAR(1) (model) | 0.625 | – | 0.011 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.020 | 0.011 | 0.625 | – | The observed dynamics are weakly predictable with a mostly linear state-dependent drift. The strongest replicated conditional associations are u2→u1 (positive), u1→u2 (negative), and u3→u2 (negative). Evidence for u2→u3  |
| 2 | 2 | 0.020 | 0.011 | 0.625 | – | The best-supported observed conditional drivers are u2→u1 (positive) and u1,u3→u2 (negative); these effects replicated across independent training recordings under within-run HAC analysis (H2/H3 and H5/H6). u2→u3 is a we |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (4 supported, 1 refuted, 3 inconclusive), 8 tests, 1 decisions; 164 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has three independent 2500-step recordings and validation two 2500-step recordings, dt=0.1, no missing values; units dimensionless. Variable ranges and strong lag-1 autocorrelations (u1 ~.993, u2 ~.993, u3 ~.98-.987) are reported per recording. Changes are small/noisy relative to persistent st | inconclusive |
| H1 | 1 | hypothesis | A cubic-or-lower nonlinear function of the observed state predicts one-step changes better than a linear VAR(1) out of recording on these runs. · predicts: Mean leave-one-recording-out R² improvement for polynomial degree-3 ridge over linear ridge exceeds 0.01, with penalty tuned only within trainin | inconclusive |
| T1 | 1 | test | tests H1 with `polytest.py`: Mean held-recording R² was 0.0168 for degree-3 ridge and 0.0195 for linear ridge; the difference cubic-minus-linear = -0.0007858. | refuted |
| H2 | 1 | hypothesis | u2 directly drives an increase in u1: conditional on current u1 and u3, the coefficient of u2 in u1's derivative is positive. · predicts: In the third independent training recording, the conditional u2 coefficient remains positive with Newey-West HAC one-sided p < 0.01 (30-lag bandwidth). | inconclusive |
| T2 | 1 | test | tests H2 with `test_u2_u1.py`: Held-out recording 2 slope u2→du1/dt = 0.23711, HAC SE 0.04031, z=5.883, one-sided p=2.02e-9. | supported |
| H3 | 1 | hypothesis | Conditional on the other observed state variables, u1 and u3 each directly drive a decrease in u2 in the independent recording 2. · predicts: Both conditional slopes in du2/dt are negative, and the larger (less significant) one-sided HAC p-value is below 0.01. | inconclusive |
| T3 | 1 | test | tests H3 with `test_u12_edges.py`: In recording 2, slopes for u1,u3 in du2/dt are -0.10483 and -0.26714; HAC SEs 0.02814 and 0.04283; lower-tail p-values 9.76e-5 and 2.23e-10; max=9.76e-5. | supported |
| H4 | 1 | hypothesis | u2 directly drives an increase in u3, conditional on current u1 and u3. · predicts: In independent training recording 2 the conditional u2 slope in du3/dt is positive with one-sided HAC p < 0.01. | inconclusive |
| T4 | 1 | test | tests H4 with `test_u2_u3.py`: Recording 2 u2 slope in du3/dt = 0.06064, HAC SE 0.02687, z=2.257, upper-tail p=0.01201. | inconclusive |
| H5 | 2 | hypothesis | The positive conditional effect of u2 on du1/dt replicates in training recordings 0 and 1, controlling for u1 and u3. · predicts: In a within-recording-centered regression pooled over recordings 0 and 1, the u2 slope is positive with one-sided Newey–West p < 0.01. · refines H2 | inconclusive |
| H6 | 2 | hypothesis | The conditional negative effects of u1 and u3 on du2/dt replicate across training recordings 0 and 1, controlling for the other observed variables. · predicts: In within-recording-centered pooled regression for recordings 0 and 1, both slopes are negative and the larger one-sided lower-tail HAC p-va | inconclusive |
| T5 | 2 | test | tests H5 with `replicate.py`: u2 slope=0.1714309, HAC SE=0.0354795, z=4.8318, one-sided p=6.7643e-07; other slopes [-0.1454792,-0.0993124]. | supported |
| T6 | 2 | test | tests H6 with `replicate.py`: u1,u3 slopes in du2/dt=[-0.0464628,-0.24395195], HAC SE=[0.0175390,0.0334697], lower-tail p=[0.0040352,1.56432e-13], max=0.0040352; u2 slope=-0.0778300. | supported |
| H7 | 2 | hypothesis | u3 has a nonzero conditional linear effect on du1/dt after accounting for current u1 and u2. · predicts: A pooled, within-recording-centered conditional regression across all training runs yields a two-sided Newey–West HAC p-value for the u3 slope below 0.01. | inconclusive |
| H8 | 2 | hypothesis | u1 has a nonzero conditional linear effect on du3/dt after accounting for current u2 and u3. · predicts: A pooled, within-recording-centered conditional regression across all training runs yields a two-sided Newey–West HAC p-value for the u1 slope below 0.01. | inconclusive |
| T7 | 2 | test | tests H7 with `screen_unaddressed.py`: u3 slope in du1/dt=-0.0688816, HAC SE=0.0439404, z=-1.5676, two-sided p=0.116972. | inconclusive |
| T8 | 2 | test | tests H8 with `screen_unaddressed.py`: u1 slope in du3/dt=0.00670181, HAC SE=0.0133994, z=0.5002, two-sided p=0.616964. | inconclusive |
| D1 | 2 | decision | Retain the parsimonious pooled linear derivative model and Euler predictor. The earlier leave-one-recording-out cubic candidate failed to beat linear prediction, while the truth-free check found stable rollouts and modest perturbation movement (largest 0.21× data range after a 3-SD push for 10 steps | inconclusive |

Sessions: [s01](20261204-154857-study-chain4-hidden-structured-0.4-780-m002-root-sel-r2/s01.md) · [s02](20261204-154857-study-chain4-hidden-structured-0.4-780-m002-root-sel-r2/s02.md)

## The agent's notes at the end

```
# Episode 1 notes — observed 3-variable system

## Work completed
- Reported 3 train recordings (2500 points each), 2 validation recordings (2500 points each), dt=0.1, no missing values; all variables positive and dimensionless. Lag-1 autocorrelations are very high (~0.98–0.994), so naive pointwise iid tests are inappropriate.
- Cubic polynomial ridge did not improve leave-one-recording-out change prediction over linear ridge: mean R² 0.0168 vs 0.0195 (difference -0.000786; H1 refuted under its prespecified >0.01 criterion).
- For edge screening, conditional slopes of finite-difference derivatives on current states were examined with within-run centering and Newey–West HAC, Bartlett lag 30. In a held-out training recording, u2→u1 was positive (0.2371, SE .0403, one-sided p=2.02e-9; H2 supported); u1→u2 and u3→u2 were negative (-.1048, SE .0281, p=9.76e-5 and -.2671, SE .0428, p=2.23e-10; H3 supported as a conjunction). u2→u3 was positive but only marginal (0.0606, SE .0269, p=.0120; H4 inconclusive at .01). Associations do not rule out hidden common causes or nonlinear effects.
- Submitted pooled linear derivative regression with forward Euler. Validation one-step change R²=0.0198, matching the linear VAR(1) reference. No truth-free check was run because the episode was at its step limit; perform it early in the next episode and diagnose multi-step stability.

## Next episode agenda
1. Start from submitted files, H2/H3, this report, and existing data; do not repeat the data report unless needed.
2. Run `check` early. Determine whether Euler model stability and term count are acceptable.
3. Seek equations beyond a global linear fit: compare smooth/filtered derivative estimation and compact nonlinear candidates (especially sinusoidal terms available in the equation language) using held-recording folds, not validation. Tune only within training runs.
4. Improve causal-edge scrutiny with more than one recording-level replication and HAC bandwidth sensitivity; consider nonlinear conditional effects. Do not interpret a nonsignificant edge screen as evidence of absence.
5. Validation score equaled the VAR benchmark, so use the second submission only if a simpler/stabler model has evidence of improved held-out prediction or check reveals a fix. Check before final submission.
```
