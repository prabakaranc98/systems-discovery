# Study: grid · `20261204-150039-study-grid-structured-0.4-87370-c009-gen3-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0704 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 60% | 0.575 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.587 | 0.575 | 1.000 | 100% / 60% | A compact candidate network model uses phase-difference terms for the six training-screened bus-pair associations and relative-frequency kinematic terms for phase increments. H2 supports conditional out-of-sample predict |

## Discovery trace (lab notebook)

2 observations, 3 hypotheses (3 supported), 3 tests, 3 decisions; 216 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Data report; copied output from report.py exactly:
FILE data/train.csv cleaning: native CSV used directly; no rows removed or values imputed; lags constructed within recording only
columns ['w1', 'w2', 'w3', 'w4', 'w5', 'phi2', 'phi3', 'phi4', 'phi5'] units: t=s, w1..w5=frequency deviations (unit un | inconclusive |
| O2 | 1 | observation | Correction to prior report transcription: several entries in the copied matrix were mistyped. The exact output from immediately rerunning report.py is saved in report.txt and is authoritative. It gives full ranges, missingness, per-recording autocorrelations and lagged correlations for train and val | inconclusive |
| H1 | 1 | hypothesis | At least one candidate undirected bus pair has a pairwise phase-difference term that improves in-sample prediction of frequency increments, conditional on contemporaneous frequencies and the other phase terms for that target equation. This is a broad predictive screen, not an identified causal effec | inconclusive |
| T1 | 1 | test | tests H1 with `screen.py`: python screen.py: reduced RSS=96006.3151032003; full RSS=70710.02595228182; q=20; df2=199900; screen F=3575.6797803193426. By target, coefficients in candidate-order bus list: w1 [1.88574,-0.06621,0.22070,1.92548]; w2 [2.07316,2.10155,1.88680,-0.07453]; w3 [0.02983,1.90026 | supported |
| H2 | 1 | hypothesis | Every one of the six screened pairwise connections {1-2, 1-5, 2-3, 2-4, 3-4, 4-5} improves conditional prediction of frequency derivatives at both endpoint buses, when controlling all current frequencies and the other candidate sine terms. This is predictive conditional support, not proof of direct  | inconclusive |
| T2 | 1 | test | tests H2 with `confirm_edges.py`: pair 1 2 target 1 mean_sse_improvement 0.0675824 lower_bonf 0.0364942 upper_bonf 0.1041095 fit_coeff 1.885741
pair 1 5 target 1 mean_sse_improvement 0.0650498 lower_bonf 0.0329512 upper_bonf 0.0978762 fit_coeff 1.925477
pair 1 2 target 2 mean_sse_improvement 0.09615 | supported |
| H3 | 2 | hypothesis | Each measured phase angle phi_i (i=2..5) has a one-step increment that is usefully predicted by the relative-frequency kinematic term 0.05*(w_i-w1), beyond persistence. · predicts: On held-out training recording 0, for each of the four phase targets, the relative-frequency predictor reduces mean squ | inconclusive |
| T3 | 2 | test | tests H3 with `test_kinematics.py`: phi 2 n 3999 mean_sse_improvement 0.00063573283765 lower_bonf 0.00048286659409
phi 3 n 3999 mean_sse_improvement 0.000610588825325 lower_bonf 0.000452685621653
phi 4 n 3999 mean_sse_improvement 0.000701267696898 lower_bonf 0.000514383540448
phi 5 n 3999 mean_sse_i | supported |
| D1 | 2 | decision | Following the episode-two agenda, tested the previously unexamined frequency-to-phase kinematic prediction class rather than re-screening the six phase coupling pairs. Treat H2's six supported statements strictly as conditional predictive associations, not identified physical edges; do not declare w | inconclusive |
| D2 | 2 | decision | Candidate model check is credible on the registered training diagnostics: 1-step rollout change R²=0.579, 10-step=0.860; largest moves after 10 steps are 0.61 and 0.77 of data range for 1- and 3-SD pushes, with 50 terms and all 72 directed pairs ranked. No consequential rollout or stability failure  | inconclusive |
| D3 | 2 | decision | Submitted the candidate once with H2 and H3 as its only tested-hypothesis citations. Validation one-step R² was 0.5873 versus the supplied VAR(1) reference 0.5880. This is a small predictive difference and validation feedback is not evidence about graph or causal truth; do not tune graph claims or r | inconclusive |

Sessions: [s01](20261204-150039-study-grid-structured-0.4-87370-c009-gen3-r1/s01.md) · [s02](20261204-150039-study-grid-structured-0.4-87370-c009-gen3-r1/s02.md)

## The agent's notes at the end

```
# Episode 1 notes
- Data report is report.py/report.txt: native CSV, no missing values, train has three 4000-row recordings and validation two; lag construction stays within recording. dt=0.05 s, w units unspecified, phi in radians.
- H1 supported a broad conditional-prediction screen: adding all candidate sine phase-difference terms greatly reduced frequency-derivative RSS. Its nominal F ignores autocorrelation; use only as screening.
- H2 supported on held-out training recording 2: each of the six screened bus pairs (1-2, 1-5, 2-3, 2-4, 3-4, 4-5) improves conditional prediction at both endpoint frequency targets. 12 Bonferroni block-bootstrap lower bounds were positive (minimum 0.02468). This is prediction evidence, not intervention-identified causality. Four screen-weak pairs lack an equivalence/absence test.
- Candidate equations.json, graph.json, model.py were constructed from selected sine terms and kinematics. A code generator initially left symbolic phi names; they have now been replaced by X column indices and a smoke test run. Still run the provided check early next episode; this episode ended before a check or submission.
- Episode 2: first revisit the rival of confounded/conditional association vs direct physical causality, or test the unexamined kinematic class; don't restart the screen. Use training-only confirmation, preserve recording boundaries, and don't use validation score to validate a claim. Then run check, repair, submit.

## Episode 2 update
- H3 tested a distinct, previously unexamined kinematic class: fixed `d phi_i/dt = w_i-w1` one-step predictors on training recording 0 versus persistence. For all four phase targets the Bonferroni moving-block lower bounds on MSE improvement were positive; min 0.000452686. This is joint predictive evidence, not separate causal identification of both frequency inputs. The recording was previously inspected for the frequency screen, so not fully fresh.
- Rechecked after graph repair: 1-step rollout change R²=.579; 10-step=.860; 1/3-SD push largest moves=.61/.77 data range; 50 terms; 72/72 graph pairs. No material stability/rollout defect.
- Graph orders the tested phase-pair / frequency-target associations highest and kinematic component relationships next. Because the pair confirmation tested phase-difference additions, decomposing these into individual phase-to-frequency edges is model representation, not an independent causal proof. All other ordered pairs remain low-ranked/unverified; no absence claims.
- Submission citations H2 and H3 only. H2 is conditional prediction, not a causal intervention. H1 is screen only. No validation score used to confirm claims.
```
