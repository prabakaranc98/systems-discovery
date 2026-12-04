# Study: chain3 · `20261204-152744-study-chain3-structured-0.4-5045-m001-g2c2-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0453 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 38% / 25% | 0.165 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.165 |
| SINDy (equations, model) | – | 100% / 14% | 0.168 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.164 | 0.165 | 1.000 | 38% / 25% | The best-supported predictive structure is a four-edge interaction network: s2→s1, s1→s2, s2→s3, s3→s2. These links improved grouped held-out prediction of changes; the weak s3→s1 and s1→s3 links had near-zero ablation g |
| 2 | 2 | 0.164 | 0.165 | 1.000 | 38% / 25% | A linear drift model on the three observed states is retained as a parsimonious predictive approximation. Leave-one-recording-out results support useful predictive directions s2→s1 and s1→s2 (H2), and s2↔s3 (H3), but the |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (3 supported, 3 refuted), 6 tests, 2 decisions; 159 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Read train (3 recordings, 2500 samples each) and validation (2, 2500 each), dt=0.1 throughout, no missing values; variables dimensionless. Train ranges s1 1.070–3.763, s2 0.0763–2.410, s3 0.658–2.685. Validation wider range s1 0.079–5.033, s2 0.001–3.861, s3 0.001–2.690. Lag-one autocorrelations nea | inconclusive |
| H1 | 1 | hypothesis | A cubic polynomial state-dependent drift model predicts one-step changes better than a linear drift model on unseen recordings, indicating meaningful nonlinear dynamics beyond linear VAR. · predicts: Leave-one-recording-out cross-validated change R² averaged over variables is at least 0.01 higher fo | inconclusive |
| T1 | 1 | test | tests H1 with `polytest.py`: LO recording out mean change R²: degree 1 = 0.17990909146218634; degree 3 = 0.18688309195567152; difference = 0.006974000493485011. Per-variable degree-1 [0.282735,0.180294,0.076698], degree-3 [0.288122,0.196956,0.075571]. | refuted |
| H2 | 1 | hypothesis | Including s2 when forecasting s1 change and including s1 when forecasting s2 change improve prediction across held-out recordings. · predicts: Both cross-variable additions improve pooled held-out change R² by more than 0.01 relative to each target's own-state model. | inconclusive |
| T2 | 1 | test | tests H2 with `edgetest.py`: Held-out ΔR² gain s2→s1 = 0.2766781079272853 (baseline 0.005178359817200717, full 0.28185646774448603); s1→s2 = 0.11832541730370039 (baseline 0.008236115515733444, full 0.12656153281943383); minimum gain = 0.11832541730370039. | supported |
| H3 | 1 | hypothesis | s2 and s3 each add useful predictive information for the other's one-step change, beyond the target's own state and the other measured variable. · predicts: In grouped leave-one-recording-out full linear models, deleting either candidate cross-variable predictor decreases pooled held-out change R² b | inconclusive |
| T3 | 1 | test | tests H3 with `screen.py`: Incremental held-out R²: s2→s3 0.05865128914776245; s3→s2 0.05373228057220735; minimum = 0.05373228057220735. Other screened source gains: s2→s1 0.2578485923984106, s3→s1 0.0008789640553282203, s1→s2 0.11155483935534707, s1→s3 -0.0001455808113243988. | supported |
| H4 | 2 | hypothesis | The two previously unaddressed directions, s3→s1 and s1→s3, add no practically useful one-step predictive information beyond the other measured states under a linear drift screen. · predicts: The maximum of their leave-one-recording-out incremental R² gains is < 0.01. | inconclusive |
| T4 | 2 | test | tests H4 with `untested_edges.py`: gains {'s3->s1': 0.0008789640553282203, 's1->s3': -0.0001455808113243988}; max_gain 0.0008789640553282203 | supported |
| H5 | 2 | hypothesis | A low-complexity quadratic drift model predicts one-step changes better on unseen recordings than the linear drift model by a practically meaningful margin. · predicts: The leave-one-recording-out mean change R² improvement of a degree-2 polynomial feature model over degree 1 exceeds 0.01. · refines | inconclusive |
| T5 | 2 | test | tests H5 with `quadtest.py`: r2_degree1 [0.2827354317998142, 0.18029381339164263, 0.07669802919510216]; r2_degree2 [0.2908698454304547, 0.19751930549935603, 0.07793183449902852]; mean_gain 0.008864570347426751 | refuted |
| H6 | 2 | hypothesis | Using log-transformed positive state values as the drift predictors generalizes better than the linear-state drift model across held-out recordings. · predicts: The mean LO-recording-out one-step change R² gain of a linear-in-log-state feature model over linear-state features exceeds 0.01. · refines | inconclusive |
| T6 | 2 | test | tests H6 with `logtest.py`: r2_raw [0.2827354317998141, 0.18029381339164297, 0.07669802919510171]; r2_log [0.26063778692455275, 0.18510511561170284, 0.07194686660802474]; mean_gain -0.0073458350807594774 | refuted |
| D1 | 2 | decision | Keep the episode-1 linear drift/Euler one-step model and its four predictive edges for submission. Whole-recording-out tests found no threshold-clearing gain for cubic (H1), quadratic (H5), or log-state (H6) alternatives, while the two previously uncovered cross-directions each gained <0.01 (H4). Tr | inconclusive |
| D2 | 2 | decision | For the final graph, include all six ordered pairs rather than omit s3→s1 and s1→s3: H4 only tests practical linear predictive contribution, not causal absence. Keep these two at very low confidence (0.08 and 0.06) and the four supported predictive directions higher. The training-only check shows st | inconclusive |

Sessions: [s01](20261204-152744-study-chain3-structured-0.4-5045-m001-g2c2-r1/s01.md) · [s02](20261204-152744-study-chain3-structured-0.4-5045-m001-g2c2-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

Data: 3 independent train recordings and 2 validation recordings, 2500 rows each, dt=0.1, complete/no missing. Variables dimensionless and strictly positive in the reported ranges (validation has much broader excursions, incl. values near 0). Strong lag-1 autocorrelation; don't treat rows as independent or difference across runs.

Protocol results:
- H1 (cubic polynomial beats linear by >0.01 in LO-recording-out change R²): refuted. Linear mean R² 0.179909; cubic 0.186883; difference 0.006974.
- H2 (cross predictor s2→s1 and s1→s2 each aid held-out change prediction): supported as prediction, not proof of direct causality. Gain in pooled LO-run change R²: 0.276678 and 0.118325.
- H3 (s2↔s3 predictive links): supported as prediction. Full-model ablation gains: s2→s3 0.058651, s3→s2 0.053732. Screening gave s3→s1 0.000879 and s1→s3 -0.000146 (do not overread as definitive absence).

Submitted linear drift / Euler one-step model with four-edge graph. Validation one-step R² = 0.1639, exactly the stated linear VAR reference at displayed precision; no gain demonstrated. Equations and model files are in workspace. Next episode: first run check() if available; use remaining submission to test improved nonlinear transformations or regularization based on grouped training CV, then submit calibrated/runnable files. Especially test log-state or low-complexity nonlinear drift and whether these generalize across entire recordings; avoid interpreting cross-validation prediction as intervention evidence. Consider boundary behavior since validation includes near-zero states outside train range. Keep graph scores ranked and label edges provisional.
```
