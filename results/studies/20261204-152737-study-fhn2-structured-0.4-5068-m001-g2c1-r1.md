# Study: fhn2 · `20261204-152737-study-fhn2-structured-0.4-5068-m001-g2c1-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0410 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | 100% / 100% | 0.559 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.312 |
| SINDy (equations, model) | – | 69% / 17% | 0.546 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.541 | 0.535 | 1.000 | 100% / 100% | Two coupled FitzHugh-Nagumo-like oscillators: each activator has a cubic self-limiting term, a local recovery variable inhibits it, and the activators are diffusively cross-coupled; recovery variables relax toward a shif |
| 2 (chosen) | 2 | 0.563 | 0.559 | 1.000 | 100% / 100% | The data are consistent with two cubic activator/recovery oscillators: each activator has a saturating cubic self-dynamics term, is inhibited by its paired recovery variable, and receives positive coupling from the other |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (5 supported), 5 tests, 2 decisions; 166 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | report.py output: data/train.csv rows 9000 recordings 3 dt 0.09999999999999432 units=dimensionless; time units; lengths {0: 3000, 1: 3000, 2: 3000}; missing {'recording': 0, 't': 0, 'a1': 0, 'b1': 0, 'a2': 0, 'b2': 0}; ranges {'a1': [-2.05014, 1.94815], 'b1': [-0.48825, 1.61162], 'a2': [-2.05762, 1. | inconclusive |
| H1 | 1 | hypothesis | A nonlinear oscillator model with a cubic self-term for a1/a2, inhibitory b-to-a terms, recovery dynamics depending on a and b, and cross-coupling between a1 and a2 predicts changes better than a linear VAR(1). · predicts: Leave-one-recording-out training R² for the four next-state changes improves  | inconclusive |
| T1 | 1 | test | tests H1 with `test_model.py`: model 0 heldout_change_R2 0.3573057615540627; model 1 heldout_change_R2 0.7520711414015248; improvement 0.3947653798474621 | supported |
| H2 | 1 | hypothesis | a1 has a positive direct effect on the a2 derivative after controlling for a2 and b2 local dynamics. · predicts: The HAC-robust one-sided p-value for the a1 coefficient in a2 derivative regression is below 0.01. · refines H1 | inconclusive |
| T2 | 1 | test | tests H2 with `hac.py`: coef 0.2905539726625845 hac_se 0.005935696831950878 t 48.95027170164425 p_one_sided 0.0 | supported |
| H3 | 1 | hypothesis | a2 has a positive direct effect on the a1 derivative after controlling for a1 and b1 local dynamics. · predicts: The HAC-robust one-sided p-value for the a2 coefficient in a1 derivative regression is below 0.01. · refines H1 | inconclusive |
| T3 | 1 | test | tests H3 with `hac_reverse.py`: coef 0.3062684738868524 hac_se 0.00625365029934442 t 48.974352454431134 p_one_sided 0.0 | supported |
| H4 | 2 | hypothesis | Recovery-variable changes are predictively explained by their paired activator and recovery state: in leave-one-recording-out prediction, a shared linear local b-dynamics model improves pooled held-out b-change R² by more than 0.05 over the intercept-only baseline. · predicts: The out-of-recording p | inconclusive |
| T4 | 2 | test | tests H4 with `recovery_cv.py`: heldout_r2 0.30430337197685786; pooled b1 coefficients [0.05392556,0.07955774,-0.06445182], b2 [0.05405878,0.08117051,-0.06308055] | supported |
| H5 | 2 | hypothesis | There is no practically meaningful direct b1→a2 derivative contribution once the paired oscillator state and the a1 coupling are controlled (absolute coefficient below 0.05 derivative units per state unit). · predicts: In a conditional a2-derivative regression, the 99% HAC upper bound on the absolut | inconclusive |
| T5 | 2 | test | tests H5 with `edge_b1_a2.py`: coef_b1 0.003841573073566394; hac_se 0.013786815700547076; abs_99_bound 0.03935641031817567 | supported |
| D1 | 2 | decision | Prioritize refining equations rather than spending remaining tests on every screened pair: the recovery subsystem has clear held-out predictive signal and coefficients are consistently estimated across recordings; use direct pooled equation fits and the required stability/rollout check before the fi | inconclusive |
| D2 | 2 | decision | Retain the pooled fitted equations for the final hand-in: the revised model passed the training rollout/stability check and submission #2 scored validation one-step R² 0.5632, modestly above the previous submission's 0.5407. Do not make a further parameter change based on the small validation gain;  | inconclusive |

Sessions: [s01](20261204-152737-study-fhn2-structured-0.4-5068-m001-g2c1-r1/s01.md) · [s02](20261204-152737-study-fhn2-structured-0.4-5068-m001-g2c1-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

## What was learned about this system
- Data: 3 train and 2 validation independent recordings, 3000 samples each, dt=0.1; all four variables complete and dimensionless. High autocorrelation and cross-pair synchrony mean naive correlation and iid standard errors are hazardous.
- A fixed small nonlinear feature expansion (all linear states plus a1^3 and a2^3) improved leave-one-recording-out change-prediction R² from 0.3573 (linear VAR) to 0.7521 (H1). This supports a strong nonlinear predictive contribution.
- Conditional on local state and own cubic, HAC regressions with Newey-West lag 20 estimated positive coupling coefficients a1 -> a2 (0.2906, SE 0.00594) and a2 -> a1 (0.3063, SE 0.00625). Both one-sided p-values underflowed to 0.0 (H2/H3). These are observational conditional effects, not intervention proof.
- Fitted coefficient pattern was consistent with two coupled FHN-like oscillators. Submitted symmetric canonical equations: a_i'=0.5+0.7a_i-a_i^3/3-b_i+0.3a_j and b_i'=0.05+0.1a_i-0.1b_i. Submission #1 validation one-step R² = 0.5407 (vs VAR reference 0.3142).
- `check` could not be run because the episode reached its step limit. Model stability / rollout quality therefore still needs checking next episode.

## Next steps
1. Run `check` before submission; inspect multistep rollout and stability, then revise if needed.
2. Use data to fit the shared FHN parameters directly, testing Euler versus more accurate one-step integration and possible observation noise. Compare against canonical submitted constants using recording-block CV.
3. Check recovery-variable equations and local terms carefully (the individual b-equation coefficients were noisier); fit a shared symmetric model and validate on held-out recordings.
4. Test individual local edges and screen all remaining directed pairs with conditional models; distinguish existence from magnitude and preserve multiple-testing/error control.
5. Keep recorder boundaries intact, and avoid interpreting synchronized lag correlations as causality. HAC helps with serial dependence but lag choice and long-memory remain cautions.
```
