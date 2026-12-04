# Study: ev · `20261204-132712-study-ev-structured-0.2-70754-c002-five-systems-r1`

Experiment E007 · harness agent-study 0.2.1 · model `gpt-6-luna` · 2 episodes · $0.0520 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.562 | – | 0.127 |
| Granger (graph) · VAR(1) (model) | 0.708 | – | 0.093 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.132 | 0.127 | 0.562 | – | One-step changes are modeled by targetwise ridge polynomial functions of the current observed state, fitted to within-recording transitions. The best evidenced causal relationship is current_a -> voltage_v; current signi |
| 2 | 2 | 0.132 | 0.127 | 0.562 | – | The one-step predictor uses the established targetwise polynomial-ridge Δ-state fits, trained on within-recording transitions with the previously validated feature subsets and regularization; the graph conservatively ass |

## Discovery trace (lab notebook)

2 observations, 3 hypotheses (2 supported, 1 refuted), 6 tests, 2 decisions; 251 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 151,414 rows across 242 drives; validation 59,448 across 81. State scales are very different. Speed/current/voltage have appreciable one-step variability; SOC/OAT/heater/AC are highly persistent (zero-difference fractions about 0.970/0.987/0.993/0.982). Per-drive differencing is essential. | inconclusive |
| H1 | 1 | hypothesis | Targetwise polynomial ridge models of the current state, using the playbook's per-target feature subsets/degrees/regularization, predict one-step changes better than a linear VAR(1) in recording-grouped held-out drives; most signal is for speed/current/voltage. · predicts: Five-fold grouped CV mean  | inconclusive |
| T1 | 1 | test | tests H1 with `experiment.py`: The exact playbook polynomial configuration scored validation per target [0.53785, 0.08740, 0.27453, 0.00490, 0.00180, 0.01026, 0.00443], mean 0.13159, versus linear VAR 0.09706. Across five recording-group folds, average of per-fold/per-target R² was 0.07283; speed/cu | supported |
| H2 | 1 | hypothesis | Battery current directly affects terminal voltage on the next second (with higher signed current yielding higher terminal voltage), consistent with positive current_a -> voltage_v. · predicts: Adding current_a to a model of Δvoltage conditioned on the other contemporaneous measured state variables w | inconclusive |
| T2 | 1 | test | tests H2 with `edge_test.py`: Five-fold drive-heldout pooled Δvoltage R² rose from 0.02713 (state excluding current) to 0.17943 including current, increment +0.15230. Current partial slope was positive in every fold (0.02188, 0.02744, 0.02365, 0.02665, 0.02725 V/A); full-data slope 0.02522 V/A. | supported |
| D1 | 1 | decision | Use the tested polynomial ridge predictor for one-step accuracy, but keep the causal graph deliberately sparse: the only direct edge asserted is current_a -> voltage_v, which has a large, stable conditional held-out effect. Do not convert predictive dependencies involving speed, SOC, thermal control | inconclusive |
| T3 | 1 | test | tests H1 with `verify_artifacts.py`: Validation target R² was [0.53785, 0.08740, 0.27453, 0.00490, 0.00180, 0.01026, 0.00443], mean 0.13159. The expanded equations.json agrees with model.py derivatives on 100 validation transitions to maximum absolute error 1.1e-10 (and ≤2e-11 for all other targets) | supported |
| O2 | 2 | observation | Episode 2 uses 151,414 training rows across 242 drives and 59,448 validation rows across 81; recordings must be differenced independently. The prior checked model remains in the workspace and its reported validation mean change-R² was 0.13159 (speed 0.538, current 0.087, voltage 0.275; remaining fou | inconclusive |
| H3 | 2 | hypothesis | The prior polynomial predictor's regularization/order for the high-skill speed, current, and voltage changes is not fully tuned; choosing degree and ridge strength by grouped out-of-drive prediction can improve on its score without sacrificing generalization. · predicts: Across five held-out-recordi | inconclusive |
| T4 | 2 | test | tests H3 with `tune.py`: Five-fold held-out-recording pooled R² for baseline settings versus best grid settings: speed (degree 4, alpha 300) 0.55235 versus degree 3, alpha 300 at 0.55703; current (degree 3, alpha 1) 0.06625 versus degree 4, alpha 1000 at 0.09101; voltage (degree 3, alpha 1) 0.24023  | supported |
| T5 | 2 | test | tests H3 with `verify_artifacts.py`: Models using the CV-selected speed/current/voltage settings (degree/alpha 3/300, 4/1000, 3/1000) achieved validation per-target R² [0.53378, 0.08214, 0.26600, 0.00490, 0.00180, 0.01026, 0.00443], mean 0.12904. This is below the prior settings' validation mean 0.1 | refuted |
| D2 | 2 | decision | Although grouped CV favored more flexible/less-regularized settings for the three predictive targets, that change reduced every one of their validation R² values and lowered the mean from 0.13159 to 0.12904. Revert to the established settings rather than optimize away from the cross-drive validation | inconclusive |
| T6 | 2 | test | tests H1 with `verify_artifacts.py`: Restored playbook settings reproduce validation target R² [0.53785, 0.08740, 0.27453, 0.00490, 0.00180, 0.01026, 0.00443], mean 0.131595. equation expansions match model.py predictions on validation derivatives to maximum absolute error 1.1e-10. | supported |

Sessions: [s01](20261204-132712-study-ev-structured-0.2-70754-c002-five-systems-r1/s01.md) · [s02](20261204-132712-study-ev-structured-0.2-70754-c002-five-systems-r1/s02.md)

## The agent's notes at the end

```
# Notes

Episode 1 reproduced the prior polynomial ridge model (validation mean Δ R² 0.131595, vs linear VAR 0.09706) with per-drive transitions. One robust edge test: current_a -> voltage_v, conditioned grouped-fold Δvoltage R² .0271 to .1794, positive slope in each fold. Expanded equation JSON checked against inference to ~1e-10. Graph should remain conservative; weak auxiliary outputs near chance. See playbook addendum and experiment.py / edge_test.py.
Next: reuse the checked polynomial specification as the accuracy benchmark; explore robust/additive spline or lower-complexity speed/current/voltage models with whole-recording CV. For causal edges, test one predictor increment at a time in grouped heldout folds, controlling the other measured state, and be cautious with tiny Δ targets; avoid inferring causality from raw correlations or predictive accuracy alone. Do not spend a submission on a model that only changes the graph without likely improving the one-step score.

Episode 2: Grid tuning by five-fold recording CV (degrees 2–4, ridge alphas) chose more flexible current and lower-degree speed settings, with pooled CV gains for speed/current/voltage. These choices failed on the separate validation drives: mean R² .12904 vs baseline .13159, with all three signal targets worse. Reverted and resubmitted the baseline; score remained .1316. Do not trust hyperparameter selection on modest numbers of drives without nested/group-level validation or stability checks. Baseline graph edge current_a -> voltage_v remains the only asserted edge. `tune.py` is experiment trace; artifacts are the validated baseline.
```
