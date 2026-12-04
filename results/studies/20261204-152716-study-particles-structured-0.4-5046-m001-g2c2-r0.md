# Study: particles · `20261204-152716-study-particles-structured-0.4-5046-m001-g2c2-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0448 · stop: api error: RateLimitError: Error code: 429 - Rate limit reached for gpt-6-luna in organization org-REDACTED on tokens per min (TPM): Limit 2000000, Used 1986797, Requested 14622. Please try again in 43ms. Visit 

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.857 | 82% / 45% | 0.522 |
| Granger (graph) · VAR(1) (model) | 0.988 | – | 0.522 |
| SINDy (equations, model) | – | 86% / 53% | 0.620 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.523 | 0.522 | 0.857 | 82% / 45% | Position increments are kinematic from each particle's own velocity (H1). Velocity accelerations include positive position effects from adjacent particles in a chain (H2), along with fitted linear restoring, damping, wea |
| 2 | 2 | 0.523 | 0.522 | 1.000 | 82% / 82% | A kinematic position relation xdot_i=v_i, with acceleration locally determined by own restoring position and damping plus positive immediate-neighbor position effects. The compact local linear equations are selected for  |

## Discovery trace (lab notebook)

1 observations, 4 hypotheses (4 supported), 4 tests, 2 decisions; 174 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent 4000-row recordings (199.95 s each); validation has 2 likewise. Eight columns in expected order x1..x4,v1..v4, sampled at dt=0.05 s; no missing values and dt is consistently 0.05 s. Position ranges are roughly -1.8 to 1.7 (position units); velocities roughly -3.4 to 3.4 (posi | inconclusive |
| H1 | 1 | hypothesis | Each particle's velocity directly drives its own position change (kinematic relation v_i -> x_i). · predicts: Own current velocity explains position increments better than velocities at time offsets that break the one-step relation, in every particle. | inconclusive |
| T1 | 1 | test | tests H1 with `test_kinematics.py`: Per-particle own-velocity R² = 0.98903081, 0.98855997, 0.98755057, 0.98791147; minimum R² = 0.98755057. Circular-shift null 95th percentile = 0.00070894; permutation p = 0.00200000. | supported |
| H2 | 1 | hypothesis | The acceleration of adjacent particles in a chain is positively driven by the neighbor's position, producing links x1<->v2, x2<->v1, x2<->v3, x3<->v2, x3<->v4, and x4<->v3 after conditioning on all positions and velocities. · predicts: In a pooled linear acceleration model, each of these six neighbo | inconclusive |
| T2 | 1 | test | tests H2 with `test_chain.py`: Bonferroni lower bounds for x1->v2, x2->v1, x2->v3, x3->v2, x3->v4, x4->v3 are 0.186908, 0.205088, 0.135547, 0.126582, 0.131232, 0.158821; minimum = 0.126582. Pooled coefficient estimates range 0.306069 to 0.368002. | supported |
| H3 | 2 | hypothesis | For acceleration, a compact local linear model using each particle's own position and velocity plus its immediate neighbors' positions predicts held-out recordings nearly as well as the full linear model; remote-position and cross-velocity coefficients do not add meaningful predictive skill. · predi | inconclusive |
| T3 | 2 | test | tests H3 with `test_local.py`: Mean full-minus-local held-out zero-baseline R² was -0.000868656 across 12 fold-variable outcomes. Fold summaries (full vs local) were: fold 0 [0.0546,0.0718,0.0593,0.0705] vs [0.0577,0.0715,0.0616,0.0713]; fold 1 [0.0691,0.0724,0.0768,0.0458] vs [0.0698,0.0719,0.0768, | supported |
| H4 | 2 | hypothesis | Each particle has a restoring self-position effect and velocity damping in the acceleration equation: own x_i and v_i coefficients are negative for all four particles after conditioning on immediate-neighbor positions. · predicts: A simultaneous one-sided block-bootstrap lower confidence bound for t | inconclusive |
| T4 | 2 | test | tests H4 with `test_self.py`: Pooled local-model own (x_i,v_i) coefficients were [[-1.254829,-0.514294],[-1.280848,-0.525754],[-1.270043,-0.563586],[-1.117369,-0.549364]]. Bonferroni block-bootstrap lower bounds for their sign reversals were [[1.101516,0.451965],[1.045559,0.445431],[1.055566,0.48666 | supported |
| D1 | 2 | decision | Use the compact local linear acceleration model rather than full OLS: three-recording holdout results show no predictive benefit from remote positions/cross-velocities (H3), and all own restoring and damping terms plus neighbor-position effects have support (H2, H4). Keep kinematic xdot=v from H1. T | inconclusive |
| D2 | 2 | decision | The training-only structural check is acceptable: the compact model gives change-R² 0.533 one step and 0.535 at 10 steps, with bounded 1/3-SD pushes. I removed self-pairs from graph.json because the required graph enumerates the 56 distinct-variable directed pairs; own-state terms remain explicitly  | inconclusive |

Sessions: [s01](20261204-152716-study-particles-structured-0.4-5046-m001-g2c2-r0/s01.md) · [s02](20261204-152716-study-particles-structured-0.4-5046-m001-g2c2-r0/s02.md)

## The agent's notes at the end

```
# Episode 1 notes

The supplied CSVs have 3 training and 2 validation recordings, each 4000 rows at 0.05 s; no missing values. States are x1..x4,v1..v4. Position lag-1 ACF is near 0.998 and velocity ACF near 0.97. Read within recording only.

Evidence captured in lab: H1/T1 supports own v_i -> x_i: pooled position-increment R² was 0.9876–0.9890 and circular-shift permutation p=0.002 (499 shifts). H2/T2 supports positive adjacent-position effects on acceleration: conditional linear coefficient estimates were ~0.306–0.368, and 200-sample moving-block bootstrap Bonferroni lower bounds across six directed neighbor terms had minimum 0.1266. This does not test absences/non-neighbor terms. Linear acceleration model with intercept, all positions and velocities, and Euler integration submitted; validation one-step R² 0.5228, almost the stated VAR(1) reference 0.5231.

Next episode: begin from this notebook, inspect submitted files and scoring. Try restrained physical model with exact kinematics and chain-neighbor spring + damping terms; compare discrete one-step fitting of Δv against derivatives. Validate coefficients across recordings/training holdouts, account for thermal/noisy accelerations, and test whether weak non-neighbor terms improve held-out recording prediction. Use `check` for stability and rollout before submission, and leave a step for it. Avoid treating all untested pairs as absent. Permutation shifts should preserve autocorrelation; moving-block bootstrap is useful but inspect bootstrap distributions and quantile direction carefully. The first check was skipped due episode budget.
```
