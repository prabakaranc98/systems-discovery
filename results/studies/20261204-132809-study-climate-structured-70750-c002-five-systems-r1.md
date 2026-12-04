# Study: climate · `20261204-132809-study-climate-structured-70750-c002-five-systems-r1`

Experiment E007 · harness agent-study 0.3.1 · model `gpt-6-luna` · 2 episodes · $0.0611 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.667 | – | 0.205 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.212 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.207 | 0.205 | 0.667 | – | An ENSO state-only, regularized quadratic change model captures useful one-step dynamics; the submitted graph conservatively retains the held-out conditional-predictive WWV→Niño3.4 and Niño3.4→SOI links. NOAA files were  |
| 2 | 2 | 0.062 | -0.073 | 0.667 | – | State-only quadratic ridge dynamics trained on 1980–2009. The equations are regularized predictive monthly changes, not uniquely identified mechanistic laws. The sparse graph retains WWV→Niño3.4 and Niño3.4→SOI because W |

## Discovery trace (lab notebook)

2 observations, 6 hypotheses (4 supported, 2 refuted), 6 tests, 1 decisions; 133 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Parsed NOAA source layouts and aligned monthly 1980–2015 records: all 432 months complete and contiguous, no missing values. Units: Niño3.4 °C; WWV anomaly column divided by 1e14 m³; west-Pacific 850-hPa wind ANOMALY m/s; SOI index points. Ranges (min,max): Niño (-2.08,2.61), WWV (-4.7369,3.1171), w | inconclusive |
| H1 | 1 | hypothesis | A regularized quadratic state-only model predicts one-month changes materially better than a linear VAR(1) on the prescribed 2010–2015 validation period. · predicts: Using 1980–2009 to fit standardized features and targets, a fixed ridge penalty of 100 on quadratic polynomial features will raise mea | inconclusive |
| T1 | 1 | test | tests H1 with `test_h1.py`: linear per-variable change-R² [0.264058, 0.337681, 0.046986, 0.185402]; quadratic [0.266414, 0.348374, 0.049109, 0.181026]; mean gain 0.002699 on 72 validation transitions. | refuted |
| H2 | 1 | hypothesis | Warm-water-volume anomaly has a direct predictive influence on subsequent Niño3.4 changes, beyond the current Niño3.4, wind and SOI values. · predicts: Removing current WWV from a regularized linear one-step model will reduce Niño3.4 change-R² by more than 0.005 on 2010–2015. | inconclusive |
| T2 | 1 | test | tests H2 with `test_h2.py`: full-model Niño3.4 validation change-R² 0.264058; omitting WWV gives 0.112635; ablation loss 0.151423. | supported |
| H3 | 1 | hypothesis | Current Niño3.4 anomaly adds predictive information for the next west-Pacific 850-hPa wind-anomaly change beyond the other three current indices. · predicts: The full linear one-step model will exceed the ablated model without Niño3.4 by more than 0.005 wind850 validation change-R². | inconclusive |
| T3 | 1 | test | tests H3 with `test_h3.py`: full wind850 validation change-R² 0.046986; omitting Niño3.4 gives 0.054747; gain -0.007761. | refuted |
| H4 | 1 | hypothesis | Current Niño3.4 carries incremental predictive information for subsequent SOI changes after conditioning on WWV, wind850 and current SOI. · predicts: The full standardized linear ridge model will have more than 0.005 higher heldout SOI change-R² than the same model without Niño3.4. | inconclusive |
| T4 | 1 | test | tests H4 with `test_h4.py`: full SOI validation change-R² 0.185402; omitting Niño3.4 gives 0.138901; ablation loss 0.046502. | supported |
| O2 | 2 | observation | Re-read the four native NOAA files and aligned 1980–2015: 432/432 complete contiguous months, zero missing cells. Units: Niño3.4 °C, WWV anomaly /1e14 m³, west Pacific 850-hPa ANOMALY m/s, SOI index points. Ranges: Niño [-2.08,2.61], WWV [-4.736913,3.117105], wind [-3.1,2.5], SOI [-6,4.8]. Lag-1 aut | inconclusive |
| H5 | 2 | hypothesis | Within-period blocked validation supports stronger shrinkage than the previous quadratic ridge penalty α=100 for state-only monthly ENSO change prediction. · predicts: Using only transitions through 2009 and two forward blocks (fit through 1999/test 2000–2004; fit through 2004/test 2005–2009), degre | inconclusive |
| T5 | 2 | test | tests H5 with `test_h5.py`: Pooled blocked mean change-R² was 0.264895 at α=10, 0.258628 at 30, 0.206835 at 100, 0.130732 at 300, and 0.059696 at 1000. Best α=10; improvement over α=100 = 0.058060. | supported |
| H6 | 2 | hypothesis | WWV→Niño3.4 and Niño3.4→SOI are conditional predictive links that persist across forward blocked periods, beyond correlations in the full state. · predicts: In the 2000–2004 and 2005–2009 held-out blocks, using α=10 quadratic ridge, removing WWV will lower pooled change-R² for Niño3.4 and removing N | inconclusive |
| T6 | 2 | test | tests H6 with `test_h6.py`: Pooled blocked Niño3.4 change-R² was 0.028929 full and 0.001081 without WWV (loss 0.027848). SOI change-R² was 0.236431 full and 0.218303 without Niño3.4 (loss 0.018129). Minimum loss = 0.018129. | supported |
| D1 | 2 | decision | Shifted from simply repeating the previous α=100 quadratic submission to α=10 quadratic ridge. This choice was pre-registered and supported by forward blocked folds within 1980–2009 (H5); it is not tuned on the 2010–2015 validation score. Keep the same state-only model family because the interface s | inconclusive |

Sessions: [s01](20261204-132809-study-climate-structured-70750-c002-five-systems-r1/s01.md) · [s02](20261204-132809-study-climate-structured-70750-c002-five-systems-r1/s02.md)

## The agent's notes at the end

```
d `nina34.anom.data` and `soi.data` as year + 12 months; WWV used its third (anomaly) column / 1e14; WPAC850 used the ANOMALY section. Aligned 1980–2015 gave 432 complete contiguous months, no missing cells.
- Submitted standardized degree-2 polynomial ridge on state values, trained on transitions ending by 2009, as a stateless next-state predictor. Submission #1 validation one-step R² was 0.2073 (reference linear VAR 0.155).
- With the same local α=100 methodology, quadratic model gained only 0.0027 mean change-R² over linear on 2010–15; evidence for quadratic advantage is weak and does not meet a pre-registered +0.02 criterion.
- Held-out feature ablations supported a strong conditional predictive WWV→Niño3.4 contribution (Niño ΔR² fell 0.151 when WWV omitted) and Niño3.4→SOI (SOI ΔR² fell 0.0465). Niño3.4 omission slightly improved wind850 predictions; do not infer that edge from these results. These are predictive links, not intervention-proven causal directions, and correlated proxies remain a concern.
- Next: if budget allows, test stability of edge ablations across separate blocked periods and across modest model choices; compare ridge penalties using train-only blocked folds. Keep a simple polynomial/ridge state model unless the prediction interface explicitly accepts history. Avoid over-interpreting synchronous associations among wind and SOI.

Episode 2 update:
- Repeated the native-file report: alignment/parsing still gives 432 complete monthly rows (1980–2015); no missing values. The strong persistence and cross-series associations remain important cautions for causal interpretation.
- Tested degree-2 ridge penalties on two forward blocks ending before the prescribed validation window. Mean pooled change-R² was α=10: 0.2649, α=30: 0.2586, α=100: 0.2068, α=300: 0.1307, α=1000: 0.0597. This supported a preregistered >0.01 gain for lower shrinkage over α=100 in those blocks, but the selection was based on just two historical blocks and is exposed to ENSO regime variation.
- Blocked feature-deletion analysis at α=10 found full-minus-ablated pooled R² losses of 0.0278 for WWV→Niño3.4 and 0.0181 for Niño3.4→SOI. This strengthens evidence for conditional predictive relevance, not intervention causation; latent state/proxy confounding, serial dependence, and nonlinear feature deletion remain plausible.
- Crucial out-of-sample warning: the α=10 quadratic model submission scored only 0.0619 on 2010–2015 (below the α=100 submission from episode 1, 0.2073, and VAR reference 0.155). The forward folds did not anticipate the late-period regime. Do not select low α from the historical folds alone. The workspace coefficients have since been reset to α=100, but the final submitted model in this episode was α=10; no further submission was made.
- Graph stays sparse: WWV→Niño3.4 and Niño3.4→SOI; treat both as candidate predictive edges only. Existing quadratic coefficients across variables should not be mistaken for independently established graph edges.
```
