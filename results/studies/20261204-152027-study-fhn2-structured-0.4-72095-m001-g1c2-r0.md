# Study: fhn2 · `20261204-152027-study-fhn2-structured-0.4-72095-m001-g1c2-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0423 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1992378, Requested 15626. Please try again in 241ms. Visit

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 44% | 0.559 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.312 |
| SINDy (equations, model) | – | 69% / 17% | 0.546 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.563 | 0.559 | 1.000 | 100% / 44% | Evidence supports conditional observational effects a2→a1, a1→a2, and a1→b1 (H1–H3) in time-derivative regressions controlling for all observed cubic state features, with HAC inference and recording replication. The prov |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (4 supported, 2 refuted, 1 inconclusive), 7 tests, 1 decisions; 162 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Report: train has 3 independent recordings × 3000 samples, validation 2 × 3000; each t runs 0..299.9 at dt=0.1. All columns present, no missing values. Variables dimensionless. Across recordings ranges roughly a1,a2 [-2.06,2.00], b1,b2 [-0.49,1.61]. Lag-1 autocorrelations are ~0.9995; contemporaneou | inconclusive |
| H1 | 1 | hypothesis | The current value of a2 has a positive direct conditional effect on the next-step change of a1, beyond a1, b1, b2 and nonlinear self/partner terms. · predicts: In validation recordings, the coefficient of a2 in a regression for Δa1/0.1 conditional on a1,b1,b2 and their squares/cubes is positive and  | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: validation pooled cubic-state conditional coefficient for a2 was 0.28036 with Newey–West HAC SE 0.01529 and t=18.3316; recording-wise coefficients were 0.27985 and 0.27843, both positive. | supported |
| H2 | 1 | hypothesis | a1 has a positive direct conditional effect on Δb1/0.1, after controlling for the current states and nonlinear terms of all four observed variables. · predicts: The conditional a1 coefficient will be positive and the validation Newey–West HAC t statistic will exceed 3.5. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: validation coefficient a1=0.10331, HAC SE=0.01376, t=7.5078; recording-wise coefficients 0.13330 and 0.07460, both positive. | supported |
| H3 | 1 | hypothesis | a1 has a positive direct conditional effect on Δa2/0.1, beyond the observed state of a2,b2 and other variables and cubic-state controls. · predicts: The a1 coefficient in the full cubic-state conditional regression is positive with validation HAC t>3.5. | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: validation conditional a1 coefficient=0.31615, HAC SE=0.01357, t=23.2931; separate recording coefficients 0.31239 and 0.32491. | supported |
| D1 | 2 | decision | Carry forward the nine unresolved directed pairs and the three supported validation conditional effects from episode 1. Following the prior screening agenda, test b1→a1 (an untested driver in the a1 branch and competitor to a2→a1) and b2→a2 before any predictor tuning. Use current-state conditional  | inconclusive |
| H4 | 2 | hypothesis | The current value of b1 has a positive direct conditional effect on the next-step change of a1, beyond all four observed state variables' linear, squared, and cubed terms. · predicts: In validation recordings, the b1 coefficient in Δa1/0.1 is positive with pooled HAC t > 3.5 after controlling for th | inconclusive |
| H5 | 2 | hypothesis | The current value of b2 has a positive direct conditional effect on the next-step change of a2, beyond all four observed state variables' linear, squared, and cubed terms. · predicts: In validation recordings, the b2 coefficient in Δa2/0.1 is positive with pooled HAC t > 3.5 after controlling for th | inconclusive |
| T4 | 2 | test | tests H4 with `test_h4.py`: beta_b1=-1.0039064; HAC SE=0.0216220; signed HAC t=-46.4298; recording coefficients [-0.99631, -1.02550]. Registered positive-direction criterion t>3.5 failed; this refutes the positive-effect claim, not edge existence. | refuted |
| T5 | 2 | test | tests H5 with `test_h5.py`: beta_b2=-0.9926859; HAC SE=0.0212899; signed HAC t=-46.6271; recording coefficients [-1.00272, -0.98270]. Registered positive-direction criterion t>3.5 failed; this refutes the positive-effect claim, not edge existence. | refuted |
| H6 | 2 | hypothesis | The current b2 value has a nonzero direct conditional effect on the next-step change of b1, conditional on the linear, squared, and cubed terms of all four observed state variables. · predicts: The magnitude of the b2 coefficient in the validation cubic-state regression for Δb1/0.1 will exceed 3.5 H | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: beta_b2=-0.0119099; HAC SE=0.0235886; HAC t=-0.504900; /t/=0.504900; recording coefficients [-0.02056, 0.00564]. The registered /t/>3.5 criterion was not met. | inconclusive |
| H7 | 2 | hypothesis | The current a2 value has a nonzero direct conditional effect on the next-step change of b2, conditional on linear, squared, and cubed terms for all four observed states. · predicts: The magnitude of the a2 coefficient in the validation cubic-state regression for Δb2/0.1 will exceed 3.5 HAC standard  | inconclusive |
| T7 | 2 | test | tests H7 with `test_h7.py`: beta_a2=0.105884; HAC SE=0.0113652; HAC t=9.31647; /t/=9.31647; validation recording coefficients [0.11170, 0.08877]. Registered /t/>3.5 criterion met. | supported |

Sessions: [s01](20261204-152027-study-fhn2-structured-0.4-72095-m001-g1c2-r0/s01.md) · [s02](20261204-152027-study-fhn2-structured-0.4-72095-m001-g1c2-r0/s02.md)

## The agent's notes at the end

```
Episode 1 ledger / carry-forward (all states are dimensionless, dt=0.1):
- Supported conditional observational existence evidence on validation, controlled for all four current states, their squares and cubes, HAC lag 100, recordings replicated: H1 a2→a1 (positive coefficient ~0.280, t=18.33); H3 a1→a2 (~0.316, t=23.29); H2 a1→b1 (~0.103, t=7.51). Do not overstate these as intervention effects.
- Other directed non-self pairs remain untested / unresolved: b1→a1, b2→a1, b1→a2, b2→a2, a2→b1, b2→b1, a1→b2, b1→b2, a2→b2. Strong screening estimates suggest especially b1→a1 and b2→a2, but no registered evidence. Weak fitted terms do NOT establish absences.
- Graph lists all 12 non-self pairs; scores are provisional for untested pairs. Next episode should test an unexamined branch, prioritizing b1→a1 and b2→a2 (likely intra-pair feedback), with validation/independent recording inference and error control. Also test targeted absences only if useful; don't confuse small prediction gain with no edge.
- Model is cubic polynomial derivative regression + explicit Euler. Training check: 1-step change R² .600; 10-step rollout .908; push moves 0.37 data range at 1 SD and 1.44 at 3 SD. Validation one-step R² .5631 (VAR ref .3142). These validate prediction only, not graph claims. Revisit push robustness and simplify/regularize small unsupported coefficients next episode.
- Reproduce first observation with report.py. Test scripts: test_h1.py, test_h2.py, test_h3.py. Fit exploration scripts are exploratory only.

Reminder: playbook.md now has a generic Strategy section for later runs and Findings about this system. In episode 2 first carry these unresolved links forward and test b1→a1 or b2→a2 before tuning the predictor; consider confirming with another method/recording-aware inference.
```
