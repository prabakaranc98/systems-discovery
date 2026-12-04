# Study: chain3 · `20261204-152744-study-chain3-structured-0.4-5042-m001-g2c1-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0412 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 38% / 25% | 0.169 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.165 |
| SINDy (equations, model) | – | 100% / 14% | 0.168 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.259 | 0.169 | 1.000 | 38% / 25% | The dynamics are approximately generalized Lotka–Volterra: each derivative is a state times a linear rate function of all three states. Supported tests provide evidence for s2→s1 (H1) and s2→s3 (H4); the remaining screen |
| 2 | 2 | 0.259 | 0.169 | 1.000 | 38% / 25% | Dynamics are well approximated by a generalized Lotka–Volterra model: each state derivative is the state multiplied by a linear rate function of the three current states. The recording-level tests support s2→s1 and s2→s3 |
| 3 | 2 | 0.259 | 0.169 | 1.000 | 38% / 25% | Same pooled GLV model as the prior submission. The leading causal evidence is s2→s1 and s2→s3 (H1, H4); the remaining cross-pairs are retained and ranked as uncertain screening candidates, not asserted absent. Quadratic  |

## Discovery trace (lab notebook)

1 observations, 9 hypotheses (2 open, 2 supported, 5 refuted), 7 tests, 2 decisions; 164 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | rows 7500 recordings 3 variables ['s1', 's2', 's3'] units dimensionless; dt=0.1
recording 0 n 2500 t 0.0 249.9
s1 range 1.40469 3.52944 missing 0 lag1_ac 0.988
s2 range 0.33188 1.76529 missing 0 lag1_ac 0.9778
s3 range 0.95802 2.58649 missing 0 lag1_ac 0.9863
lagged corr state(t) -> delta(t+1) rows  | inconclusive |
| H1 | 1 | hypothesis | s2 directly influences s1 in a generalized Lotka–Volterra rate law: after conditioning on other states, the coefficient of s2 in Δs1/s1 is nonzero and stable across independent recordings. · predicts: The two-sided t-test of the three per-recording conditional GLV coefficients has p<0.01/6 (Bonferro | inconclusive |
| T1 | 1 | test | tests H1 with `test_s2_s1.py`: coefficients -0.528249339 -0.49512651 -0.463104688; mean -0.495493512 t -26.3468777 df 2 p 0.00143748878 | supported |
| H2 | 1 | hypothesis | s1 directly influences s2 in a GLV rate law, conditional on other states. · predicts: The two-sided t-test across three recording-level coefficients of s1 in Δs2/(0.1*s2) has p<0.0016667 (Bonferroni correction for six edges). | inconclusive |
| H3 | 1 | hypothesis | s2 directly influences s3 in a GLV rate law, conditional on other states. · predicts: The two-sided t-test across three recording-level coefficients of s2 in Δs3/(0.1*s3) has p<0.0016667 (Bonferroni correction for six edges). | inconclusive |
| H4 | 1 | hypothesis | s2 directly influences s3 in a GLV rate law, conditional on other states. · predicts: The two-sided t-test across three recording-level coefficients of s2 in Δs3/(0.1*s3) has p<0.0016667 (Bonferroni correction for six edges). | inconclusive |
| H5 | 1 | hypothesis | s3 directly influences s2 in a GLV rate law, conditional on other states. · predicts: The two-sided t-test across three recording-level coefficients of s3 in Δs2/(0.1*s2) has p<0.0016667 (Bonferroni correction for six edges). | inconclusive |
| T2 | 1 | test | tests H2 with `test_glv_screen.py`: s1->s2 coefs 0.494758433 0.516970355 0.579643067 mean 0.530457285 t 20.8717839 p 0.00228764484 | refuted |
| T3 | 1 | test | tests H4 with `test_glv_screen.py`: s2->s3 coefs 0.315121545 0.300095487 0.303273634 mean 0.306163556 t 66.9650218 p 0.000222924977 | supported |
| H6 | 2 | hypothesis | s3 directly influences s2 in the GLV rate law conditional on s1 and s2's own state. · predicts: In each training recording, the coefficient of s3 in Δs2/(0.1·s2), regressed on an intercept and all current states, estimates the direct effect; the two-sided recording-level t-test p-value is below 0.00 | inconclusive |
| T4 | 2 | test | tests H6 with `test_s3_s2.py`: coefficients -0.432334263 -0.379645117 -0.436585072; mean -0.416188151 t -22.7267795 df 2 p 0.00193047949 | refuted |
| H7 | 2 | hypothesis | s1 directly influences s3 in the GLV rate law conditional on the other current states. · predicts: The s1 coefficient in per-recording regressions of Δs3/(0.1·s3) on intercept and all states has a two-sided run-level t-test p-value below 0.0016667. | inconclusive |
| H8 | 2 | hypothesis | s3 directly influences s1 in the GLV rate law conditional on the other current states. · predicts: The s3 coefficient in per-recording regressions of Δs1/(0.1·s1) on intercept and all states has a two-sided run-level t-test p-value below 0.0016667. | inconclusive |
| T5 | 2 | test | tests H7 with `test_unresolved_edges.py`: s1→s3 coefficients 0.0235939553, -0.00434122746, 0.00838894409; mean 0.00921389064 t 1.14107661 df 2 p 0.372053569 | refuted |
| T6 | 2 | test | tests H8 with `test_unresolved_edges.py`: s3→s1 coefficients 0.0196471417, 0.0113649846, 0.0161030488; mean 0.0157050584 t 6.54617485 df 2 p 0.0225495904 | refuted |
| D1 | 2 | decision | Continue from the supported GLV structure rather than treating failed significance cutoffs as non-edges: the unresolved-edge and s3→s2 coefficients miss the strict cutoff despite coherent nonzero estimates. First check the existing pooled GLV model for rollout/stability, then compare a modest nonlin | inconclusive |
| H9 | 2 | hypothesis | A quadratic extension of the pooled GLV rate model predicts held-out recording changes better than the linear-rate GLV model. · predicts: Leave-one-recording-out mean change R² across variables is higher for degree-2 polynomial state terms than for degree-1 terms. | inconclusive |
| T7 | 2 | test | tests H9 with `compare_poly_cv.py`: degree1 mean R² 0.1889824085; degree2 mean R² 0.188199757; quadratic-minus-linear difference -0.000782651532. Fold/variable R² are printed by script. | refuted |
| D2 | 2 | decision | Retain the original pooled GLV equations and model: its second validation submission reproduced R² 0.2586, and the check found 10-step rollout R² 0.628 with modest push responses. Do not add quadratic terms; leave-one-recording-out CV showed a small negative change in mean R². Keep the complete grap | inconclusive |

Sessions: [s01](20261204-152744-study-chain3-structured-0.4-5042-m001-g2c1-r0/s01.md) · [s02](20261204-152744-study-chain3-structured-0.4-5042-m001-g2c1-r0/s02.md)

## The agent's notes at the end

```
, try a second candidate model (e.g. regularized quadratic or nonlinear/lag-aware model) only after train-only check; compare validation via allowed submission if budget permits. Preserve independent recording boundaries and base uncertainty on recordings/blocks, not nominal 7500 transitions.

## Episode 2 update
- Reused the Episode 1 observation report; no data-report redo. Re-tested s3→s2 via independent per-recording GLV regressions: coefficients [-0.4323,-0.3796,-0.4366], two-sided run-level p=.0019305, narrowly above the .0016667 threshold. This fails the registered existence criterion but is emphatically not a tested non-edge.
- Screened remaining pairs with the same conditioning: s1→s3 coefficients [.02359,-.00434,.00839], p=.3721; s3→s1 [.01965,.01136,.01610], p=.02255. Again, the strict cutoff does not establish absence. Graph ranks s3→s2 and s1→s2 as plausible medium-high candidates and s3→s1 above s1→s3.
- Training-only leave-one-recording-out comparison of quadratic GLV rate features vs linear GLV: mean per-variable change R² .18820 vs .18898, difference -.000783. No case for the larger polynomial. `check` on the current GLV gave 1-step train change R² .199, 10-step .628, push of 3 SD moved at most .67 data range; 12 equation terms and all six ordered cross-pairs listed.
- Submitted the same pooled GLV model for Episode 2; validation R² again .2586 (VAR reference .1639). Model and equations are unchanged. Graph scores updated to reflect the screening rank rather than mislabeling failed tests as absent.
- Across the run, the strongest evidence favors s2→s1 and s2→s3. Three recordings are a major inferential limitation for between-run p-values; retain unknown edges as ranked candidates rather than making absence claims.

## End-of-run handoff / next steps
- Final model remains the pooled GLV model in `model.py` and `equations.json`; its two episode-2 submissions returned validation one-step change R²=.2586. Second submission was identical and served only to hand in updated graph rankings; no reason to spend a future submission on a no-op.
- `playbook.md` now has portable Strategy guidance separated from system-specific Findings. Preserve all scripts (`report.py`, GLV screen/tests, `test_s3_s2.py`, `test_unresolved_edges.py`, `compare_poly_cv.py`) and notebook evidence.
- For a future analysis, the main limitation is only three independent training runs. Seek independent recording-level replication or a defensible block/bootstrap method; the near-threshold s3→s2 and s1→s2 effects are unresolved, not negatives. Explore alternative noise-aware/measurement-error or discrete-time models only with run-wise holdout and stability checks. Do not complicate the current equations based on the quadratic result, which was slightly worse in CV.
- Final graph ranks s2→s3 and s2→s1 highest, then s3→s2 and s1→s2, then s3→s1, then s1→s3. All ordered pairs are present in the file as ranked candidates; none of the weak candidates is asserted to be absent.
```
