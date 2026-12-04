# Study: chain3 · `20261204-152033-study-chain3-structured-0.4-72093-m001-g1c1-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0513 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 27% | 0.169 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.165 |
| SINDy (equations, model) | – | 100% / 14% | 0.168 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.246 | 0.169 | 1.000 | 100% / 27% | The most defensible account is a three-state system with four well-replicated observed current-state conditional effects: s2→s1, s1→s2, s3→s2, and s2→s3. These are not experimentally identified intervention causes. Both  |

## Discovery trace (lab notebook)

1 observations, 9 hypotheses (7 supported, 2 inconclusive), 9 tests, 3 decisions; 198 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Script output reports 7500 train rows (3 recordings, each 2500) and 5000 validation rows (2 recordings, each 2500), columns recording,t,s1,s2,s3; dimensionless s variables and nominal dt=0.1. Missing counts all zero. Train variable ranges: s1 [1.06984,3.76316], s2 [0.0762755,2.40953], s3 [0.658411,2 | inconclusive |
| H1 | 1 | hypothesis | In the observed training regime, s2 has a nonzero direct conditional effect on the one-step derivative of s1 beyond s1 and s3, represented by its linear and quadratic interactions in a full degree-2 state polynomial. · predicts: A recording-wise HAC-robust joint Wald test of the s2-containing terms  | inconclusive |
| H2 | 1 | hypothesis | In the observed training regime, s1 has a nonzero direct conditional effect on the derivative of s2 beyond s2 and s3, in the full degree-2 polynomial conditional model. · predicts: Recording-wise HAC joint Wald p for s1 terms is <0.00833. | inconclusive |
| H3 | 1 | hypothesis | In the observed training regime, s3 has a nonzero direct conditional effect on the derivative of s2 beyond s2 and s1, in the full degree-2 polynomial conditional model. · predicts: Recording-wise HAC joint Wald p for s3 terms is <0.00833. | inconclusive |
| H4 | 1 | hypothesis | In the observed training regime, s2 has a nonzero direct conditional effect on the derivative of s3 beyond s3 and s1, in the full degree-2 polynomial conditional model. · predicts: Recording-wise HAC joint Wald p for s2 terms is <0.00833. | inconclusive |
| H5 | 1 | hypothesis | In the observed training regime, s1 has a nonzero direct conditional effect on the derivative of s3 beyond s3 and s2, in the full degree-2 polynomial conditional model. · predicts: Recording-wise HAC joint Wald p for s1 terms is <0.00833. | inconclusive |
| H6 | 1 | hypothesis | In the observed training regime, s3 has a nonzero direct conditional effect on the derivative of s1 beyond s1 and s2, in the full degree-2 polynomial conditional model. · predicts: Recording-wise HAC joint Wald p for s3 terms is <0.00833. | inconclusive |
| T1 | 1 | test | tests H1 with `conditional_tests.py`: s2->s1 Wald=3742.49453 df=4 p=0 | supported |
| T2 | 1 | test | tests H2 with `conditional_tests.py`: s1->s2 Wald=1283.60776 df=4 p=1.1917793907e-276 | supported |
| T3 | 1 | test | tests H3 with `conditional_tests.py`: s3->s2 Wald=676.780669 df=4 p=3.7123118555e-145 | supported |
| T4 | 1 | test | tests H4 with `conditional_tests.py`: s2->s3 Wald=564.636754 df=4 p=6.96564600473e-121 | supported |
| T5 | 1 | test | tests H5 with `conditional_tests.py`: s1->s3 Wald=13.4583565 df=4 p=0.00924034839772 | inconclusive |
| T6 | 1 | test | tests H6 with `conditional_tests.py`: s3->s1 Wald=8.41366729 df=4 p=0.0775477253405 | inconclusive |
| H7 | 1 | hypothesis | All four training-supported conditional driver effects (s2→s1, s1→s2, s3→s2, s2→s3) replicate in the two independent validation recordings in the same degree-2 conditional derivative model. · predicts: Each validation HAC joint Wald p-value falls below 0.0125 (four-effect Bonferroni family). This gr | inconclusive |
| T7 | 1 | test | tests H7 with `conditional_validation.py`: s2->s1 p=0; s1->s2 p=0; s3->s2 p=2.66934291444e-135; s2->s3 p=7.65985675471e-111; s1->s3 p=0.373296809127; s3->s1 p=0.115819246903. Maximum among the four preregistered effects = 7.65985675471e-111 (<0.0125). | supported |
| D1 | 2 | decision | Episode 2 coverage ledger: retain four current-state conditional effects supported on training and validation (s2→s1, s1→s2, s3→s2, s2→s3); s1→s3 and s3→s1 remain inconclusive, not absent. A distinct unexamined driver class is temporal history: whether t−1 states add conditional information about th | inconclusive |
| H8 | 2 | hypothesis | In the two held-out validation recordings, at least one target derivative has a nonzero conditional association with the one-step-lagged state vector after controlling for the complete current-state quadratic and recording intercepts; this is a temporal-history effect, not a contemporaneous edge. ·  | inconclusive |
| T8 | 2 | test | tests H8 with `history_test.py`: Validation HAC joint Wald tests: s1 target p=0.211604972871; s2 target p=0.010905475364; s3 target p=0.994310474666. Minimum p=0.010905475364, below the preregistered .0166667 family threshold. | supported |
| D2 | 2 | decision | History branch is now supported only at the group level (one or more t−1-state coefficients for the s2 derivative); do not add these as instantaneous graph edges. Next retain both unresolved contemporaneous pairs in the ledger and test robustness to a richer current-state functional-form rival befor | inconclusive |
| H9 | 2 | hypothesis | At least one of the two previously unresolved contemporaneous conditional effects (s1→s3 or s3→s1) remains nonzero in an expanded degree-3 current-state derivative model on validation, controlling the other states and recording intercepts. · predicts: At least one pair's driver-containing degree-1 t | inconclusive |
| T9 | 2 | test | tests H9 with `cubic_unresolved.py`: Validation degree-3 conditional HAC block p-values: s1→s3 p=6.27721316626e-09 (10 df); s3→s1 p=0.238892545152 (10 df). Minimum p=6.27721316626e-09, below .00833333. | supported |
| D3 | 2 | decision | Pre-submission diagnostics: the supplied degree-2 derivative model remains the preferred compact predictor; episode-1 independent validation R² for predicted changes averaged 0.2457 (per-variable 0.3794, 0.3042, 0.0534), above the provided validation VAR(1) baseline 0.164 and persistence 0. The trut | inconclusive |

Sessions: [s01](20261204-152033-study-chain3-structured-0.4-72093-m001-g1c1-r1/s01.md) · [s02](20261204-152033-study-chain3-structured-0.4-72093-m001-g1c1-r1/s02.md)

## The agent's notes at the end

```
er class or alternative conditional method and keep the independent-recording confirmation separation. Improve causal identification cautiously: use recording-level/block-resampling, sensitivity to HAC lag and polynomial basis, conditional prediction on held-out recordings, and be explicit that observational tests cannot rule out latent confounding. Compare competing low-complexity models and check validation rollout/stability; preserve unsupported consequences as qualified.

# Episode 2 results and final handoff

## New coverage
- Explicitly pursued unexamined temporal-history driver class before model tuning. H8 tested the group claim (at least one target) that previous-step state adds conditional information beyond current quadratic state. Validation joint HAC p-values by target were s1=.21160, s2=.010905, s3=.99431, family cutoff .016667. Supported only as a group history association, driven by s2 target; not a contemporaneous graph edge or an intervention result.
- Revisited the unresolved s1→s3 / s3→s1 branch under full degree-3 current-state adjustment. Validation joint HAC p-values were s1→s3=6.28e-9 and s3→s1=.2389, with registered min-p group criterion (at least one) under .00833 passed. Because the registered claim was group-level, this does not decide which individual pair is present; s1→s3 is a stronger screened candidate, s3→s1 remains lower ranked, neither is a verified absence. Richer functional form and reuse of previously inspected validation recordings warrant caution.
- Four quadratic direct conditional effects remain supported from episode 1: s2→s1, s1→s2, s3→s2, s2→s3; training tests followed by independent-recording validation confirmation. Interpret as observational model-conditional evidence, not randomized causal identification. Latent confounding and nonlinear misspecification remain possible.

## Submitted model and limitations
Submitted compact degree-2 derivative polynomial, graph lists all six directed pairs with verified four at top and two unresolved candidates ranked beneath. Validation one-step change R² = .2457, versus VAR(1) .1639 and persistence 0. Training truth-free check: rollout change-R² .200 at one step/.633 at ten; 10-step largest movement .41 and .65 of data range for 1-SD/3-SD pushes; 30 terms. Stable-looking training checks do not prove true push responses. Equations/model are prediction-focused, not causal decomposition. H8 history effect is not included as a same-time edge. No pairwise absence was established; all six remain in graph.

## Remaining questions
1. Get genuinely independent recording/intervention confirmation for s1↔s3 and the lag/history association; do not label either unresolved edge absent.
2. Determine whether H8 reflects genuine memory, latent time-varying drivers, a sampling/measurement effect, or misspecified instantaneous dynamics.
3. Evaluate model rollouts and pushed responses against new intervention or simulation ground truth; validation one-step R² alone is insufficient.
```
