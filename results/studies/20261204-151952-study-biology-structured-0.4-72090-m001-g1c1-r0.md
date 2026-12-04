# Study: biology · `20261204-151952-study-biology-structured-0.4-72090-m001-g1c1-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0490 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1981877, Requested 18717. Please try again in 18ms. Visit 

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.596 | – | -2.037 |
| Granger (graph) · VAR(1) (model) | 0.753 | – | -1.967 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | -1.557 | -2.037 | 0.596 | – | Three short train recordings and one validation recording show that source levels G1 and G7 improve held-recording prediction of changes in G5 and G3 conditional on target level and a polynomial time trend; this predicti |

## Discovery trace (lab notebook)

1 observations, 5 hypotheses (4 supported, 1 refuted), 5 tests, 2 decisions; 190 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 recordings ×21 rows (63), validation 1×21; 10 normalized expression variables, time step 50 s. No missing. Printed ranges, within-record lag-1 autocorrelations and pooled within-record lagged correlations are in data_report.py output. Extremely small n recordings; pooled lag correlations | inconclusive |
| D1 | 1 | decision | Coverage ledger: candidate branches are (i) abrupt post-500 recovery in G1/G7/G8, likely common intervention timing (not evidence for pairwise edges); (ii) lagged predictive candidates G1→G5, G2→G8, G7→G3; (iii) the remaining 87 ordered pairs and alternative drivers are untested. Because there are o | inconclusive |
| H1 | 1 | hypothesis | At least one of the screened lagged pairs G1→G5, G2→G8, G7→G3 improves prediction of the target's next-step change on a held-out training recording beyond target level and common time trend; this is a predictive group claim, not a direct causal edge claim. · predicts: In leave-one-recording-out pred | inconclusive |
| T1 | 1 | test | tests H1 with `test_screened_prediction.py`: LOO recording relative MSE reductions: G1→G5 0.4394 (baseline MSE 0.00818, augmented 0.00458); G2→G8 -0.0613 (0.04181→0.04437); G7→G3 0.4688 (0.00925→0.00491). Maximum = 0.4688125. | supported |
| H2 | 1 | hypothesis | The G1 expression increment is larger in the first sampled interval after perturbation removal (500→550 s) than in the preceding interval (450→500 s), averaged over the three training recordings. This is a timing-associated response, not a G1→other-gene edge. · predicts: The mean across recordings o | inconclusive |
| T2 | 1 | test | tests H2 with `test_release_response.py`: Per-recording post-minus-pre G1 increment differences: 0.403563, 0.177864, 0.346961; mean 0.3094627 normalized units, above the registered 0.15 threshold. | supported |
| H3 | 1 | hypothesis | Among G1→G5 and G7→G3, at least one adds predictive information about target one-step changes in the untouched validation recording beyond target level and polynomial time trend, when fit on all training recordings. This tests prediction only. · predicts: The maximum validation relative MSE reductio | inconclusive |
| T3 | 1 | test | tests H3 with `test_validation_prediction.py`: Independent validation recording relative MSE reductions: G1→G5 0.42447 (baseline 0.0028831, augmented 0.0016593); G7→G3 0.71284 (baseline 0.0060759, augmented 0.0017448). Maximum 0.7128393. | supported |
| D2 | 2 | decision | Episode 2 coverage ledger carried forward: G1→G5 and G7→G3 have replicated predictive evidence (H1/H3) but no direct-edge decision; G2→G8 had weak/negative screened predictive gain but existence remains unresolved; G1 post-release response H2 is descriptive only; the other 87 ordered pairs were unte | inconclusive |
| H4 | 2 | hypothesis | At least one of the 90 non-self lagged gene pairs has conditional predictive association with the target's next change after controlling the target's current expression, exact sampling-time effects, and recording offsets; this screens the unexamined driver class and is not a direct causal-edge claim | inconclusive |
| T4 | 2 | test | tests H4 with `test_conditional_allpairs.py`: Observed maximum partial R²=0.384329 (G1→G5); strongest pairs also included G7→G5 (0.256589), G7→G3 (0.233888), G5→G4 (0.229757), G8→G6 (0.224790). Enumerated 8,000 within-recording circular-shift combinations; familywise randomization p=0.00025. | supported |
| H5 | 2 | hypothesis | In the untouched validation trajectory, G1's 500→550 increment exceeds its preceding 450→500 increment by more than 0.15 expression units, replicating the specific release-associated magnitude pattern from H2 on a held-out recording. · predicts: The validation recording's paired post-minus-pre G1 in | inconclusive |
| T5 | 2 | test | tests H5 with `test_release_validation.py`: The validation trajectory's G1 post-minus-pre increment contrast is 0.015899, below the preregistered 0.15 threshold. | refuted |

Sessions: [s01](20261204-151952-study-biology-structured-0.4-72090-m001-g1c1-r0/s01.md) · [s02](20261204-151952-study-biology-structured-0.4-72090-m001-g1c1-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 carry-forward (DREAM4 10-gene system)

## Evidence and state
- Data report: train = 3 recordings × 21 points; validation = 1 × 21; 10 normalized genes, 50 s spacing; no missing data. Only 60 train transitions. Large within- and across-gene lag correlations are strongly vulnerable to common perturbation trajectories.
- Supported H1 (predictive group, not causal existence): leave-one-recording-out prediction, using target level + linear/quadratic time as baseline, found relative MSE gains G1→G5 0.439, G2→G8 -0.061, G7→G3 0.469; group max > 0.02. Candidate selection followed correlation screening, so winner-selection optimism remains.
- Supported H3 (prediction, not causality): on the independent validation recording the same model comparison gave gains G1→G5 0.424 and G7→G3 0.713. Confirms predictive value for one trajectory, not direct effects; one validation recording and candidate selection limit inference.
- Supported H2 (descriptive magnitude only): G1's post-removal (500→550) increment minus preceding (450→500) increment averaged 0.3095 across three train recordings (individual values 0.404, 0.178, 0.347). Exploratory, noticed by inspecting data; no control/randomization and no edge inference.
- No individual causal edge existence or absence has been decided. No tested absence. Untested pairs are not absences.
- Submission #1 used ridge linear delta prediction, validation one-step R² = -1.5571 (better than provided VAR reference -1.8144 but still poor). Training check: mean change R² one step 0.417 and 10-step rollout 0.623; 1-SD push max 0.94× data range, 3-SD push 1.64×. Equations contained 110 terms. These checks do not validate causal dynamics.

## Coverage ledger / next actions
- Candidate predictive branch G1→G5: predictive association supported (H1/H3); direct conditional causal edge unresolved.
- Candidate predictive branch G7→G3: predictive association supported (H1/H3); direct conditional causal edge unresolved.
- G2→G8: screened, no held-recording predictive gain; this does NOT refute existence, and direct edge is unresolved.
- Release-time G1 response: descriptive H2 only; possible shared intervention-time response, not a driver edge.
- Other 87 non-self ordered gene pairs were not investigated. No verified absences.
- Episode 2: explicitly carry the branches above and investigate a different driver class or rival before predictor tuning. Use intervention/perturbation contrasts if perturbation identities allow; otherwise seek conditional direct-effect tests with recording-held-out confirmation, honest error control and explicit confounding caveats. Avoid interpreting shared trends or predictive group results as pairwise causal edges.
- Fix graph construction: episode-1 graph accidentally included 100 pairs (including 10 self-pairs) though the check expected 90 non-self ordered pairs. Check graph coverage/pair count before next submit. All pairs had only screening/provisional scores; do not imply tested absences.
```
