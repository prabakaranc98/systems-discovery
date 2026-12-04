# Study: biology · `20261204-151952-study-biology-structured-0.4-72097-m001-g1c1-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0524 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1986325, Requested 16325. Please try again in 80ms. Visit 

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

1 observations, 6 hypotheses (3 supported, 3 inconclusive), 6 tests, 2 decisions; 190 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report: train 63 rows (3 recordings × 21, t=0..1000 s, 50-s interval), validation 21 (1 × 21); no missing values. Script prints exact per-gene ranges, within-recording lag-1 autocorrelation and pooled lag state-to-next-change correlation matrix. Train autocorrelations range .091–.894; validatio | inconclusive |
| H1 | 1 | hypothesis | At least one of the 90 cross-gene linear conditional associations (source G_j predicting next-step change in target G_i, j≠i) is nonzero in the pooled training trajectories, conditional on all 10 current expressions, recording fixed effects, linear time, and a pre-/post-perturbation indicator. This  | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: max_abs_t=4.84934704 df=45 winner=G1->G5 unadjusted_p=1.5165246e-05 threshold=3.71096804; top alternative G7->G3 /t/=4.133452 (uncorrected p=.000154). | supported |
| H2 | 1 | hypothesis | At least one gene has a nonzero linear self-feedback association with its next-step change, conditional on all other current gene expressions, recording, linear time and perturbation phase in training. · predicts: The maximum absolute self-coefficient t statistic across 10 targets exceeds the Bonfer | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: max_abs_t=6.71381289, gene=G3 (signed t=-6.7138), df=45, threshold=2.95207913; nine of ten self coefficients had negative t statistics. | supported |
| H3 | 1 | hypothesis | The training-screened candidate G1→G5 has a nonzero linear conditional association with next-step G5 change in the independent validation trajectory, controlling all current genes, scaled time and perturbation phase. G1→G5 is candidate from the family-wise scan, so this is independent-recording conf | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: validation /t/=0.73602384 (positive coefficient .0468250), df=7, two-sided p=.485643, threshold=2.36462425. | inconclusive |
| D1 | 1 | decision | Coverage so far: cross-gene class has a family-wise group association result, not individual edges. Self-feedback class also has at least one conditional self association. Candidate G1→G5 did not independently confirm in validation; leave its individual existence unresolved. Next prioritize robust l | inconclusive |
| H4 | 2 | hypothesis | At least one cross-gene squared-expression term is conditionally associated with next-step change, beyond the full current linear state, recording, time and perturbation-phase controls; this is a screen for a nonlinear driver class, not proof of direct regulation. · predicts: The maximum absolute t  | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: max_abs_t=5.78964883; edge=G8->G6; signed_t=5.78964883; family=90; threshold=3.9; n=60 | supported |
| H5 | 2 | hypothesis | The training-selected nonlinear conditional association G8^2→next-step change in G6 is present in the independent validation recording, conditional on all current genes and recording-available time/perturbation-phase terms. · predicts: The two-sided absolute t statistic for standardized G8^2 in the  | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: abs_t=0.87817947; signed_t=-0.87817947; df=6; threshold=2.447; n=20 | inconclusive |
| H6 | 2 | hypothesis | The training-screened linear conditional association G7→next-step change G3 reproduces in the independent validation recording, conditional on all current expressions, time and perturbation phase. · predicts: The absolute t statistic for the G7 coefficient in validation ΔG3 exceeds the two-sided 5%  | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: abs_t=0.81008004; signed_t=0.81008004; df=7; threshold=2.365; n=20 | inconclusive |
| D2 | 2 | decision | Episode 2 coverage adds the cross-gene nonlinear squared-state class: H4 supports at least one training conditional association only (selected maximum G8² term), while H5 fails to confirm that specific effect in validation and remains inconclusive. H6 likewise does not confirm the training candidate | inconclusive |

Sessions: [s01](20261204-151952-study-biology-structured-0.4-72097-m001-g1c1-r1/s01.md) · [s02](20261204-151952-study-biology-structured-0.4-72097-m001-g1c1-r1/s02.md)

## The agent's notes at the end

```
ng lag-1 autocorrelation and state-to-next-change correlation. No missing values; 50 s sampling. Do not concatenate transitions across recording boundaries. Validation has one trajectory and can only be a low-powered independent confirmation.

## Tested evidence and ledger
- H1 supported: a family-wise Bonferroni OLS scan found at least one nonzero cross-gene conditional linear association. Controls: all ten current expressions, recording indicators, linear time and t<500 indicator. Max |t|=4.849, G1→G5; next G7→G3 |t|=4.133. This is group-level evidence and OLS conditional association, not proof of either direct causal edge. 90 tests, nominal iid model; residual autocorrelation/latent perturbations remain.
- H2 supported: at least one conditional self association; max |t|=6.714 for G3; nine of ten diagonal t signs were negative. Bonferroni across 10. Does not assert every self loop is causal.
- H3 inconclusive: independent validation test for G1→G5 gave t=.736, p=.486, df=7. This does not establish absence, but fails to confirm the training-selected candidate.
- No individual pairwise absence was tested. Graph file was initialized with all 100 ordered pairs, ranked by training conditional coefficient t statistics; all edge rankings are provisional. Do not omit edges except after an actual pairwise absence test.

## Model status
A self-only ridge predictor was evaluated with leave-one-recording-out pooled change R²: lambda 0=-.4126; .1=-.0459; 1=.0683; 5=.0265; 10=.0152; 25=.0065; 50=.0032. `model.py` currently uses lambda=5 self-only ridge (coefficients stored) and equations.json expresses per-50-s changes as derivatives by dividing by 50. It is a conservative predictive model, not a causal discovery claim. These CV scores were exploratory, not entered as a registered hypothesis. It was not checked by the harness, not submitted, and not scored on validation before episode ended. The first generated model had invalid `array(...)` literals; it was fixed to nested Python lists. Confirm it imports and `predict` gives same shape.

## Unresolved / next agenda
1. Test other driver classes/branches with multiplicity-aware inference, not just self and cross-gene pooled groups. Try intervention-onset/removal comparisons if recordings correspond to distinguishable perturbations; metadata currently only has recording IDs.
2. Carry forward G1→G5 and G7→G3 as candidates, not decided edges; use unused recordings/robust method, control temporal dependence, and distinguish direct from indirect effects.
3. Test individual pair presences/absences with explicit FWER control and independent/recording-held-out checks. A group result does not identify its members.
4. Run `check` on model/equations/graph. Inspect multi-step rollout, push stability, term count, coverage. Compare persistence and mean-reverting baselines; revise if needed.
5. Complete submission and cite only supported hypotheses (H1/H2; qualify these as associations). No submission was made this episode.
```
