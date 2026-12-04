# Study: climate · `20261204-133218-study-climate-structured-5862-c003-five-systems-fresh-r0`

Experiment E007 · harness agent-study 0.3.2 · model `gpt-6-luna` · 2 episodes · $0.0669 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.750 | – | 0.101 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 2 | 0.092 | 0.054 | 0.750 | – | A linear VAR(1)-style change model maps the current state [nino34, wwv, wind850, soi] to next-month state. Conditional six-lag omission tests support predictive links WWV→Niño3.4, wind850→Niño3.4, wind850→WWV, and wind85 |
| 2 (chosen) | 2 | 0.196 | 0.101 | 0.750 | – | The graph is based on the prior conditional six-lag predictive omission tests supporting WWV→Niño3.4, wind850→Niño3.4, wind850→WWV, and wind850→SOI; these are predictive observational edges rather than established interv |

## Discovery trace (lab notebook)

1 observations, 8 hypotheses (4 supported, 4 refuted), 8 tests, 0 decisions; 164 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed the native monthly files and intersected all four indices for Jan 1980–Dec 2015: 432 consecutive months, no missing values after intersection. Niño3.4 and SOI are year + 12 monthly fields (SOI -99.99 missing); WWV is YYYYMM with anomaly in the third field divided by 1e14; WPAC uses the ANOMAL | inconclusive |
| H1 | 1 | hypothesis | Warm water volume has a direct predictive influence on next-month Niño3.4 beyond its own history and the wind/SOI histories (over monthly lags 1–6). · predicts: A train-fitted conditional six-lag model including WWV history improves held-out 2010–15 Niño3.4 change prediction versus the same model wi | inconclusive |
| H2 | 1 | hypothesis | Niño3.4 has a direct predictive influence on next-month west-Pacific wind850 beyond its own history and the WWV/SOI histories (over monthly lags 1–6). · predicts: A train-fitted conditional six-lag model including Niño3.4 history improves held-out 2010–15 wind850 change prediction versus the same mo | inconclusive |
| H3 | 1 | hypothesis | Niño3.4 has a direct predictive influence on next-month SOI beyond its own history and the WWV/wind histories (over monthly lags 1–6). · predicts: A train-fitted conditional six-lag model including Niño3.4 history improves held-out 2010–15 SOI change prediction versus the same model omitting Niño3.4 | inconclusive |
| T1 | 1 | test | tests H1 with `test_edges.py`: STAT H1 0.080462435071 | supported |
| T2 | 1 | test | tests H2 with `test_edges.py`: STAT H2 -0.069707653357 | refuted |
| T3 | 1 | test | tests H3 with `test_edges.py`: STAT H3 0.002026242929 | refuted |
| H4 | 1 | hypothesis | Wind850 history has conditional predictive influence on Niño3.4 change beyond the other indices' histories. · predicts: A six-lag model with wind850 histories improves held-out Niño3.4 change R² by >0.01 versus omission. | inconclusive |
| H5 | 1 | hypothesis | Wind850 history has conditional predictive influence on WWV change beyond the other indices' histories. · predicts: A six-lag model with wind850 histories improves held-out WWV change R² by >0.01 versus omission. | inconclusive |
| H6 | 1 | hypothesis | Wind850 history has conditional predictive influence on SOI change beyond the other indices' histories. · predicts: A six-lag model with wind850 histories improves held-out SOI change R² by >0.01 versus omission. | inconclusive |
| T4 | 1 | test | tests H4 with `test_edges.py`: STAT H4 0.070292047485 | supported |
| T5 | 1 | test | tests H5 with `test_edges.py`: STAT H5 0.114710131752 | supported |
| T6 | 1 | test | tests H6 with `test_edges.py`: STAT H6 0.085965708204 | supported |
| H7 | 2 | hypothesis | A regularized quadratic function of the current four indices predicts one-month changes better than a linear VAR(1) on temporally held-out portions of the training period. · predicts: Across two expanding-window held-out blocks within 1980–2009, quadratic features yield mean four-variable change R²  | inconclusive |
| T7 | 2 | test | Quadratic state features did not improve the blocked temporal prediction score; both folds favored the linear model. | refuted |
| H8 | 2 | hypothesis | A ridge-regularized linear state-to-change model improves held-out change R² over ordinary least squares across the two chronological training folds. · predicts: Mean four-variable R² gain for ridge alpha 1 over OLS is greater than 0.005 on the two blocked folds. | inconclusive |
| T8 | 2 | test | Ridge alpha 1 gave a very small positive mean blocked-fold gain, below the preregistered practically meaningful threshold. | refuted |

Sessions: [s01](20261204-133218-study-climate-structured-5862-c003-five-systems-fresh-r0/s01.md) · [s02](20261204-133218-study-climate-structured-5862-c003-five-systems-fresh-r0/s02.md)

## The agent's notes at the end

```
# Episode 2 notes

## Workflow and data
- Raw NOAA files remained available. The previous report/parser (`report.py`) correctly joined the monthly series for Jan 1980–Dec 2015: Niño3.4 and SOI are yearly rows with 12 monthly values, SOI has -99.99 missing codes; WWV is YYYYMM and its third (anomaly) column must be divided by 1e14; WPAC has multiple sections and the ANOMALY section is the relevant one. Canonical CSVs are 360 train points (1980–2009) and 72 validation points (2010–2015).
- Existing O1 and conditional six-lag tests from episode 1 are in `lab.jsonl`. H1/H4/H5/H6 were supported (held-out omission gains 0.080462, 0.070292, 0.114710, 0.085966, respectively); H2/H3 were refuted.

## Episode 2 tests and modeling
- H7 tested quadratic features against standardized linear regressions on two expanding temporal folds; gains were -0.02778 and -0.02597, mean -0.02688. Do not use this test as evidence that every possible nonlinearity is absent; the result only argues against this simple regularized quadratic model at the tested setup.
- H8 tested ridge alpha=1 against OLS on the same folds. Mean gain was +0.000733, below the pre-registered +0.005 criterion, so no practically meaningful improvement was supported.
- First submission used a full-training ridge-one linear VAR-style model and scored validation one-step change R² 0.0921, below the stated VAR reference 0.155.
- Following the first submission, exploratory checks over fitting windows and regularization suggested more recent training data was useful; the final model fit the most recent 60 training observations with standardized ridge alpha=10. Submission 2 scored 0.1956, better than submission 1 by 0.1035 and above the reference by 0.0406. Exploratory locally computed validation scores did not exactly match the harness feedback, so use submission feedback as authoritative and do not assume a local metric implementation is fully aligned.
- Model API takes only current-state rows: multi-lag histories cannot be used at prediction time. Current `model.py` predicts a linear state change and returns current state plus change; `equations.json` has the same change coefficients. Graph JSON includes only the four supported conditional predictive edges.

## For continuation
- Preserve the parser and report but independently verify exact month alignment, transition boundaries, and score implementation before trusting local validation estimates.
- Try regime-adaptive/rolling fits only with chronologically blocked training checks and enough regularization; the 60-point window won once on the official validation feedback but could overfit that particular validation regime. Keep a full-training or medium-window model as a robustness comparison.
- For causal graph work, distinguish six-lag predictive evidence from intervention causality and do not infer absent edges from low power or omitted contemporaneous mechanisms.
```
