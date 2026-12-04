# Study: grid · `20261204-152006-study-grid-structured-0.4-72086-m001-g1c1-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0705 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.995 | 100% / 41% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.587 | 0.575 | 0.995 | 100% / 41% | A first-order observational dynamic model is plausible: phase-to-frequency conditional coefficients in the selected sine-contrast formulation are supported for the 12 preregistered pairs (H3), while a kinematically motiv |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (4 supported, 1 refuted), 5 tests, 1 decisions; 267 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | data/train.csv rows 12000 recordings 3 lengths {0: 4000, 1: 4000, 2: 4000} missing 0
units: w frequency deviation (unit unspecified), phi radians, dt 0.05 s
range min max SD [('w1', np.float64(-1.1188), np.float64(1.20832), np.float64(0.34105)), ('w2', np.float64(-1.2393), np.float64(1.32307), np.fl | inconclusive |
| H1 | 1 | hypothesis | At least one of the listed phase -> frequency-change conditional coefficients is nonzero in the one-step model, controlling current w and all phase sine terms. · predicts: The smallest two-sided HAC Wald p-value among the 16 individual phase coefficients, multiplied by 16 and capped at 1, is < 0.05  | inconclusive |
| T1 | 1 | test | Validation family confirms at least one conditional phase effect, not which particular edges. The largest test statistic is the phi3 -> w2 sine term; 12 of 20 coeff p-values pass Bonferroni 0.05. | supported |
| H2 | 1 | hypothesis | At least one current frequency has a nonzero direct conditional coefficient for the next change in one of phi2..phi5, controlling all current state variables. · predicts: The minimum two-sided HAC Wald p over 20 frequency coefficients, Bonferroni adjusted, is <.05. | inconclusive |
| H3 | 1 | hypothesis | Every listed one of the 12 candidate phase->frequency pairs has a nonzero conditional coefficient in the one-step sine-contrast model. · predicts: The maximum over the 12 candidates of min(1,20*p_pair) is <0.05. · refines H1 | inconclusive |
| H4 | 2 | hypothesis | The previous full state adds useful out-of-sample prediction of the next state change conditional on the current full state, as a joint lagged-driver class. · predicts: The validation mean change-R2 gain of the current+one-lag model over the current-state model exceeds 0.001. | inconclusive |
| T2 | 2 | test | tests H4 with `test_lagged_prediction.py`: mean validation change-R2 gain -0.0003304237181569099; baseline R2 [0.20006779402050667, 0.3504097835222243, 0.24654794492407006, 0.319045333771218, 0.21015114712509642, 0.9925466384521817, 0.9904971452708152, 0.9911098088434985, 0.9909048577474971]; extend | refuted |
| T3 | 2 | test | tests H3 with `test_h3_confirm.py`: maximum family-adjusted p across the 12 preregistered validation-selected pairs was 3.1677592356441674e-115. Individual pairs all passed Bonferroni-20; minimum all-20 family adjusted p was 1.6159227416044198e-207. | supported |
| T4 | 2 | test | tests H2 with `test_frequency_phase.py`: minimum Bonferroni-20 p printed as 0.0 (floating-point underflow); strongest coefficient w1 -> phi3, beta -0.0495873, z -803.884. Four local-frequency effects w2->phi2, w3->phi3, w4->phi4, w5->phi5 and the common w1 effect each have p underflowing to zero. | supported |
| H5 | 2 | hypothesis | All eight prespecified frequency-to-phase conditional coefficients (w1 to each phi2..phi5 and w2->phi2, w3->phi3, w4->phi4, w5->phi5) are nonzero in the one-step change model controlling all current state variables. · predicts: The largest Bonferroni-20 adjusted HAC p-value among these eight coeffic | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5_validation.py`: Maximum Bonferroni-20 adjusted p among the eight predicted pairs was printed as 0.0 due underflow. Coefficients were approximately -0.0495 for w1->phi* and +0.0495 for local wk->phik; every p underflowed to 0. | supported |
| D1 | 2 | decision | Keep the first-order fitted equations rather than add the extra state lag: H4's held-out change-R² gain was negative, while H3 and H5 independently support the main phase-to-frequency and frequency-to-phase conditional coefficient patterns. H2 supports only an at-least-one group result, and H1 likew | inconclusive |

Sessions: [s01](20261204-152006-study-grid-structured-0.4-72086-m001-g1c1-r0/s01.md) · [s02](20261204-152006-study-grid-structured-0.4-72086-m001-g1c1-r0/s02.md)

## The agent's notes at the end

```
on comparison): adding the full previous state to a current-state change model changed mean validation change-R² by -0.0003304 (criterion required >0.001). Refutes useful incremental prediction at that threshold on these recordings; it does **not** establish absence of lagged causal effects.
- H3 / `test_h3_confirm.py`: training confirmation of the 12 phase→frequency pairs selected from validation in H1. Every listed sine-contrast coefficient passed the Bonferroni-20 criterion; largest adjusted p = 3.17e-115. This supports all 12 *conditional regression coefficients* under that particular contrast model. HAC(20) and split confirmation help, but load confounding and model dependence remain.
- H2 / `test_frequency_phase.py`: at least one current-frequency→phase-change coefficient nonzero conditional on the current full state; adjusted minimum printed 0.0 due floating-point underflow. Group result only.
- H5 / `test_h5_validation.py`: independent validation confirmation of eight physics-motivated frequency→phase coefficients (w1→all phi targets and local wk→phik); largest Bonferroni-20 adjusted p printed as 0.0 due underflow. Supports these eight conditional regression coefficients, not electrical lines/interventional effects.

## Submission and model diagnostics
- Submitted #1. Validation one-step change-R² = 0.5872, close to the stated VAR(1) benchmark 0.588. No second submission used.
- `check` on training: mean change-R² 0.579 one-step, 0.860 at ten steps; pushes: max move 0.61 and 0.77 data ranges under 1 and 3 SD; 74 equation terms. `graph.json` lists all 72 ordered pairs; 20 links corresponding to H3/H5 are supported regression effects, the remainder are provisional ranked candidates. None is a tested absence.
- Keep `equations.json`/`model.py` as first-order regression models with sine contrasts for frequency changes and a state-linear phase update. The lag experiment gave no useful prediction gain. Good rollout/push behavior is diagnostic, not causal proof.

## Coverage ledger / unresolved questions
- Supported regression effects: 12 H3 phase→w pairs; 8 H5 w→phi pairs. H1/H2 additionally support only group-level at-least-one statements; don't expand them to every pair.
- Refuted prediction claim: full one-extra-lag block improved validation prediction >0.001 (H4). This is not edge absence.
- Unresolved: remaining 8 phase→w pairs not included in H3; remaining 12 w→phi pairs not included in H5; all 20 w→w and all 16 phi→phi ordered pairs; whether any fitted associations are direct physical bus couplings; latent load/common-noise effects; intervention responses and uncertainty across recordings. Graph scores for unresolved links are rankings, not decisions.
- Limitations: only 3 train and 2 validation recordings; HAC normal inference with strong autocorrelation; contemporaneous-state regression and sine-contrast parameterization do not identify physical topology. The failed lagged predictive increment cannot rule out a lagged causal mechanism.
```
