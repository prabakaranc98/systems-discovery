# Study: lorenz3 · `20261204-153338-study-lorenz3-structured-0.4-32483-m001-gen-1-test-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0357 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1987056, Requested 13203. Please try again in 8ms. Visit h

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| agent | no valid submission | – | – |
| Granger (graph) · VAR(1) (model) | 0.800 | – | 0.487 |
| SINDy (equations, model) | – | 100% / 12% | 0.996 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (6 supported), 6 tests, 0 decisions; 142 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 3 independent recordings × 2500 samples; validation 2 × 2500. All fields complete; nominal dt=0.02, state quantities dimensionless. Train ranges: z1 [-18.2103,18.1959], z2 [-24.2926,24.4612], z3 [5.7491,45.4873]. Lag-1 autocorrelations are high (~.994,.989,.983), and raw lagged correlat | inconclusive |
| H1 | 1 | hypothesis | At least one of z1→z2 or z3→z2 has a direct conditional effect on the z2 flow, with z1 and z2 controlled and the candidate Lorenz-style interaction z1*z3 included; at least one effect replicates in a recording not used for screening. · predicts: On recording 2, at least one pre-specified coefficient | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Independent confirmation recording 2: n=2499 transitions. Coefficients [constant,z1,z2,z1*z3]=[0.100548,31.876815,-3.025929,-1.069248]; HAC SE=[0.17929,0.14684,0.05674,0.003661]. p(z1 coefficient)=0, p(z1*z3 coefficient)=0 numerically (underflow), min p=0, Bonferroni adju | supported |
| H2 | 1 | hypothesis | z2 has a direct conditional effect on the z1 flow, after controlling for z1, in the pre-specified linear flow model. · predicts: The z2 coefficient in d(z1)/dt regressed on [1,z1,z2], estimated on training recording 2, is nonzero with HAC p<0.05. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Recording 2: coefficients [constant,z1,z2]=[-0.038750,-10.167989,9.925837]; HAC SE=[0.210133,0.033801,0.024516]; t(z2)=404.867, p=0 numerically underflowed. | supported |
| H3 | 1 | hypothesis | At least one of z1→z3 and z2→z3 has a direct conditional effect on the z3 flow through the pre-specified z1*z2 term, controlling for z3; confirmation is in a recording not used for screening. · predicts: The coefficient of z1*z2 in d(z3)/dt, conditional on z3 and a constant, differs from zero in rec | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Recording 2 n=2499: [constant,z3,z1*z2]=[18.066877,-3.391908,0.988917]; HAC SE=[0.872965,0.028392,0.002253]; interaction t=438.956, p=0 underflowed. | supported |
| H4 | 1 | hypothesis | In the additive linear z1-flow model conditional on z1 and z2, the direct z3 coefficient is practically small (magnitude below 0.1 derivative units per z3 unit); this is a narrow magnitude claim, not proof of no nonlinear z3 influence. · predicts: A 90% HAC confidence interval for the z3 coefficient | inconclusive |
| T4 | 1 | test | tests H4 with `test_h4.py`: Recording 2 coefficients [const,z1,z2,z3]=[0.414480,-10.166773,9.924850,-0.018928]; z3 HAC SE=.033367 and 90% CI=[-0.073832,0.035976], whose maximum absolute endpoint=.073832. | supported |
| H5 | 2 | hypothesis | At least one z3-modulated interaction (z1*z3 or z2*z3) has a direct conditional effect on the z1 flow, beyond an intercept and additive z1,z2,z3 terms, in the specified polynomial flow model. · predicts: On independent training recording 1, the HAC joint Wald p-value for the two interaction coeffici | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: Recording 1 interaction coefficients [z1*z3,z2*z3]=[-0.076808,-0.0075795]; HAC covariance [[1.3165e-05,-9.781e-06],[-9.781e-06,7.939e-06]]. Joint Wald chi-square=6674.6469 (df=2), p-value=0.0 at printed precision. | supported |
| H6 | 2 | hypothesis | The z3-modulated interaction group in the z1 flow (at least one of z1*z3 or z2*z3) also has a conditional effect in training recording 0, replicating H5 on a separate run. · predicts: The joint HAC Wald p-value for these two interaction coefficients in the same controlled polynomial flow model is be | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: On recording 0, interaction coefficients [z1*z3,z2*z3]=[-0.0828003,-0.0067285]; HAC joint Wald chi-square=4513.5686 (df=2), p-value=0.0 at printed precision. | supported |

Sessions: [s01](20261204-153338-study-lorenz3-structured-0.4-32483-m001-gen-1-test-r1/s01.md) · [s02](20261204-153338-study-lorenz3-structured-0.4-32483-m001-gen-1-test-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 handoff

## Data and coverage ledger
Three independent training recordings and two validation recordings, each 2500 points at dt=0.02; all fields complete. States dimensionless; high lag-1 autocorrelation (roughly .994, .989, .983). Raw lagged z1/z2 associations were screening only. Script: report.py.

## Tested evidence
- H1: In z2 flow, at least one of z1 main effect or z3-modulated z1*z3 effect exists, conditioning on z1,z2 in the specified candidate equation. Supported on training recording 2, independent of screening recordings 0-1: coefficients 31.88 and -1.069, HAC lag 50; both p-values numerically underflowed to zero. Group test alone does not formally decide each edge.
- H2: z2→z1 conditional linear flow effect, controlling z1. Supported in confirmation recording 2: coefficient 9.926, HAC SE .0245, t=404.9, p underflowed to zero.
- H3: z1*z2 term in z3 flow conditional on z3. Supported in recording 2: coefficient .989, HAC SE .00225, t=439.0. This is an interaction/group effect and does NOT identify z1→z3 and z2→z3 separately.
- H4: magnitude/equivalence result only: additive linear z3 coefficient in z1 flow, controlling z1,z2, has HAC 90% CI [-.0738,.0360], inside ±.1. This does not establish a general z3↛z1 nonedge.

HAC/serial dependence treatment and an independent recording reduce (but do not eliminate) spurious certainty: single confirmatory trajectory, model form and measurement/finite-difference noise remain concerns. Tests have not ruled out nonlinear alternatives. Do not claim undecided graph absences.

## Model and check
Equations are compact polynomial forward-difference fits, Euler dt=.02. Training check: one-step change R²=.988, 10-step=.986; push 1 SD max move=1.10 data ranges, push 3 SD=1.58 ranges. Nine terms, all six ordered cross-pairs included in graph. Fit to validation transitions using train coefficients was ~.985-.990 by variable in exploratory diagnostic (not a causal check). z3 intercept/linear terms may be poorly separately identified on the attractor. No submission yet.

## Next tests / agenda
First investigate branches not decided here: z1 vs z2 separate conditional effects on z3; separately confirm z1→z2 and z3→z2 with multiple-testing control; test z3→z1 nonlinear functional alternatives. Use held-out recordings or robust block/HAC methods, pre-register thresholds and report direct conditional effects vs predictive associations. Then improve equation fit only after branch coverage, examine equation coefficient stability by recording, push behavior, multi-step rollouts, and simple baselines. Before final submission update graph conservatively: H3 cannot justify both z1→z3 and z2→z3 individually; H1 group likewise should not automatically be promoted to both edges.
```
