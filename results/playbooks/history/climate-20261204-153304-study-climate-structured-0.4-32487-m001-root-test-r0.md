## Strategy
- For native monthly files, inspect the exact layout before parsing; explicitly select the correct section (e.g. ANOMALY, not ORIGINAL), convert units, align by YYYYMM, and report missingness, train/validation counts, ranges, autocorrelations, and lagged correlations.
- Record hypotheses before tests. Use conditional regressions with several lags of all measured variables, robust HAC or block-based inference for serially dependent time series, and correct for the planned family of tests. Significant lagged prediction is not proof of direct physical causation. A nonsignificant existence test is inconclusive, not evidence of no edge.
- Screen nonlinear models using forward-chaining folds within training only; compare against a linear baseline, penalize and avoid using validation for feature selection. Keep parsimonious models if nonlinear terms fail to generalize.
- Run the training-only stability/rollout check before submission. Check graph schema and coverage; include all tested pairs appropriately, do not claim absent edges without an absence test, and avoid listing self links if the expected coverage is non-self ordered pairs.

## Findings
- ENSO data here contain 432 complete monthly observations 1980-01–2015-12, with 360 train months and 72 validation months; no missing values after aligning the four raw files.
- Conditional three-lag HAC tests support WWV -> Niño3.4 and Niño3.4 -> SOI predictive links; evidence is conditional predictive, not proof of physical causal direction. Niño3.4 -> wind850 and SOI -> Niño3.4 were inconclusive.
- Quadratic state terms failed forward-chaining prediction comparison versus linear model (mean change R² difference −0.043). The fitted linear state-change model received training check scores of 0.220 one-step and 0.551 for 10-step rollout; 3-SD perturbation was bounded to 1.25 data ranges over 10 steps.
