# Study: biology · `20261204-132438-study-biology-structured-0.2-70748-c002-five-systems-r0`

Experiment E007 · harness agent-study 0.2.1 · model `gpt-6-luna` · 2 episodes · $0.0513 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.633 | – | 0.081 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.126 | 0.081 | 0.633 | – | Effective dynamics are modeled as per-gene increments with intercept, self-linear and self-cubic effects, plus four low-confidence cross-gene predictors (G7→G3, G1→G4, G1→G5, G9→G10). Sparse grouped-recording CV supporte |

## Discovery trace (lab notebook)

2 observations, 5 hypotheses (4 supported, 1 refuted), 5 tests, 4 decisions; 123 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Record-level responses and intervention-phase shifts are important confounders; a small sparse model with self dynamics and a limited number of cross terms is more defensible than unrestricted VAR. | inconclusive |
| H1 | 1 | hypothesis | A compact increment model using each gene's own level and cubic self term, with only a few candidate cross-gene linear predictors, captures repeatable dynamics better than self-only equations without justifying a dense network. · predicts: Grouped leave-one-recording-out R² of predicted changes will | inconclusive |
| T1 | 1 | test | tests H1 with `test_model_intercept.py`: At alpha=1, self-only centered-change grouped LOO fold R²=[0.1149, 0.0920, 0.0958], mean 0.1009. Adding G7→G3, G1/G2→G4, G1→G5, G9→G10 gave [0.1422, 0.1090, 0.1302], mean 0.1271 (gain 0.0262); all folds improved. Alpha sensitivity: best observed mean 0.1732 a | supported |
| D1 | 1 | decision | Grouped validation supports the small candidate cross-term set at ridge alpha 1, consistent with prior notes. Since validation contains only one trajectory and cross-gene causality remains unidentifiable, I will use grouped LOO as the primary model-selection criterion and keep graph links conservati | inconclusive |
| H2 | 1 | hypothesis | The previously selected sparse cross-feature model at ridge alpha 1 will generalize to the held-out validation trajectory better than self-only equations, although such a single trajectory cannot establish direct regulation. · predicts: The validation centered-change R² averaged over genes will be h | inconclusive |
| T2 | 1 | test | tests H2 with `alpha_check.py`: For alpha=1 fitted only on training, validation mean per-gene centered-change R² was 0.12461 with candidate cross predictors versus 0.07207 self-only; candidate model was positive. At alpha 0.5 result was 0.12255, while alpha 2 gave 0.10020. Some validation gene score | supported |
| H3 | 1 | hypothesis | G2→G4 is a negligible predictive term in this small sample, so the four-link model excluding it should retain similar grouped-LOO and validation performance while being more parsimonious. · predicts: Removing G2 as a predictor of G4 will change grouped-LOO mean R² by less than 0.01 and will not subs | inconclusive |
| T3 | 1 | test | tests H3 with `ablate.py`: With all five candidate links, grouped LOO folds were [0.14223, 0.10900, 0.13017] (mean 0.12713), validation 0.12461. Dropping G2→G4 gave [0.14177, 0.10852, 0.12850] (mean 0.12627), validation 0.12610. LOO loss was only 0.00087; held-out score slightly improved. Supports e | supported |
| D2 | 1 | decision | I will submit the parsimonious four-cross-term predictor, excluding G2→G4 because ablation barely changed grouped LOO and slightly improved validation. Use alpha=1 rather than alpha=0.1: although 0.1 had higher apparent LOO average under the original feature set, the strong alpha sensitivity and pri | inconclusive |
| O2 | 2 | observation | The workspace contains 3 training recordings (21 samples each; 60 within-recording transitions) and one validation recording (20 transitions), with ten normalized genes. Trajectories have strong intervention-related/nonstationary shifts; past notes show a sparse self-cubic increment model with four  | inconclusive |
| H4 | 2 | hypothesis | A low-complexity per-gene self cubic increment model augmented only with the four inherited candidate cross predictors should retain a small grouped-recording predictive advantage over self-only and broad all-gene alternatives; these cross terms are predictive associations, not established regulator | inconclusive |
| T4 | 2 | test | tests H4 with `episode2_test.py`: At ridge alpha=1 with whole-recording LOO and centered-change R², self-only cubic scored [0.11493, 0.09200, 0.09576] (mean 0.10090), four-link scored [0.14177, 0.10852, 0.12850] (mean 0.12627), five-link scored [0.14223, 0.10900, 0.13017] (mean 0.12713), dense all-g | supported |
| D3 | 2 | decision | Use the inherited four-link sparse cubic increment model at ridge alpha=1. Whole-recording CV supports a modest predictive gain over self-only and shows dense expansion is worse; adding the fifth G2→G4 predictor barely improves CV and slightly lowers validation score, so omit it. Treat the four cros | inconclusive |
| H5 | 2 | hypothesis | A lower ridge penalty may improve generalization for the four-link sparse cubic predictor, but an apparent CV gain must be consistent across all three recording holdouts and not driven by one split. · predicts: If alpha=0.1 is preferable to alpha=1, its average grouped LOO R² should increase without | inconclusive |
| T5 | 2 | test | tests H5 with `alpha_refine.py`: Fixed four-link model grouped LOO fold R²: alpha 0.1=[0.27132,0.10332,0.13259], mean 0.16908; alpha 0.3=[0.22568,0.13648,0.18555], mean 0.18257; alpha 1=[0.14177,0.10852,0.12850], mean 0.12627; alpha 3=[0.07142,0.05707,0.06257], mean 0.06368. Validation scores respec | refuted |
| D4 | 2 | decision | Retain the alpha=1 four-link model as the final candidate. Alpha=0.3 raised grouped LOO substantially and across every split, but fell to 0.1026 on the supplied held-out recording versus 0.1261 at alpha=1; alpha=0.1 catastrophically failed validation. This exposes strong fold/recording sensitivity a | inconclusive |

Sessions: [s01](20261204-132438-study-biology-structured-0.2-70748-c002-five-systems-r0/s01.md) · [s02](20261204-132438-study-biology-structured-0.2-70748-c002-five-systems-r0/s02.md)

## The agent's notes at the end

```
Episode 1 findings (DREAM4 10-gene trajectories): group all differences within recordings; never difference across recording boundaries. A modest per-target delta model with intercept, self x and x^3, plus a handful of cross-gene linear features did better than self-only and unrestricted linear VAR was reported very poor. At ridge alpha=1, grouped LOO centered-change R² for 5 candidate links (G7→G3, G1/G2→G4, G1→G5, G9→G10) was 0.1271 mean across folds versus 0.1009 self-only. Removing G2→G4 barely altered LOO (0.1263) and validation improved slightly (0.1261 vs 0.1246). The validation recording is one independent trajectory only; cross terms are exploratory predictors, not proven regulatory edges. Model equations represent per-time derivatives (per-step coefficients divided by 50); model.py multiplies implicitly by using per-step fitted coefficients. alpha=1 is a conservative stable choice; alpha=0.1 increased LOO but is sensitive/likely overfit. Next run: submit a four-link model and check one-step R² feedback; test explicit self-only vs sparse variants and coefficient stability by recording, but don't claim true DREAM topology from these observations alone. Be careful to ensure model.py doesn't add cross features twice when a cross source equals the target gene.

Episode 2 closing: submitted the four-link self+cubic model at ridge alpha 1; one-step validation R² feedback = 0.1261. Rechecked grouped LOO: four-link 0.12627 mean vs self-only 0.10090; dense all-gene model 0.10728; five-link (incl G2→G4) 0.12713, with negligible gain. Alpha=.3 gave LOO=.18257 but validation=.10259; alpha=.1 validation=.00663, so do not let CV-only hyperparameter tuning override validation / conservative alpha=1. Causal graph remains exploratory; edges are predictive associations.
```
