# Study: common-cause · `20261204-154843-study-common-cause-structured-0.4-772-m002-root-sel-r1`

Experiment meta:m002 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0451 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.900 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.013 | 0.013 | 0.900 | – | The observed drift is weakly predictable from the current state, best represented by a linear first-order local model: linear leave-one-recording-out CV improved change MSE by about 1.2%, while quadratic/cubic terms did  |
| 2 | 2 | 0.013 | 0.013 | 0.900 | – | The observed dynamics are weakly predictable from the current state with a compact linear drift model. The best-supported direct cross-variable effects are u1→u2 and u2→u3, with u3 also showing conditional self-feedback. |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (4 supported, 1 inconclusive), 5 tests, 1 decisions; 162 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 3 independent recordings of 2500 samples each and validation has 2 of 2500; dt=0.1, all u1/u2/u3 dimensionless, no missing values. Ranges train u1 [-2.992,2.498], u2 [-2.500,3.625], u3 [-1.061,1.277]. Each variable is highly autocorrelated (lag1 u1/u2 ~0.99, u3 ~0.96-0.97). State-to-nex | inconclusive |
| H1 | 1 | hypothesis | u3 has a direct self-effect on its own local drift: conditional on u1 and u2, the linear u3 coefficient in Δu3 is nonzero. · predicts: A pooled regression with recording-specific intercepts and u1,u2 controls gives a nonzero u3 coefficient with HAC-robust two-sided p<0.01 (Newey-West lag 100 samples | inconclusive |
| T1 | 1 | test | tests H1 with `hac_self.py`: Conditional u3 slope=-0.445834, HAC SE=0.030953, z=-14.4035, two-sided p=4.9156e-47; separate-run slopes -0.4641, -0.4074, -0.4779. | supported |
| H2 | 1 | hypothesis | u1 directly affects the drift of u2, beyond the current values of u2 and u3 (linear local effect). · predicts: In a pooled regression of Δu2 on u1,u2,u3 with recording-specific intercepts, the u1 coefficient is nonzero at HAC two-sided p<0.01 with Newey-West lag 100. | inconclusive |
| T2 | 1 | test | tests H2 with `hac_edges.py`: u1 coefficient in Δu2=0.181223, HAC SE=0.017806, z=10.1779, p=2.48985e-24; run coefficients 0.09179, 0.22541, 0.22790. | supported |
| H3 | 1 | hypothesis | u2 directly affects u3's drift beyond u1 and u3 (nonzero conditional linear local effect). · predicts: A regression of Δu3 on current u1,u2,u3 and recording intercepts gives a u2 coefficient with HAC p<0.01, Newey-West lag 100. | inconclusive |
| T3 | 1 | test | tests H3 with `hac_edges.py`: u2 coefficient in Δu3=0.0966731, HAC SE=0.0183313, z=5.27366, p=1.33726e-07; run coefficients 0.09876, 0.08859, 0.11245. | supported |
| H4 | 1 | hypothesis | A linear function of the current observed state predicts one-step changes better than persistence for unseen recordings, whereas adding nonlinear polynomial terms is not needed for a robust predictor. · predicts: Leave-one-recording-out prediction of changes using degree-1 polynomial state features  | inconclusive |
| T4 | 1 | test | tests H4 with `cv_linear.py`: LOO-CV relative MSE (per fold normalized by zero-predictor MSE): degree 1 [0.99124966, 0.98723561, 0.98564990], mean 0.98804506, improvement 0.01195494; degree 2 mean 0.98968943, improvement 0.01031057; degree 3 mean 0.99136041, improvement 0.00863959. | supported |
| H5 | 2 | hypothesis | Each of the four previously unaddressed cross-variable directions (u1→u3, u2→u1, u3→u1, u3→u2) has a nonzero conditional linear effect on the target's local drift after controlling for the other two current observed quantities. · predicts: A pooled per-target linear drift regression with recording i | inconclusive |
| T5 | 2 | test | tests H5 with `test_cross.py`: u1→u3 p=0.642284093705; u2→u1 p=0.107931822996; u3→u1 p=0.816002206977; u3→u2 p=0.288797166282; maximum p=0.816002206977. The result does not meet the criterion max p<0.0125, so the joint claim that all four are nonzero is inconclusive. | inconclusive |
| D1 | 2 | decision | The untested four cross-directions do not show conditional linear significance in the pooled HAC screen. I will retain these as unresolved rather than asserting absence, keep supported cross-edges u1→u2 and u2→u3 (and u3 self-feedback) at highest graph confidence, and submit the compact linear drift | inconclusive |

Sessions: [s01](20261204-154843-study-common-cause-structured-0.4-772-m002-root-sel-r1/s01.md) · [s02](20261204-154843-study-common-cause-structured-0.4-772-m002-root-sel-r1/s02.md)

## The agent's notes at the end

```
Episode 1 summary
- Data report: 3 training and 2 validation recordings, each 2500 samples, dt=0.1, complete, all dimensionless. All channels strongly autocorrelated.
- H1/T1: conditional linear u3 coefficient in Δu3 was -0.4458 (Newey-West lag 100, p=4.92e-47); each training run's estimate was negative.
- H2/T2: u1 coefficient in Δu2 was +0.1812 (HAC p=2.49e-24); all three run estimates positive.
- H3/T3: u2 coefficient in Δu3 was +0.0967 (HAC p=1.34e-7); all run estimates positive.
- H4/T4: held-out-recording CV gave about 1.20% relative change-MSE improvement for linear features; polynomial degree 2 and 3 performed worse (1.03% and 0.86% gains).
- Submitted linear Euler drift model. Validation R²=0.0125, exactly the reported VAR(1) reference. The prediction score is modest; no validation feedback about graph correctness.
- Graph file ranks tested edge signals high but includes every directed pair, since non-edges were not formally tested. Be cautious: HAC significance and recording replication establish robust associations, not absence of hidden confounding.

Next episode agenda
- Begin from playbook Strategy and use new run's specific data report.
- Check whether tests can improve causal attribution using controls, conditional nonlinear terms, within-run permutations/circular shifts or independent-run generalization.
- Seek better equation identification while avoiding overfit; score is one-step change R² so test fit against persistence and grouped CV. Check stability/multi-step behavior before submission.
- There are likely more opportunities to probe nonlinearities, time delays, and shared latent drivers; preserve episode 1 supported hypotheses as useful evidence but revalidate if new data differ.

Episode 2 follow-up: The HAC conditional screen did not resolve u1→u3, u2→u1, u3→u1, or u3→u2 (largest p=.816 under familywise threshold .0125); keep these unresolved, not absent. Existing supported effects are u1→u2, u2→u3, and u3 self-feedback. Linear drift model one-step validation R² remained .0125; training 10-step check R²=.118 and perturbations were stable. Full report/hypothesis provenance is in lab.jsonl.
```
