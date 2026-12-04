# Tuning: conditional Granger on `tier0-hard`

Grid of 27 settings, each scored by mean AUROC on 96 search and validation systems (held-out never used). Chosen: lags 2, ridge 0.0, score F (0.870) → `granger_tuned_tier0-hard.py`.

| lags | ridge | score | mean AUROC (search + validation) |
|---|---|---|---|
| 2 | 0.0 | F | 0.870 |
| 2 | 0.0 | pr2 | 0.870 |
| 2 | 0.0 | logp | 0.870 |
| 2 | 1.0 | F | 0.870 |
| 2 | 1.0 | pr2 | 0.870 |
| 2 | 1.0 | logp | 0.870 |
| 2 | 10.0 | F | 0.866 |
| 2 | 10.0 | pr2 | 0.866 |
| 2 | 10.0 | logp | 0.866 |
| 1 | 0.0 | F | 0.866 |
| 1 | 0.0 | pr2 | 0.866 |
| 1 | 0.0 | logp | 0.866 |
| 1 | 1.0 | F | 0.866 |
| 1 | 1.0 | pr2 | 0.866 |
| 1 | 1.0 | logp | 0.866 |
| 1 | 10.0 | F | 0.860 |
| 1 | 10.0 | pr2 | 0.860 |
| 1 | 10.0 | logp | 0.860 |
| 3 | 10.0 | F | 0.843 |
| 3 | 10.0 | pr2 | 0.843 |
| 3 | 10.0 | logp | 0.843 |
| 3 | 0.0 | F | 0.839 |
| 3 | 0.0 | pr2 | 0.839 |
| 3 | 0.0 | logp | 0.839 |
| 3 | 1.0 | F | 0.839 |
| 3 | 1.0 | pr2 | 0.839 |
| 3 | 1.0 | logp | 0.839 |
