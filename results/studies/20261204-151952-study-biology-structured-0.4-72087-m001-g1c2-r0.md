# Study: biology · `20261204-151952-study-biology-structured-0.4-72087-m001-g1c2-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0488 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1995190, Requested 14563. Please try again in 293ms. Visit

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| agent | no valid submission | – | – |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (1 open, 4 supported, 2 refuted), 6 tests, 1 decisions; 196 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 3 separate 21-point recordings (63 rows); validation has 1 recording (21 points). Every within-recording interval is 50 time units, matching the brief. Ten normalized-expression columns, no missing values. Training expression ranges vary by gene (G1 0.065–0.829; G2 0.00002–0.189; G3 0.1 | inconclusive |
| H1 | 1 | hypothesis | At least one of G7, G8, or G9 has a nonzero direct linear conditional effect on the next-step change in G3, after conditioning on current levels of the other genes (including G3), recording fixed effects, and linear/quadratic time trend. · predicts: The joint three-coefficient Wald test on the three | inconclusive |
| H2 | 1 | hypothesis | The intervention-withdrawal interval (t=500 to 550) has the largest mean absolute expression change across the 10 genes and 3 training recordings, compared with other observed intervals. · predicts: The withdrawal-interval rank is 20 of 20; the registered rank statistic must be >19 to support this m | inconclusive |
| H3 | 1 | hypothesis | G7 has a positive direct linear conditional effect on the next-step change in G3, controlling all ten current gene levels, recording intercepts and a quadratic time trend. · predicts: The two-sided HAC Wald p-value for coefficient G7 in the G3-change regression, multiplied by 90 and capped at 1 to B | inconclusive |
| H4 | 1 | hypothesis | G1 has a positive direct linear conditional effect on the next-step change in G4, controlling all ten current gene levels, recording intercepts and a quadratic time trend. · predicts: The two-sided lag-2 HAC p-value for the G1 coefficient in the G4-change model, Bonferroni-adjusted across all 90 ord | inconclusive |
| H5 | 1 | hypothesis | A ridge-linear state-to-change model using all ten current gene levels predicts held-out-recording changes better than persistence on training recordings. · predicts: Mean leave-one-recording-out R² of predicted changes across genes exceeds 0, relative to the persistence baseline R² of 0. | inconclusive |
| H6 | 1 | hypothesis | G1 has a negative direct linear conditional effect on next-step ΔG5, controlling all ten current gene levels, recording intercepts and quadratic time trend. · predicts: The coefficient is negative and its two-sided lag-2 HAC p-value Bonferroni-adjusted across the 90 ordered nonself pairs is below 0. | inconclusive |
| T1 | 1 | test | tests H3 with `test_h3.py`: G7 coefficient for ΔG3 = 0.2964209815903178; lag-2 HAC SE = 0.06294700305793545; raw two-sided p=2.4886632428755443e-06; Bonferroni p over 90 ordered nonself edges = 0.000223979691858799; 90 pairs tested. | supported |
| D1 | 2 | decision | Episode 2 plan: preserve the carried ledger rather than reset. Distinguish training-only conditional-linear evidence (H3 G7→G3) from untested confirmation, and carry forward H1/H2/H4/H5/H6 plus the 85 largely unexamined pairs. Before any model tuning, test the separate temporal/intervention-withdraw | inconclusive |
| T2 | 2 | test | tests H2 with `test_h2.py`: withdrawal_mean_abs_change=0.10886332333333334; mean_all_intervals=0.06807438383333334; rank=20 of 20; intervals ordered within each recording, never across boundaries. | supported |
| T3 | 2 | test | tests H1 with `test_h1.py`: Wald_chi2=23.315183247069466, df=3, p=3.471250491784876e-05. The joint test concerns at least one nonzero direct linear coefficient among G7,G8,G9→ΔG3, not every edge. | supported |
| T4 | 2 | test | tests H4 with `test_h4.py`: G1 coefficient for ΔG4=0.16050773332926743; HAC SE=0.07065443254806089; raw p=0.02310287499438603; Bonferroni p over 90 nonself pairs=1.0. | refuted |
| T5 | 2 | test | tests H6 with `test_h6.py`: G1 coefficient for ΔG5=-0.46376597972425804; HAC SE=0.06824295605418865; raw p=1.0770765776647956e-11; Bonferroni p over 90 nonself pairs=9.69368919898316e-10. | supported |
| T6 | 2 | test | tests H5 with `test_h5.py`: mean leave-one-recording-out change R²=-0.5410997181902951, compared with persistence R²=0; substantial per-gene/fold variation, including minimum -8.56885748753646. | refuted |
| H7 | 2 | hypothesis | A nonlinear G1^2 term has a nonzero direct conditional association with next-step ΔG5 after controlling current levels, recording indicators and quadratic time, beyond the linear conditional effect already registered for G1→G5. · predicts: The two-sided Bartlett-HAC lag-2 p-value for G1^2 in the aug | inconclusive |

Sessions: [s01](20261204-151952-study-biology-structured-0.4-72087-m001-g1c2-r0/s01.md) · [s02](20261204-151952-study-biology-structured-0.4-72087-m001-g1c2-r0/s02.md)

## The agent's notes at the end

```
/G9→G3) and H3 individual. H3 is recorded supported: coefficient +0.2964 for ΔG3, HAC(2) SE 0.06295, normal two-sided p 2.49e-6, Bonferroni p=0.000224 over 90 nonself pairs; conditional on all current gene levels, recording intercepts, quadratic time. It is statistical direct conditional-linear evidence on training, not independent confirmation or proof free of hidden confounding. H1's executed but not notebook-recorded script output: group Wald χ²=23.315, df=3, p=3.47e-5. In next episode re-run/record H1 if useful; group supports at least one, not all three.
- G1→G4: H4 hypothesis recorded, but its test result was not recorded before episode end. Executed script output coefficient +0.1605, HAC SE 0.07065, raw p=0.0231, Bonferroni p=1.0; this does NOT pass the pre-registered adjusted criterion and does NOT establish absence. Strong raw lag association is not enough for a direct edge.
- G1→G5: H6 registered, test result not notebook-recorded. Executed output coefficient −0.4638, HAC SE 0.06824, raw p=1.08e-11, Bonferroni p=9.69e-10. Re-run and record before relying on it; this was a prespecified conditional test controlling states/recording/time.
- Intervention-withdrawal driver class: H2 registered, not formally recorded as a test. `test_h2.py` reports the mean |Δ| across all genes/recordings at 500→550 is 0.10886, rank 20/20 among intervals (overall mean 0.06807). It is a network-level timed magnitude response, not a gene-to-gene edge or a randomized causal test. Re-run/record if desired.
- General prediction: H5 registered but its result not notebook-recorded. `test_h5.py` gives fixed-alpha ridge LOO-by-recording mean change R² −0.541 (persistence is 0); very poor in one fold/gene. Re-run/record if needed; avoid assuming the broad linear model generalizes.
- Other 86 ordered nonself edges remain untested as conditional direct effects. Rank provisionally via screening but do not state absences. Raw lag correlations are confounded by shared dynamics and recording/time structure.

## Next episode priorities
1. Carry forward and formally record/reconfirm H1, H2, H4, H5, H6 as useful, noting existing results are exploratory/unrecorded. First investigate the alternative driver branch G1→G5 and distinguish it from raw correlation-only G1→G4; do not overfocus on a single target.
2. Seek independent or recording-held-out direction checks for G7→G3/G1→G5; sample size is tiny, and validation is one recording only. Be explicit about power and conditional model assumptions.
3. Run `check` on current files. Current graph has only recorded-supported G7→G3. Equations/model use an intentionally tiny G7 term, not a validated coefficient; reconcile the edge/equation magnitude with the direct regression, check stability/rollout, and compare persistence. Fix instability/poor rollout before submission where feasible.
4. Then submit, cite only supported notebook hypotheses. Untested pairs should be present/ranked provisionally unless absence has actually been tested.
```
