# Study: climate · `20261204-141508-study-climate-structured-0.4-90716-c006-v04-sol-r0`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-sol` · 2 episodes · $0.9643 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.944 | – | 0.295 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.173 | 0.228 | 0.944 | – | ENSO monthly changes are approximately a stable four-variable linear feedback system: Niño 3.4 and WWV mutually interact, other climate indices have ranked conditional influences, with coefficients regularized for chrono |
| 2 (chosen) | 2 | 0.237 | 0.295 | 0.944 | – | WWV-Niño recharge and nino-driven atmospheric coupling with conditional linear monthly change. Recent regime fit better chronological backtests, so use 180-month ridge coefficients; untested graph pairs ranked by previou |

## Discovery trace (lab notebook)

1 observations, 7 hypotheses (5 supported, 2 refuted), 7 tests, 1 decisions; 140 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed native NOAA monthly files; wind uses ANOMALY not ORIGINAL/STANDARDIZED; WWV anomaly divided by 1e14. 198001–201512 aligned 432 monthly rows; train 360, validation 72. Native missing codes excluded. Strong persistence and wind/temperature cross correlations. Script writes aligned CSV files. | inconclusive |
| H1 | 1 | hypothesis | WWV drives Niño 3.4 monthly change and Niño 3.4 drives WWV change after controlling concurrent wind and SOI. · predicts: Both conditional regression coefficients differ from zero with HAC-adjusted significance; maximum p < 0.01. | inconclusive |
| T1 | 1 | test | HAC linear regression identifies mutually significant WWV–Niño feedback; direct conditional associations, not proven physical intervention. | supported |
| H2 | 1 | hypothesis | Quadratic state interactions improve out-of-period prediction of monthly index changes relative to a linear VAR(1). · predicts: On train-only chronological 2000–2004 and 2005–2009 blocks, best prespecified quadratic ridge with coefficient penalty 10 improves average pooled change R² by >0.01 over li | inconclusive |
| T2 | 1 | test | Nonlinear quadratic did not beat linear in chronological training backtests. | refuted |
| D1 | 1 | decision | Chronological folds fail to establish nonlinear benefit; prioritize stable regularized linear VAR, with all source-target pairs ranked by HAC p rather than treating non-significance as demonstrated absence. | inconclusive |
| H3 | 1 | hypothesis | A regularized linear four-state system predicts positive and material out-of-time monthly changes. · predicts: Chronological 2000–04 and 2005–09 backtests give mean four-variable R² change above 0.15. | inconclusive |
| T3 | 1 | test | Chronological heldout mean R² for degree1 ridge alpha10 0.2659; variable-wise [0.216,0.29,0.171,0.386]. | supported |
| H4 | 2 | hypothesis | A Gaussian RBF ridge correction to the baseline linear monthly-change dynamics improves out-of-period predictions. · predicts: Pooled chronological 2000–2009 mean change R² for prechosen gamma 0.15, alpha 10 exceeds ridge linear alpha 10 by 0.01. · refines H3 | inconclusive |
| T4 | 2 | test | Small RBF improvement fails preregistered material-gain criterion. | refuted |
| H5 | 2 | hypothesis | Conditional monthly relationships Niño 3.4 → wind850 and SOI, and wind850 → WWV are nonzero after adjustment for remaining state indices. · predicts: In separate HAC regressions of monthly changes on all four contemporaneous indices, all three directional source coefficients have two-sided p<0.01. | inconclusive |
| T5 | 2 | test | Three conditional HAC associations survive pre-registered joint maximum-p threshold. | supported |
| H6 | 2 | hypothesis | Ridge linear fits using only the 15 most recent years of each fold outperform the full-history ridge on chronological holdouts. · predicts: Pooled 2000–2009 held-out mean change R² of recent-history model exceeds full history by 0.01. · refines H3 | inconclusive |
| T6 | 2 | test | Recent-only linear regression improves every target in chronological backtests. | supported |
| H7 | 2 | hypothesis | Most recent 120 months of training fit better than 180 months in forward prediction. · predicts: Pooled held-out 2000–2009 mean change R² using 120-month fits exceeds 180-month fits by 0.01. · refines H6 | inconclusive |
| T7 | 2 | test | Two chronological blocks favor 120-month training history. | supported |

Sessions: [s01](20261204-141508-study-climate-structured-0.4-90716-c006-v04-sol-r0/s01.md) · [s02](20261204-141508-study-climate-structured-0.4-90716-c006-v04-sol-r0/s02.md)

## The agent's notes at the end

```
Episode 2: H4 Gaussian RBF ridge residual correction gave chronological CV +.00952 mean change R², below preregistered +.01 threshold (refuted prediction improvement; not evidence no nonlinearity). H5 HAC (six lags) joint max p 1.893e-6 supports conditional Niño→wind850, Niño→SOI, wind850→WWV. H6 recent 180-month ridge CV .29067 vs full-history .26588; validated .2375, up from baseline .1727. H7 recent 120-month ridge CV .31368 vs 180-month .29067. 120-month model.py/equations.json produced by recent_build.py; submit it if possible, truth-free check first. Be cautious: two highly overlapping backtests may reflect era-specific selection rather than durable effect. Graph includes all 12 candidate ordered pairs, scores from full-history HAC. Parse native files via report.py; training data/train.csv and validation.csv already built. Final artifacts should remain mutually consistent.
```
