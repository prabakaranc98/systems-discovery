# Study: fhn2 · `20261204-152737-study-fhn2-structured-0.4-5049-m001-g2c1-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0563 · stop: episodes done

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
| 1 (chosen) | 1 | 0.563 | 0.559 | 1.000 | 100% / 100% | The recordings are well described by two coupled FitzHugh–Nagumo-like oscillators. Each activator has a positive offset, self-linear and cubic terms, a strong negative recovery-variable term, and a positive cross-activat |
| 2 | 2 | 0.563 | 0.559 | 1.000 | 100% / 100% | Four-dimensional noisy oscillator system is well described by coupled FitzHugh–Nagumo-like dynamics: each activator has positive offset, linear and negative cubic self terms, inhibitory paired recovery, and positive cros |
| 3 | 2 | 0.563 | 0.559 | 1.000 | 100% / 100% | Coupled FitzHugh–Nagumo-like equations remain the best-supported compact dynamical account, retaining the parameters that gave validation R² 0.5632 and strong bounded training rollouts. Supported predictive links are b1→ |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (6 supported, 2 refuted), 8 tests, 3 decisions; 191 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings (3000 samples each), validation 2 (3000 each), dt=0.1; four complete dimensionless variables. Ranges are about a1,a2 [-2.06,2.00], b1,b2 [-0.49,1.61]; no missing. Lag-one autocorrelations ≈0.999–1.000; contemporaneous/lagged cross correlations between a1/a2 and b1/ | inconclusive |
| H1 | 1 | hypothesis | b1 has a direct predictive effect on the instantaneous change of a1, beyond the other current state variables and nonlinear self-dynamics. · predicts: On leave-one-recording-out derivative prediction, adding b1 to a flexible polynomial baseline lowers held-out squared error for da1/dt by more than 3 | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: Baseline leave-one-recording-out MSE 0.0297527; model adding b1 MSE 0.0231641; fractional reduction 0.221447 (n=8997). | supported |
| H2 | 1 | hypothesis | a2 directly contributes to the change in a1 (consistent with coupling between the two activators). · predicts: Adding the current a2 value to a1's derivative model lowers leave-one-recording-out MSE by more than 3%, conditional on a1, a1^3, and b1. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Baseline held-out MSE 0.0290696; adding a2 gives 0.0229882, fractional reduction 0.209200. | supported |
| H3 | 1 | hypothesis | The dynamics are well described by coupled FitzHugh–Nagumo-like equations: each activator derivative depends on its own linear and cubic state, its recovery state, and the other activator; each recovery derivative is affine in its own activator and recovery state. · predicts: A structured low-dimens | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: Pooled leave-one-recording-out derivative MSE: linear VAR 0.0617736; structured FHN 0.0237960; fractional reduction 0.614788 across 35,988 target observations. | supported |
| D1 | 1 | decision | The compact two-oscillator FHN model is the preferred explanation: it substantially beat linear VAR in recording-held-out derivative prediction (H3), and fitted coefficients closely match the expected nonlinear activator/linear recovery structure. I submitted these equations after the truth-free che | supported |
| H4 | 2 | hypothesis | a1 has a direct predictive effect on the instantaneous change of a2, conditional on a2's nonlinear self-dynamics and b2. · predicts: Adding a1 to the structured da2 predictor lowers pooled leave-one-recording-out derivative MSE by more than 3%. | inconclusive |
| H5 | 2 | hypothesis | b2 has a direct predictive effect on the instantaneous change of a2, conditional on a2's nonlinear self-dynamics and a1. · predicts: Adding b2 to the structured da2 predictor lowers pooled leave-one-recording-out derivative MSE by more than 3%. | inconclusive |
| H6 | 2 | hypothesis | a1 has a direct predictive effect on the instantaneous change of b1, conditional on b1's own state. · predicts: Adding a1 to the recovery derivative predictor lowers pooled leave-one-recording-out derivative MSE by more than 3%. | inconclusive |
| T4 | 2 | test | tests H4 with `test_edges_ep2.py`: Pooled LO recording derivative MSE for da2: baseline 0.0282411, with a1 0.0231189; fractional reduction 0.181375. Fold reductions: 0.161409, 0.176052, 0.205290. | supported |
| T5 | 2 | test | tests H5 with `test_edges_ep2.py`: Pooled LO recording derivative MSE for da2: baseline 0.155582, with b2 0.0231189; fractional reduction 0.851404. Fold reductions: 0.853156, 0.851360, 0.849666. | supported |
| T6 | 2 | test | tests H6 with `test_edges_ep2.py`: Pooled LO recording derivative MSE for db1: baseline 0.0347765, with a1 0.0242723; fractional reduction 0.302048. Fold reductions: 0.316413, 0.296850, 0.292802. | supported |
| D2 | 2 | decision | Episode 2 extended the edge evidence with independent recording-held-out nested comparisons: a1→a2, b2→a2, and a1→b1 each improved prediction substantially and in every held-out recording. Keep the compact coupled FHN equations and fitted parameters from the episode-1 submission: they remain stable  | supported |
| H7 | 2 | hypothesis | b2 has an additional direct predictive contribution to da1 beyond da1's fitted self dynamics and the established b1 and a2 predictors. · predicts: Adding b2 to [1,a1,a1^3,b1,a2] reduces pooled LO-recording da1 derivative MSE by more than 3%. | inconclusive |
| H8 | 2 | hypothesis | b1 has an additional direct predictive contribution to da2 beyond da2's fitted self dynamics and the established b2 and a1 predictors. · predicts: Adding b1 to [1,a2,a2^3,b2,a1] reduces pooled LO-recording da2 derivative MSE by more than 3%. | inconclusive |
| T7 | 2 | test | tests H7 with `test_edges_extra.py`: Pooled LO-recording da1 derivative MSE was 0.0229882 baseline and 0.0229889 with b2; fractional change was -0.00003060 (i.e. a 0.0031% increase), with fold reductions -0.000244, 0.0000782, 0.0000830. | refuted |
| T8 | 2 | test | tests H8 with `test_edges_extra.py`: Pooled LO-recording da2 derivative MSE was 0.0231189 baseline and 0.0231269 with b1; fractional change was -0.000346 (i.e. a 0.0346% increase), with fold reductions -0.000638, -0.000361, -0.0000422. | refuted |
| D3 | 2 | decision | Two additional conditional screens found no >3% held-out gain from b2→a1 or b1→a2. Treat these as weak-ranked candidate links, not established non-edges: their failure to improve the current structured baseline does not rule out smaller effects, and correlated trajectories may obscure them. The equa | supported |

Sessions: [s01](20261204-152737-study-fhn2-structured-0.4-5049-m001-g2c1-r0/s01.md) · [s02](20261204-152737-study-fhn2-structured-0.4-5049-m001-g2c1-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes (final)

The episode-1 coupled FHN predictor was retained unchanged. The second-episode submission again scored validation one-step change R² = 0.5632 (VAR(1) reference 0.314); changing graph confidence did not alter the model's prediction. Training-only check: one-step change R² 0.600, 10-step rollout R² 0.908; pushes remained bounded over 10 steps (largest move 0.37 data ranges at 1 SD and 1.50 ranges at 3 SD). The fitted equations have 16 terms across four outputs.

New conditional LO-recording derivative screens, each fit on two whole training recordings and tested on the third:
- a1→a2: adding a1 to [1,a2,a2³,b2] reduced da2 MSE 18.14%; each fold improved (16.14%, 17.61%, 20.53%).
- b2→a2: adding b2 conditional on [1,a2,a2³,a1] reduced da2 MSE 85.14%; each fold improved. This is a large robust predictive contribution.
- a1→b1: adding a1 conditional on b1 reduced db1 MSE 30.20%; each fold improved.
Together with episode-1 H1/H2 these support predictive links b1→a1 and a2→a1, plus these three additional links. These are observational predictive effects, not intervention-proven causal effects.

Two additional edge screens: adding b2 to the structured da1 predictors changed held-out MSE by -0.0031% (no improvement); adding b1 to structured da2 predictors changed it by -0.0346%. The pre-registered >3% predictive gain criteria were refuted, but they do not prove absent causal edges; graph entries remain, low-ranked. No ordered pair was omitted. Graph ranks the five tested predictive edges first, fitted-model pairs next, unresolved candidates below, and the two weak screens lowest.

Next run: retain the fitted compact equations unless a training-only alternative has a clear rationale; consider testing remaining unaddressed pairs with nested, whole-recording held-out comparisons. Do not overinterpret null predictive screens in synchronized data. Graph and equations did not improve validation prediction, so further effort should prioritize identifying conditional edges rather than arbitrary coefficient tuning.
```
