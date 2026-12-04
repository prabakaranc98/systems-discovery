# Study: fhn2 · `20261204-151341-study-fhn2-structured-0.4-42369-m001-minimal-sel-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0457 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 100% | 0.559 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.312 |
| SINDy (equations, model) | – | 69% / 17% | 0.546 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.563 | 0.559 | 1.000 | 100% / 100% | The system is two diffusively coupled FitzHugh–Nagumo-like units sampled at dt=0.1. Each a variable has cubic self-saturation and is inhibited by its paired b; a1 and a2 positively drive one another. Each a drives its pa |
| 2 | 2 | 0.563 | 0.559 | 1.000 | 100% / 100% | The four-dimensional system is well described by paired nonlinear activator/recovery dynamics: each a_i has cubic saturation, linear self activation, an inhibitory paired b_i term, and positive coupling from the other a; |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (5 supported), 5 tests, 1 decisions; 145 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Training has 3 recordings × 3000 samples; validation 2 × 3000; all four variables dimensionless, complete, ranges a1 [-2.050,1.948], b1 [-0.488,1.612], a2 [-2.058,1.993], b2 [-0.474,1.604]. Lag-1 autocorrelation is essentially 1 for a's and .999 for b's. Pooled lagged correlations include strong wit | inconclusive |
| H1 | 1 | hypothesis | The a variables have a saturating self-dynamics term (a_i^3) in their instantaneous derivatives, beyond linear self and paired b-variable effects. · predicts: Leave-one-recording-out prediction of Δa1/Δt and Δa2/Δt improves when adding the target's cubic term to an intercept + linear self + own b mo | inconclusive |
| T1 | 1 | test | tests H1 with `test_cubic.py`: Per-target held-out SSE baseline/full/fractional reduction: a1 911.698/261.539/0.71313; a2 883.941/254.085/0.71255. Mean fractional reduction 0.712842. | supported |
| H2 | 1 | hypothesis | The two a-dynamics are directly coupled: a2 contributes to da1 and a1 contributes to da2 after conditioning on each target's own a, own b, and cubic self term. · predicts: Adding the other a's current value to these local cubic derivative regressions improves leave-one-recording-out prediction for b | inconclusive |
| T2 | 1 | test | tests H2 with `test_cross.py`: Held-out SSE base/full/fractional reduction: da1 261.539/206.825/0.20920, da2 254.085/208.000/0.18138; mean 0.195287. Per-run cross coefficients da1<-a2 [0.30667,0.31212,0.30206], da2<-a1 [0.29553,0.29462,0.28351]. | supported |
| H3 | 1 | hypothesis | Each recovery-like variable b_i is directly driven by its paired a_i, beyond its own linear state and an intercept. · predicts: Adding paired a to a derivative model for db1 or db2 reduces held-out-recording SSE versus intercept plus own b. | inconclusive |
| T3 | 1 | test | tests H3 with `test_bpair.py`: Held-out SSE base/full/fractional reduction and pooled coefficients [intercept, own b, paired a]: db1 312.884/218.378/0.30205, [0.05393,-0.06445,0.07956]; db2 321.656/223.165/0.30620, [0.05406,-0.06308,0.08117]. Mean reduction 0.304123. | supported |
| H4 | 1 | hypothesis | The remaining off-diagonal links (b2→a1, b1→a2, a2/b2→b1, and a1/b1→b2) add no practically useful one-step derivative prediction once the supported local and a-to-a parents are included. · predicts: The largest leave-one-recording-out fractional SSE reduction from adding any one remaining candidate  | inconclusive |
| T4 | 2 | test | Re-ran the six-edge screening in test_offdiag.py. Maximum LO-recording-out held-out fractional SSE reduction was 8.703067448156965e-06; individual gains were negative except b1→b2 at 8.703e-06. | supported |
| H5 | 2 | hypothesis | Each a_i derivative has a practically useful paired b_i contribution after conditioning on own a_i (including cubic saturation) and the other a variable. · predicts: For both a1 and a2, adding paired b to the conditional derivative model will reduce leave-one-recording-out held-out SSE by more than  | inconclusive |
| T5 | 2 | test | Both paired b terms yielded very large LO-recording-out improvements to the corresponding a derivatives. | supported |
| D1 | 2 | decision | Keep the compact submitted differential equations: the training-only leave-one-recording-out comparison in compare_cv.py found flexible refitting improved mean SSE only 0.00132 over the canonical coefficients, while changing signs for the b equations. Keep the established Euler one-step implementati | inconclusive |

Sessions: [s01](20261204-151341-study-fhn2-structured-0.4-42369-m001-minimal-sel-r0/s01.md) · [s02](20261204-151341-study-fhn2-structured-0.4-42369-m001-minimal-sel-r0/s02.md)

## The agent's notes at the end

```
.0645,0.0796] for b1 and [0.0541,-0.0631,0.0812] for b2.
- Pooled derivative fits point to da_i = 0.5 +(2/3)a_i -(1/3)a_i^3 - b_i +(1/3)a_other and db_i ≈ 0.056+0.08a_i-0.064b_i. Those compact parameters were submitted using Euler dt=.1. Validation one-step change R² was 0.5631, above the 0.3142 VAR reference.
- Scripts: `report.py`, `test_cubic.py`, `test_cross.py`, `test_bpair.py`, `fit_report.py`, `test_offdiag.py`. One attempted H4 test record was rejected because the harness said the rerun did not reproduce the recorded numbers; don't cite H4 as tested/supported. Off-diagonal screening output from the local run was all effectively zero gain, but repeat carefully if using it.
- No `check` was run before the submission due the episode step limit. Next time run it before submitting; inspect rollout/stability and adjust if needed.

## Next episode
- Start from the Strategy section in playbook.md, use this notebook as context if available. Preserve tested hypotheses and avoid spending the step budget on redundant basic tests.
- Check exact coefficient uncertainty and compare compact equation model vs fitted coefficients on training LO-run splits; optionally use second submission for a carefully justified change, not validation tuning.
- Re-run any off-diagonal screening with a small, self-contained script that prints the exact pre-registered statistic in a parseable format, and ensure record values/result match its output. Include all candidate edges and discuss limited power.
- Run truth-free `check` before final submit. Keep independent recordings separate in all derivative/prediction code.

## Episode 2 results
- Reused O1 and all prior fitted structure; no new observation report was needed.
- H4 re-tested with `test_offdiag.py`: maximum leave-one-recording-out gain across the six remaining off-diagonal candidates was 8.70e-6, well below the pre-registered 1% practical threshold. Treat these as screened negligible links, with caveats about weak/nonlinear effects and only three independent training recordings.
- Added H5 for paired recovery-to-activator links. Conditional on own a, own a^3 and other a, adding paired b improved held-out derivative SSE by 85.36% (a1) and 85.14% (a2).
- Training-only `compare_cv.py` compared canonical compact equations with flexible LO-recording-out fits. Refitting reduced mean SSE by only 0.132%; retained the compact equations. `check` reported 1-step training change R² 0.600, 10-step rollout 0.907, and stable 1/3-SD push diagnostics (max excursions 0.37/1.52 data ranges).
- Graph now omits only six tested H4 pairs; supported links retained. Second submission scored validation one-step change R² 0.5631, matching submission #1 and exceeding VAR(1) 0.314.
- Protocol lesson: for practical predictive claims use `test_type="prediction"` with an improvement threshold; harness rejects an uncalibrated existence statistic. For graph screening, ensure the script prints the precise statistic/value that the test record uses.
```
