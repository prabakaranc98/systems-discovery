# Study: chain3 · `20261204-152743-study-chain3-structured-0.4-5138-m001-g2c1-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0482 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 36% | 0.169 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.165 |
| SINDy (equations, model) | – | 100% / 14% | 0.168 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.252 | 0.169 | 1.000 | 100% / 36% | The data support a low-dimensional nonlinear interaction model. Whole-recording held-out polynomial screens support predictive links s2→s1, s1→s2, s3→s2, and s2→s3; the two reverse/remaining links did not improve the pre |
| 2 | 2 | 0.252 | 0.169 | 1.000 | 100% / 36% | The system is best represented here by a parent-restricted quadratic Euler model for one-step changes. Recording-level tests support predictive contributions s2→s1, s1→s2, s3→s2, s2→s3 and a modest nonlinear improvement  |

## Discovery trace (lab notebook)

1 observations, 10 hypotheses (5 supported, 5 refuted), 10 tests, 3 decisions; 179 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 2500 samples (dt=0.1); validation has 2 recordings of 2500. All three variables are dimensionless and positive; no missing values. Train ranges: s1 1.06984–3.76316, s2 0.07628–2.40953, s3 0.65841–2.68492; validation ranges are wider, including s1 0.079–5.033, s2 | supported |
| H1 | 1 | hypothesis | A model of s1's next change that uses current s2 in addition to s1 and s3 predicts better on unseen recordings than a model omitting s2. · predicts: The full degree-3 polynomial model has at least 3% smaller pooled held-out derivative SSE than the model without s2-containing terms. | supported |
| T1 | 1 | test | tests H1 with `edgecv.py`: Pooled leave-one-recording-out derivative SSE: full=1635.0216, source-omitted=2244.1409; fractional improvement=0.2714265. | supported |
| H2 | 1 | hypothesis | Current s1 improves prediction of s2's derivative conditional on current s2 and s3. · predicts: Degree-3 polynomial inclusion of s1 gives at least 3% pooled held-out derivative SSE reduction over a model excluding s1 terms. | supported |
| H3 | 1 | hypothesis | Current s3 improves prediction of s2's derivative conditional on current s2 and s1. · predicts: Degree-3 polynomial inclusion of s3 gives at least 3% pooled held-out derivative SSE reduction over a model excluding s3 terms. | supported |
| H4 | 1 | hypothesis | Current s2 improves prediction of s3's derivative conditional on current s3 and s1. · predicts: Degree-3 polynomial inclusion of s2 gives at least 3% pooled held-out derivative SSE reduction over a model excluding s2 terms. | supported |
| H5 | 1 | hypothesis | Current s3 improves prediction of s1's derivative conditional on current s1 and s2. · predicts: Degree-3 polynomial inclusion of s3 gives at least 3% pooled held-out derivative SSE reduction over a model excluding s3 terms. | supported |
| H6 | 1 | hypothesis | Current s1 improves prediction of s3's derivative conditional on current s3 and s2. · predicts: Degree-3 polynomial inclusion of s1 gives at least 3% pooled held-out derivative SSE reduction over a model excluding s1 terms. | supported |
| T2 | 1 | test | tests H2 with `all_edges.py`: s1->s2: full SSE=1683.9748, without s1=1936.7452, gain=0.13051298. | supported |
| T3 | 1 | test | tests H3 with `all_edges.py`: s3->s2: full SSE=1683.9748, without s3=1804.2115, gain=0.06664224. | supported |
| T4 | 1 | test | tests H4 with `all_edges.py`: s2->s3: full SSE=1699.8674, without s2=1802.9045, gain=0.05715065. | supported |
| T5 | 1 | test | tests H5 with `all_edges.py`: s3->s1: full SSE=1635.0216, without s3=1629.2575, gain=-0.00353784. | refuted |
| T6 | 1 | test | tests H6 with `all_edges.py`: s1->s3: full SSE=1699.8674, without s1=1698.4648, gain=-0.00082577. | refuted |
| H7 | 1 | hypothesis | A quadratic autonomous derivative model predicts held-out recordings better than a linear VAR-style derivative model. · predicts: A degree-2 polynomial using only the incoming sources supported by screening improves pooled leave-one-recording-out derivative SSE by more than 0.5% over a degree-1 mode | supported |
| T7 | 1 | test | tests H7 with `degree_compare.py`: Linear CV SSE=5064.10396; constrained quadratic CV SSE=5007.82850; fractional reduction=0.01111262. | supported |
| D1 | 1 | decision | Use an explicit quadratic derivative model with predictor sets restricted to the screened incoming sources: s1 depends on s1,s2; s2 on all three; s3 on s2,s3. Degree-2 constrained model modestly beats linear in whole-recording CV, while degree 3 was worse in CV and degraded validation-like extrapola | supported |
| D2 | 1 | decision | Submitted quadratic restricted model as submission 1; validation one-step change R² was 0.2517, improving on the stated linear VAR(1) reference 0.1639. Keep this as the episode's current model; avoid an unmotivated second submission. Stability checks were reassuring: rollout change R² 0.199 at one s | supported |
| H8 | 2 | hypothesis | Adding degree-3 polynomial terms among the previously screened parent variables improves held-out-recording derivative prediction beyond the parent-restricted quadratic model. · predicts: The pooled leave-one-recording-out fractional SSE reduction from degree 2 to degree 3 exceeds 0.005. · refines H | inconclusive |
| T8 | 2 | test | tests H8 with `cubic_cv.py`: SSE_degree2 5007.828497819706; SSE_degree3 5011.697141309251; gain -0.0007725191649891225 | refuted |
| H9 | 2 | hypothesis | Training-fold-standardized ridge regularization with its penalty selected by inner recording-level cross-validation improves outer held-out-recording derivative prediction over unregularized parent-restricted quadratic least squares. · predicts: Nested leave-one-recording-out CV has pooled fractiona | inconclusive |
| T9 | 2 | test | tests H9 with `ridge_nested.py`: SSE_OLS 5007.828497819706; SSE_nested_ridge 5010.74613343484; gain -0.0005826149230957242 | refuted |
| D3 | 2 | decision | Two preregistered model refinements failed to improve recording-level prediction: cubic terms and nested ridge both slightly worsened pooled CV SSE. I will retain the parent-restricted quadratic equations, keep low-confidence screened edges in the graph rather than convert prediction failures into n | inconclusive |
| H10 | 2 | hypothesis | Training the parent-restricted quadratic derivative model on centered, temporally smoothed derivative labels improves prediction of the following one-step change on a held-out recording. · predicts: Pooled leave-one-recording-out fractional SSE reduction over the ordinary forward-difference-trained  | inconclusive |
| T10 | 2 | test | tests H10 with `centered_cv.py`: SSE_forward_labels 5006.495009911336; SSE_centered_labels 5053.575585973409; gain -0.009403899528286377 | refuted |

Sessions: [s01](20261204-152743-study-chain3-structured-0.4-5138-m001-g2c1-r1/s01.md) · [s02](20261204-152743-study-chain3-structured-0.4-5138-m001-g2c1-r1/s02.md)

## The agent's notes at the end

```
# Notes

## Episode 1 summary
- Best submission so far: degree-2 polynomial derivative model, Euler step 0.1; validation one-step change R² = 0.2517 vs linear VAR reference 0.1639.
- Training consists of long, highly autocorrelated recordings; treat recordings as independent runs and never form transitions across recording boundaries.
- Whole-recording-out screening gains (degree-3 polynomial source inclusion): s2→s1 0.2714; s1→s2 0.1305; s3→s2 0.0666; s2→s3 0.0572; s3→s1 -0.0035; s1→s3 -0.0008. These are predictive signals, not definitive causal effects; shared causes remain possible.
- Degree-2 parent-restricted quadratic model had modest pooled CV gain over linear (1.11%); unrestricted degree 3 did worse than degree 2 in recording-level CV and had poor s3 validation performance in exploratory checks. `check` gave rollout change R² .199 at one step / .633 at ten steps, with no large runaway under 1/3 SD pushes.
- Graph lists all six cross-pairs. Stronger-screen links rank higher; weak links remain low-confidence entries because we did not establish their causal absence.

## What to try next
1. Start from the submitted model and existing tested hypotheses; do not repeat data reporting unless the next brief/files differ.
2. If improving equations, compare limited quadratic terms or shrinkage using leave-one-recording-out CV, then use the validation one-step score only as a final check. Evaluate every target separately, especially s3.
3. Consider denoising / local polynomial derivative estimates or fitting one-step increments directly, but protect against temporal leakage and compare on whole held-out recordings.
4. If testing graph absences, design an explicit conditional non-edge test with adequate power/error control; a small held-out prediction gain alone is not proof of no causal edge.

## Episode 2 update (final)
- Re-used O1; no data report repetition. H8 cubic extension failed whole-recording CV (quadratic SSE 5007.83; cubic SSE 5011.70; fractional gain -0.00077). H9 nested ridge selection likewise did not improve OLS (gain -0.00058). H10 training with centered derivative labels also worsened forward-change CV (gain -0.00940).
- Retained the parent-restricted quadratic equations and all six directed cross-pairs. Failures of s3→s1 and s1→s3 predictive screening are not interpreted as established absences; those edges remain low-scored candidates.
- `check`: rollout change R² 0.199 at one step and 0.633 at ten steps; pushes of 1/3 SD remained bounded (largest move 0.41/0.65 of data range); 22 equation terms; all 6 ordered pairs ranked.
- Final current-episode submission kept the original model, validation one-step change R² 0.2517 (linear VAR reference 0.1639). Do not use centered-difference smoothing or add degree-3 terms without new recording-level evidence. New episodes should seek an independent identification method for edge existence and replicated effects rather than treating predictive screening as causality.
```
