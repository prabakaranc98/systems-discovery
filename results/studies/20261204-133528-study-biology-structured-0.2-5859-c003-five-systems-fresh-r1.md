# Study: biology · `20261204-133528-study-biology-structured-0.2-5859-c003-five-systems-fresh-r1`

Experiment E007 · harness agent-study 0.2.2 · model `gpt-6-luna` · 2 episodes · $0.0658 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.500 | – | -0.080 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.041 | -0.080 | 0.500 | – | A state-only predictive account is weakly identified from three short, differently perturbed recordings. I use a strongly ridge-shrunk linear change predictor to remain near persistence, and leave the causal graph empty  |
| 2 | 2 | -25.315 | -46.132 | 0.634 | – | A state-only, strongly regularized linear change model with per-target penalties captures weak predictable tendencies. The training set is too small and noisy to support a confident causal graph; the listed graph edges a |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (2 open, 2 supported), 4 tests, 1 decisions; 188 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 separate 21-point recordings (63 rows), validation 1 recording of 21 points. Variables G1–G10, sampled every 50; values are bounded around [0,1]. Small dataset, with perturbation switching at t=500 per task description, so transitions must be kept within recording and treatment phase con | inconclusive |
| H1 | 1 | hypothesis | The trajectories are dominated by noisy, weak changes around gene-specific expression set points; any useful one-step signal is primarily smooth self-dependent mean reversion, rather than a well-identified dense cross-gene network. · predicts: A pooled low-complexity regression of ΔG_i on G_i (possi | inconclusive |
| T1 | 1 | test | tests H1 with `cv_models.py`: Leave-one-recording-out mean change R²: persistence 0; constant-drift -0.001; diagonal Δ~own-state -0.383; full linear ridge ranged from -1.65 (λ=.01) to +0.014 (λ=100; effectively near-constant). High shrinkage is the only model close to persistence; gene-wise coeffici | supported |
| D1 | 1 | decision | The cross-recording tests did not support a stable state-dependent change law; dense VAR was especially harmful. I will separately test whether the known t=500 perturbation release creates exogenous, recording-specific jumps, then prioritize a high-shrinkage predictor that avoids fabricating edges f | inconclusive |
| H2 | 1 | hypothesis | Removal of perturbations at t=500 induces large exogenous changes in some genes, with identity and direction varying by recording; these changes are not a common, state-only coupling pattern identifiable from three trajectories. · predicts: For training recordings, the transition from t=500 to 550 s | inconclusive |
| T2 | 1 | test | tests H2 with `interventions.py`: Training t=500→550 transition row norms were 0.472, 0.525 and 0.608 versus median norm 0.256 for other transitions; mean absolute change was 1.65× typical. Gene patterns varied: largest change was G5 in recording 0, G7 in 1, G8 in 2 (G1 also rose in all three). Thus | supported |
| O2 | 2 | observation | Dataset has 3 training recordings and one validation recording, each 21 states at 50-unit intervals. Training trajectories show differing large expression excursions (notably G1/G5/G8), while endpoint/start differences are modest and within-recording changes are noisy. Changes should be constructed  | inconclusive |
| H3 | 2 | hypothesis | Most predictable state-dependent change signal is target-specific (self-state or low-complexity response), while a dense cross-gene VAR fit is dominated by noise given only 60 training transitions. · predicts: Leave-one-recording-out and validation change R² for diagonal or strongly regularized low- | inconclusive |
| T3 | 2 | test | tests H1 with `explore2.py`: Leave-one-recording-out confirmed dense/diagonal unregularized models fail badly (mean CV R² roughly -0.38 to -1.6); very strong dense ridge (λ=500) gives only ~0.03 CV / ~0.041 validation. Omitting t=500 release transition slightly degrades the full ridge validation sco | supported |
| H4 | 2 | hypothesis | Gene-specific ridge penalties with a zero-centered change prior and excluding the known release transition from fitting yield better one-step prediction than one global ridge penalty; most of the gain may come from a few genes with repeatable state dependence. · predicts: A penalty vector chosen by  | inconclusive |
| T4 | 2 | test | tests H2 with `customridge.py`: With training transitions at t=500 omitted and target penalties [200,200,30,30,5000,200,300,300,5000,30], leave-one-recording-out mean R² was 0.053 (per-target [0.012,0.063,0.198,0.079,0.003,-0.131,0.024,0.036,0.005,0.242]), vs ~0.023 for global λ=500 with release omi | supported |

Sessions: [s01](20261204-133528-study-biology-structured-0.2-5859-c003-five-systems-fresh-r1/s01.md) · [s02](20261204-133528-study-biology-structured-0.2-5859-c003-five-systems-fresh-r1/s02.md)

## The agent's notes at the end

```
Episode 1 summary: Leave-one-recording-out diagnostics were essential. Persistence beat unregularized self-state and dense VAR-like regressions; a full linear ridge with very strong shrinkage (lambda 500 on standardized state features) gave validation one-step change R² 0.0409. Exact zero-drift persistence remains a good baseline. Train recordings had large, inconsistent jumps at the t=500 release transition, limiting what a state-only model can predict. For a follow-up submission, test sparse/diagonal shrinkage or nonlinear state features only if they improve leave-one-recording-out scores; avoid trying to fit event time, since predict(X) does not receive t. Current causal edges are not established.
```
