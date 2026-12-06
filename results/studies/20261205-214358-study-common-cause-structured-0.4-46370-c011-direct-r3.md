# Study: common-cause · `20261205-214358-study-common-cause-structured-0.4-46370-c011-direct-r3`

Experiment E015 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0500 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.800 | – | 0.013 |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.013 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.013 | 0.013 | 0.800 | – | Observed levels are strongly persistent, and raw cross-correlations do not establish direct causation. A linear one-step conditional-increment model is preferred over higher-degree polynomial fits based on held-out behav |
| 2 | 2 | 0.013 | 0.013 | 0.800 | – | The observed increments have weak but reproducible linear conditional predictive associations u1 -> u2 and u2 -> u3; the other screened conditional coefficients were inconclusive. The data cannot establish direct causati |

## Discovery trace (lab notebook)

1 observations, 9 hypotheses (4 supported, 5 inconclusive), 9 tests, 2 decisions; 171 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 points each; validation 2×2500. All values present, dt=0.1; all three dimensionless. u1,u2 ranges train [-2.99,2.50], u2 [-2.50,3.63], u3 [-1.06,1.28]; validation ranges comparable, though u3 SD ~0.4 vs train ~0.37. Strong persistence (lag-1 autocorr .994,. | inconclusive |
| H1 | 1 | hypothesis | The pooled linear conditional coefficient of u2 in Δu1 ~ 1+u1+u2+u3 is positive and nonzero in the training recordings. · predicts: A moving-block bootstrap that preserves within-recording temporal dependence will give a positive Bonferroni-adjusted lower confidence bound for the u2 coefficient. | inconclusive |
| T1 | 1 | test | tests H1 with `test_edges.py`: u2→Δu1 beta=0.00365477, adjusted bootstrap CI [-0.00106992, 0.00967415], signed lower bound=-0.00106992 | inconclusive |
| H2 | 1 | hypothesis | The pooled linear coefficient of u1 in Δu2 conditional on all three current observed values is positive and nonzero. · predicts: The lower Bonferroni-adjusted block-bootstrap confidence bound (0.33 percentile, accounting for three planned cross-variable tests) for that coefficient exceeds zero. | inconclusive |
| T2 | 1 | test | tests H2 with `test_edges.py`: u1→Δu2 beta=0.01825052, adjusted bootstrap CI [0.01397271, 0.02324807], lower bound=0.01397271 | supported |
| H3 | 1 | hypothesis | The pooled linear coefficient of u2 in Δu3 conditional on all three current observed values is positive and nonzero. · predicts: The lower Bonferroni-adjusted block-bootstrap confidence bound (0.33 percentile) for the coefficient exceeds zero. | inconclusive |
| T3 | 1 | test | tests H3 with `test_edges.py`: u2→Δu3 beta=0.00960427, adjusted bootstrap CI [0.00426287, 0.01473446], lower bound=0.00426287 | supported |
| D1 | 1 | decision | Use a linear conditional-increment model, not a higher-degree polynomial: training fit improves little with extra terms and polynomial models reduce validation R² (quadratic .0095, cubic .0058 versus linear .0124). Treat u1→u2 and u2→u3 as predictive candidates only; block-bootstrap tests cannot est | inconclusive |
| H4 | 2 | hypothesis | The pooled linear conditional coefficient of u1 in Δu2 is positive and nonzero, replicating H2 under a recording-wise moving-block bootstrap analysis. · predicts: A block-bootstrap two-sided p-value for the u1 coefficient in Δu2 is below 0.001667 (Bonferroni threshold for six directed cross-variable | inconclusive |
| H5 | 2 | hypothesis | The pooled linear conditional coefficient of u2 in Δu3 is positive and nonzero, replicating H3 using the recording-wise block-bootstrap procedure. · predicts: A block-bootstrap two-sided p-value for the u2 coefficient in Δu3 is below 0.001667 (Bonferroni threshold for six directed cross-variable tes | inconclusive |
| H6 | 2 | hypothesis | The pooled linear conditional coefficient of u2 in Δu1 is positive and nonzero. · predicts: A block-bootstrap two-sided p-value for the u2 coefficient in Δu1 is below 0.001667 (Bonferroni threshold for six directed cross-variable tests). · refines H1 | inconclusive |
| H7 | 2 | hypothesis | The pooled linear conditional coefficient of u1 in Δu3 is nonzero. · predicts: A block-bootstrap two-sided p-value for the u1 coefficient in Δu3 is below 0.001667 (Bonferroni threshold for six directed cross-variable tests). | inconclusive |
| H8 | 2 | hypothesis | The pooled linear conditional coefficient of u3 in Δu1 is nonzero. · predicts: A block-bootstrap two-sided p-value for the u3 coefficient in Δu1 is below 0.001667 (Bonferroni threshold for six directed cross-variable tests). | inconclusive |
| H9 | 2 | hypothesis | The pooled linear conditional coefficient of u3 in Δu2 is nonzero. · predicts: A block-bootstrap two-sided p-value for the u3 coefficient in Δu2 is below 0.001667 (Bonferroni threshold for six directed cross-variable tests). | inconclusive |
| T4 | 2 | test | tests H4 with `screen_boot.py`: beta=0.018250523; centered block-bootstrap p=0.000333222; Bonferroni-adjusted p=0.001999334 | supported |
| T5 | 2 | test | tests H5 with `screen_boot.py`: beta=0.009604272; centered block-bootstrap p=0.000333222; Bonferroni-adjusted p=0.001999334 | supported |
| T6 | 2 | test | tests H6 with `screen_boot.py`: beta=0.003654767; centered block-bootstrap p=0.069643452; Bonferroni-adjusted p=0.417860713 | inconclusive |
| T7 | 2 | test | tests H7 with `screen_boot.py`: beta=-0.000796285; centered block-bootstrap p=0.651449517; Bonferroni-adjusted p=1 | inconclusive |
| T8 | 2 | test | tests H8 with `screen_boot.py`: beta=0.000976375; centered block-bootstrap p=0.798400533; Bonferroni-adjusted p=1 | inconclusive |
| T9 | 2 | test | tests H9 with `screen_boot.py`: beta=-0.003513984; centered block-bootstrap p=0.276241253; Bonferroni-adjusted p=1 | inconclusive |
| D2 | 2 | decision | Reassessed graph claims as predictive rather than direct: the bootstrap regressions condition on the observed variables and handle some temporal dependence, but cannot eliminate unobserved common causes. H4/H5 independently replicate H2/H3; the other cross-direction screens were inconclusive, not ev | inconclusive |

Sessions: [s01](20261205-214358-study-common-cause-structured-0.4-46370-c011-direct-r3/s01.md) · [s02](20261205-214358-study-common-cause-structured-0.4-46370-c011-direct-r3/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

## What was learned
- Reported train/validation data thoroughly with `report.py`: 3×2500 training and 2×2500 validation samples, no missing values, dt=0.1, dimensionless quantities. Strong level autocorrelation makes level correlations a poor causal screen.
- First differences are much noisier than the state trajectories; the increments are mostly unpredictable. The pooled linear conditional-increment model scores R²≈0.01335 on training and 0.01240 on validation, barely above the no-change model and matching the supplied VAR reference.
- Higher polynomial terms overfit: quadratic/cubic validation R² were ≈0.0095/0.0058. Linear is the safer forecast model.
- In `test_edges.py`, circular moving-block bootstrap (block length 100 samples) produced adjusted CIs for conditional slopes. u1→Δu2: beta .01825, 99.667% interval [.01397,.02325]; u2→Δu3: beta .00960, interval [.00426,.01473]. Both are supported predictive associations (H2/H3), not proof of direct edges: a latent common cause remains plausible. u2→Δu1 beta .00365 had interval [-.00107,.00967] and was inconclusive (H1).
- Smoothing trends can give a different impression from raw one-step regression; don't treat it as causal proof or use it to override independent held-out prediction without a specifically justified measurement/noise model.
- The fitted linear dynamics are mild and passed the truth-free rollout/stability check. Validation R² was exactly at the stated VAR(1) reference after rounding. Submission #1 score 0.0125.

## What to try next
- Use the next episode's brief and notebook/submission state; don't assume it is the same dataset or restart blindly.
- If continuing this system, test cross-direction slopes and conditional predictive effects with an explicitly preregistered block bootstrap or held-out recordings, and assess sensitivity to block length. Distinguish a reliably nonzero small effect from a practically useful forecast gain.
- Explore measurement-error/latent-driver possibilities and lagged or smoothed models, but identify them as alternative explanations unless a test can separate them. The current evidence cannot establish direct causation.
- Keep the linear model as a baseline; compare any alternative on held-out data and use `check` before another submission.
```
