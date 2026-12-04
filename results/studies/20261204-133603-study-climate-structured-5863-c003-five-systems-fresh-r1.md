# Study: climate · `20261204-133603-study-climate-structured-5863-c003-five-systems-fresh-r1`

Experiment E007 · harness agent-study 0.3.2 · model `gpt-6-luna` · 2 episodes · $0.0575 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.583 | – | 0.245 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.193 | 0.245 | 0.583 | – | Four-indicator ENSO state transitions are approximated by a moderately ridge-shrunk linear one-month model fit on 1980–2009. The only cross-variable graph edge asserted is wwv → nino34: prior warm-water-volume anomaly ad |
| 2 | 2 | 0.182 | 0.234 | 0.583 | – | ENSO changes are forecast with a linear one-month multivariate ridge state model using target-specific shrinkage selected on earlier blocked training folds. The graph is conservative and includes only the supported posit |
| 3 | 2 | 0.135 | 0.202 | 0.583 | – | The chosen dynamics are the previously best-performing linear one-month ridge model on the four monthly ENSO indices. The causal graph stays deliberately sparse: observational conditional predictive evidence supports a p |

## Discovery trace (lab notebook)

2 observations, 4 hypotheses (2 supported, 2 refuted), 4 tests, 3 decisions; 136 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed the native NOAA files and aligned 432 complete monthly records from 1980-01 through 2015-12. Niño 3.4 and SOI are year rows with 12 values; wwv.dat provides dated volume and anomaly (anomaly / 1e14); wpac850 has distinct ORIGINAL, ANOMALY, and STANDARDIZED sections, and I used ANOMALY only. N | supported |
| H1 | 1 | hypothesis | A linear one-month multivariate state model using the four indices at t-1 predicts changes in the four indices on held-out 2010–2015 months better than persistence. · predicts: Aggregate validation R² of predicted changes (relative to mean validation change) exceeds 0.05. | supported |
| T1 | 1 | test | tests H1 with `test_var.py`: n_train=359, n_validation=72; pooled validation change R²=0.0093509; per-variable R² [0.322826, 0.266410, -0.120676, 0.180646]. | refuted |
| H2 | 1 | hypothesis | Previous-month warm water volume anomaly has a positive conditional predictive effect on next-month Niño 3.4 change, consistent with a recharge-oscillator pathway (wwv → nino34). · predicts: On 2010–2015, removing lagged wwv from a train-fitted multivariate linear model increases Niño-change SSE by  | supported |
| T2 | 1 | test | tests H2 with `test_wwv.py`: n_validation=72, SSE full=3.1955823, SSE without wwv=4.1836908, TSS=4.7189944; incremental held-out R²=0.2093896. The fitted wwv coefficient in the full model is +0.078572 (per 1e14 m³ anomaly) for nino34 change. | supported |
| D1 | 1 | decision | The initial pooled-R² criterion was stricter than the task’s equal-weight mean of per-variable change R², though its per-variable scores averaged 0.162. Proceed with target-standardized one-step dynamics and shrinkage to reduce collinearity/poor wind forecasts. A blocked 2005–2009 train-only tempora | supported |
| O2 | 2 | observation | Parsed the native yearly files and selected wpac850's ANOMALY section; wwv.dat's third column is divided by 1e14. On the all-four-variable monthly intersection, 1980-01 through 2015-12 gives 432 months (360 train transitions for 1980-2009, 72 validation transitions 2010-2015), no missing values afte | inconclusive |
| H3 | 2 | hypothesis | Quadratic state terms in the one-month change equations capture useful ENSO-state nonlinearities beyond a linear ridge VAR. · predicts: On the chronological 2005-2009 check block, a quadratic-feature ridge model will improve equal-weight mean per-variable change R² by more than 0.01 relative to the  | inconclusive |
| T3 | 2 | test | tests H3 with `test_quad.py`: r2_linear_each=[0.2149272056249556,0.3913259141110689,0.17319348377512334,0.36196842804134444], r2_quadratic_each=[0.13487982551780497,0.44191536695658307,0.12434108276047495,0.35860975380653237], mean_delta=-0.02041725062777422 (required >0.01). | refuted |
| H4 | 2 | hypothesis | Different index equations benefit from different shrinkage strengths, and selecting the ridge penalty per target using earlier chronological folds improves later-block prediction over a common penalty of 30. · predicts: Per-target ridge penalties selected from training-only 1995-2004 rolling checks  | inconclusive |
| T4 | 2 | test | tests H4 with `test_target_ridge.py`: chosen_per_target=[10.0,10.0,30.0,0.0]; fixed30_each=[0.2149272056,0.3913259141,0.1731934838,0.3619684280]; selected_each=[0.2103200164,0.3896135103,0.1731934838,0.4370243531]; mean_delta=0.0171840830 (criterion >0.01). | supported |
| D2 | 2 | decision | The quadratic extension failed its pre-registered earlier-block test and was rejected. The target-wise ridge procedure passed on a later chronological block after choosing each target's penalty only from preceding folds; use its selected penalties [10,10,30,0] for the final linear change equations,  | inconclusive |
| D3 | 2 | decision | The official score for the target-wise-penalty candidate was 0.1821, below the previously reported best submission score 0.1927 for the common-penalty ridge VAR. Although target-wise shrinkage improved one earlier chronological check, the official result shows it did not generalize to the later vali | inconclusive |

Sessions: [s01](20261204-133603-study-climate-structured-5863-c003-five-systems-fresh-r1/s01.md) · [s02](20261204-133603-study-climate-structured-5863-c003-five-systems-fresh-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes (ENSO indices)

- Native files: `nina34.anom.data` and `soi.data` have year + 12 monthly values; `wwv.dat` has YYYYMM, volume, anomaly; `wpac850.txt` contains ORIGINAL, ANOMALY, and STANDARDIZED sections. Use ANOMALY explicitly. Convert WWV anomaly by /1e14.
- Aligned complete interval is 1980-01 to 2015-12, 432 months; 360 train months through 2009 and 72 validation months for 2010-15.
- A train-fitted OLS VAR(1) achieved variable-average validation change R² 0.1623 (per-index [0.3228, 0.2664, -0.1207, 0.1806]); pooled R² was only 0.00935. Don't confuse pooled and per-variable-average scoring.
- Ridge regressions on standardized prior states reduced damaging coefficients. Internal time-block checking (train through 2004, check 2005-09) supported moderate regularization around 10–30 over OLS; lambda 30 led to validation mean per-variable R² 0.2001. Validation-only lambda 100 appeared better (0.2097) but was deliberately not selected because that would tune to held-out data. Submitted lambda-30 model obtained official validation R² 0.1927.
- Conditional held-out drop-source test: adding WWV to the nino34-change predictor improved validation incremental R² by 0.2094 with positive coefficient; supports predictive wwv→nino34 evidence, not intervention causality.
- First broad OLS hypothesis used pooled R² > .05 and was refuted. Narrower equal-variable scoring and regularization were more aligned to task metric. Future attempt: tune modest ridge penalties and perhaps target-wise penalties using rolling/blocked folds entirely within training; investigate seasonality / nonlinearities only with blocked checks.
- Scripts and deliverables from episode: `report.py`, `test_var.py`, `test_wwv.py`, `tune.py`, `make_files.py`; final `graph.json`, `equations.json`, `model.py`.
```
