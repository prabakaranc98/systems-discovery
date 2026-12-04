# Study: biology · `20261204-151954-study-biology-structured-0.4-72094-m001-g1c2-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0718 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.602 | – | -0.006 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | -0.053 | -0.870 | 0.602 | – | Short, noisy expression trajectories reveal several conditional predictive associations but do not yet identify verified direct regulatory edges. H1/T1 supports an error-adjusted, HAC-robust negative training association |
| 2 (chosen) | 2 | 0.045 | -0.006 | 0.602 | – | System identification remains weak: H1 supports a negative training conditional predictive association G1→ΔG5 after observed-state, time, phase and recording controls, but H2 does not independently confirm it, and it is  |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (1 supported, 3 inconclusive), 4 tests, 3 decisions; 275 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report: three 21-point training recordings (t=0..1000, step 50) and one 21-point validation recording; all 10 expression variables complete with no missing values. Units are normalized expression (dimensionless), time units as supplied (50 per sample). Ranges, per-recording lag-1 autocorrelatio | inconclusive |
| O2 | 1 | observation | Exploratory conditional-change screen (screen.py): regress each target's one-step change on all 10 states, recording indicators, linear time and pre/post-500 indicator. Top coefficients: G1→G5 −0.428 (nominal p=1.5e−5; Bonferroni 90 p=0.0014), G7→G3 +0.298 (p=0.00015; Bonferroni p=0.0138). These are | inconclusive |
| D1 | 1 | decision | Coverage plan: test the strongest screened conditional association with family-wise correction and serial-robust uncertainty, then check whether it reproduces on the unused validation recording. Also test a distinct candidate branch (G7→G3). Treat all these as predictive conditional associations unl | inconclusive |
| H1 | 1 | hypothesis | In the three training recordings, G1 has a negative conditional linear association with the next-sample change in G5, after conditioning on all 10 current gene states, recording fixed effects, linear time and a pre/post-500 indicator. This is an existence claim about conditional prediction, not a cl | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: beta=-0.4275906, HAC SE=0.0636960, t=-6.71299, nominal p=2.7185e-08, Bonferroni p over 90 pairs=2.44665e-06 (df=45; HAC lag 3). | supported |
| H2 | 1 | hypothesis | The negative G1–G5 conditional association estimated in training reproduces as a negative association in the independent validation recording, controlling its 10 current gene values, linear time and pre/post-500 phase. · predicts: The validation-only HAC t statistic for the G1 coefficient in the ΔG5 | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: Validation beta=+0.0468250, HAC SE=0.0363644, t=+1.28766, residual df=7 (HAC lag 3). The required negative confirmatory statistic was not obtained. | inconclusive |
| D2 | 2 | decision | Episode 2 coverage plan: retain O1 as the data report. Carry H1 as training-only conditional association with inconclusive independent replication H2; carry G7→G3 and the other screened candidates (G8→G6, G6→G9, G7→G2/G8/G5, G4→G9) as unverified, plus all remaining ordered pairs. Before predictor tu | inconclusive |
| H3 | 2 | hypothesis | The training-screened G7→G3 signal reproduces as a positive conditional predictive association with ΔG3 in the independent validation recording, controlling the other nine current genes, linear time, and pre/post-500 phase. · predicts: In the validation regression of ΔG3 on all ten current genes, ti | inconclusive |
| H4 | 2 | hypothesis | A reverse conditional predictive association G3→ΔG7, rather than the training-selected G7→ΔG3 direction, is present in the independent validation recording, controlling the other nine current genes, linear time, and pre/post-500 phase. · predicts: In the validation regression of ΔG7 on all ten curre | inconclusive |
| T3 | 2 | test | tests H3 with `test_g7_g3_validation.py`: Validation positive G7 coefficient beta=0.2613881494, HAC SE=0.1436078224, t=1.820152586; reverse G3→ΔG7 beta=0.09528893372, HAC SE=0.06843017308, t=1.392498797; residual df=7, HAC lag=3. H3 threshold t>2.5 was not reached. | inconclusive |
| T4 | 2 | test | tests H4 with `test_reverse_g3_g7_validation.py`: beta=0.09528893372, HAC SE=0.06843017308, t=1.392498797, /t/=1.392498797, residual df=7, HAC lag=3; threshold /t/>2.5 not reached. | inconclusive |
| D3 | 2 | decision | The validation-only G7→G3 and reverse checks both fell short of the pre-registered threshold; both remain unresolved rather than absent. A first exploratory model comparison (not a causal test) showed the dense ridge model does not improve on persistence in train recording-held-out mean R² and is po | inconclusive |

Sessions: [s01](20261204-151954-study-biology-structured-0.4-72094-m001-g1c2-r1/s01.md) · [s02](20261204-151954-study-biology-structured-0.4-72094-m001-g1c2-r1/s02.md)

## The agent's notes at the end

```
tive direction. Do not call G1→G5 absent; its direct causal status remains unresolved.
- **H3/T3 inconclusive:** G7→ΔG3, a positive association selected from the training screen, was tested in validation with controls for all current genes, linear time and phase; beta=+0.2614, HAC SE=0.1436, t=1.820 < 2.5. Independent, selected-direction confirmation did not meet criterion; this is not an absence result.
- **H4/T4 inconclusive:** reverse G3→ΔG7 beta=+0.0953, HAC SE=0.0684, |t|=1.392 < 2.5. Neither direction is decided; both are associations, not causal interventions.
- Other training screen candidates G8→G6, G6→G9, G7→G2/G8/G5, G4→G9 and all other pairs remain unresolved. No absence claims were tested.

## Model, checks and submission
- `model.py` uses a self-only ridge fit (alpha 100) to predict each gene's change from its current own state; `equations.json` gives corresponding discrete-time fitted derivative terms. This avoids dense unverified cross-couplings and was selected for better recording-held-out performance than the dense ridge model. It is an empirical predictor, not a causal network.
- Training truth-free check: rollout change R² 0.122 at one step and 0.387 at ten steps; 10-step pushes moved at most 0.84× observed range for 1-SD pushes and 1.22× for 3-SD pushes. Finite, but large-push extrapolation remains uncertain.
- Exploratory `tune.py` diagnostics (several alphas and models, so selection optimistic) showed dense ridge alpha 100 LOO mean R² +0.014, validation −0.053; self-only ridge alpha 100 LOO +0.078, validation +0.045. Persistence was roughly zero; VAR(1) reference validation −1.814. Submission #2 validation one-step change R² was +0.0452. The validation data were inspected during tuning, so do not treat that as untouched confirmatory performance.
- Final graph lists all 90 off-diagonal pairs; all but the comparatively elevated screening ranks are provisional. No absence is claimed. The G1→G5 rank reflects H1's predictive association, not direct causal proof; G7→G3 had a strong training screen but inconclusive independent check.

## Next steps if more episodes were possible
- Obtain perturbation assignments or separate perturbation-specific recordings; estimate the effect of each intervention class and distinguish common perturbation responses from gene-to-gene regulation.
- Confirm candidate directions on multiple unused recordings / randomized perturbations. With only one validation trace and 20 transitions, HAC tests have low power and few residual degrees of freedom.
- Test candidate edges with error control and conditional models; separate observational predictive association from a direct intervention effect. Test absent edges only with adequate equivalence/power design.
- Improve dynamics only with nested recording-held-out selection; compare persistence, self-only, and sparse cross-gene models. Check multi-step rollout and 1/3-SD pushes after each revision. Do not infer causal edges from model terms or validation R².
```
