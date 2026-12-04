# Study: fhn2 · `20261204-152737-study-fhn2-structured-0.4-5053-m001-g2c2-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0512 · stop: episodes done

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
| 1 (chosen) | 1 | 0.563 | 0.559 | 1.000 | 100% / 100% | The system is consistent with two symmetrically coupled FitzHugh–Nagumo-like units. For each fast variable, the derivative has a constant drive, linear and cubic self terms, inhibition from its own recovery variable, and |
| 2 | 2 | 0.563 | 0.559 | 1.000 | 100% / 100% | The system is well described by two symmetric FitzHugh–Nagumo-like units: each fast state has a constant, linear and cubic self term, is inhibited by its own recovery state, and receives a reciprocal linear contribution  |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (3 supported, 2 refuted), 5 tests, 2 decisions; 198 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 3000-sample runs and validation 2 independent 3000-sample runs, dt=0.1; all four dimensionless variables are complete. Ranges are stable across runs (a1/a2 about [-2.06,2], b1/b2 about [-0.49,1.61]). Lag-1 autocorrelations are ~0.9995-0.9996; across-unit lagged correlations a | inconclusive |
| H1 | 1 | hypothesis | The two a variables are directly coupled in both directions: a2 contributes to da1/dt and a1 contributes to da2/dt, beyond each oscillator's own a and b state. · predicts: A compact cubic/linear derivative model including the partner a has lower held-out-recording squared derivative error than the s | inconclusive |
| T1 | 1 | test | tests H1 with `test_coupling.py`: Relative held-out RSS reduction=0.0333658; one-sided 95% block-bootstrap lower bound=0.0254617 (two-sided 90% interval 0.0254617–0.0425965); partner coefficients in six fold-target fits were 0.2491–0.2714. | supported |
| H2 | 1 | hypothesis | Each fast variable's derivative has a genuine cubic self-restoring component, beyond a linear self term, its own recovery variable, and the partner fast variable. · predicts: Adding a_i^3 to the compact a_i derivative model will reduce leave-one-recording-out squared derivative error by more than 2% | inconclusive |
| T2 | 1 | test | tests H2 with `test_cubic.py`: Pooled held-out relative RSS reduction=0.518884; one-sided 95% block-bootstrap lower bound=0.501282 (two-sided 90% interval 0.501282–0.537911). Cubic coefficients across six target/fold fits were -0.3119 to -0.3086. | supported |
| H3 | 1 | hypothesis | The within-unit recovery interaction is direct in both directions: b1 drives da1/dt and a1 drives db1/dt; likewise b2 drives da2/dt and a2 drives db2/dt. · predicts: Adding own b to the fast-variable equation and own a to the recovery equation improves held-out-recording derivative prediction by at  | inconclusive |
| T3 | 1 | test | tests H3 with `test_local.py`: Pooled held-out RSS reduction=0.955418; one-sided 95% block-bootstrap lower bound=0.927505 (two-sided 90% interval 0.927505–0.983702). Added coefficients were stable: fast recovery coefficients -0.9621 to -0.9568; slow own-a coefficients 0.0782–0.0819. | supported |
| D1 | 1 | decision | The evidence strongly supports a symmetric two-unit FitzHugh–Nagumo-like vector field: fast variables have cubic self dynamics, are inhibited by their own recovery variable, and are coupled through the other fast variable; each recovery variable depends on its own fast and recovery state. I will use | inconclusive |
| H4 | 2 | hypothesis | Adding all six untested cross-unit predictors (cross-a into recovery equations and cross-b into the opposite-unit fast/recovery equations) improves leave-one-recording-out pooled one-step increment prediction by more than 0.005 R². · predicts: Pooled held-out R² gain from augmented regression exceed | inconclusive |
| T4 | 2 | test | tests H4 with `test_cross.py`: baseline pooled_R2 0.7524272403742007; augmented pooled_R2 0.7522198222455225; gain -0.0002074180532002 | refuted |
| H5 | 2 | hypothesis | An unconstrained per-equation fit improves leave-one-recording-out pooled one-step increment R² by more than 0.005 over parameters constrained equal across units. · predicts: Held-out R² improvement from separate coefficients exceeds 0.005. · refines H1 | inconclusive |
| T5 | 2 | test | tests H5 with `test_symmetry.py`: symmetric pooled_R2 0.7524693876078447; separate pooled_R2 0.7524272403742007; gain_separate_minus_symmetric -4.2147192944e-05 | refuted |
| D2 | 2 | decision | Cross-unit exploratory links did not collectively improve held-out prediction (H4 refuted), and separate unit coefficients also failed to generalize better (H5 refuted). Keep the compact symmetric two-unit model and avoid asserting absence for any single untested pair; the screening does not have ed | inconclusive |

Sessions: [s01](20261204-152737-study-fhn2-structured-0.4-5053-m001-g2c2-r0/s01.md) · [s02](20261204-152737-study-fhn2-structured-0.4-5053-m001-g2c2-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

- Data report: 3 train recordings and 2 validation recordings, 3000 points each, dt=0.1, four complete dimensionless variables. The trajectories are very autocorrelated; do not infer edges from raw lagged correlation.
- Notebook hypotheses/tests: H1 found partner-fast-variable terms useful in held-out recordings (about 3.3% RSS reduction; one-sided 95% block-bootstrap lower bound 2.55%). H2 found a robust cubic fast-variable term (about 51.9% held-out RSS reduction). H3 found large gains from within-unit recovery terms (about 95.5% pooled RSS reduction). See lab.jsonl and scripts test_coupling.py, test_cubic.py, test_local.py.
- Submitted a symmetric pooled one-step-increment fit. Validation one-step change R² was 0.5633, above the VAR(1) reference 0.3142. It was the first submission; a second submission remains available in episode 2.
- I did not run `check` before the deadline. Next episode: review the brief/notebook, run truth-free `check` on the submitted files, inspect rollout/stability and term/graph coverage, then improve only if diagnostics motivate it. Potentially test whether cross-unit recovery links add held-out predictive value, using blocked resampling and separate recordings; do not treat failure to detect as definitive absence. Keep the model runnable and reserve steps for submission.
```
