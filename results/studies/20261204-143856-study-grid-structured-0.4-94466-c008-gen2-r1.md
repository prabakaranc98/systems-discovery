# Study: grid · `20261204-143856-study-grid-structured-0.4-94466-c008-gen2-r1`

Experiment E010 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0589 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 0.607 | 100% / 52% | 0.453 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 2 | 0.454 | 0.453 | 0.607 | 100% / 52% | A compact fitted model uses Euler frequency dynamics with all current frequencies and incident pairwise sine phase terms, and kinematic phase evolution dphi_i/dt=w_i-w1. Pair (1,5)'s oriented phase-sine terms are support |

## Discovery trace (lab notebook)

1 observations, 3 hypotheses (2 supported, 1 inconclusive), 3 tests, 2 decisions; 170 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | data/train.csv rows 12000 recordings [('0', 4000), ('1', 4000), ('2', 4000)]
missing {'w1': 0, 'w2': 0, 'w3': 0, 'w4': 0, 'w5': 0, 'phi2': 0, 'phi3': 0, 'phi4': 0, 'phi5': 0}
ranges [('w1', -1.1188, 1.20832), ('w2', -1.2393, 1.32307), ('w3', -1.2513, 1.4477), ('w4', -1.50771, 1.12357), ('w5', -1.474 | inconclusive |
| H1 | 1 | hypothesis | At least one network-angle sine feature from the candidate bus-pair class improves held-out prediction of one-step frequency changes beyond a common multivariate linear frequency baseline. · predicts: On reserved training recording 2, including all candidate pairwise sine(angle difference) terms wil | inconclusive |
| T1 | 1 | test | tests H1 with `screen.py`: selection recordings [np.str_('0'), np.str_('1')], confirmation recording 2; baseline_SSE=114.611201137, all_sine_SSE=88.8233769254, fractional_reduction=0.225002652062 | supported |
| D1 | 1 | decision | The broad sine-feature screen improves held-out Δw prediction, but it is only a prediction-group result. Following the protocol, next I will use train recordings to select one candidate individual physical bus-pair term, then test that fixed pair on the two validation recordings with all current fre | inconclusive |
| H2 | 1 | hypothesis | The bus-pair (1,5) angle-difference term has a negative conditional effect on both endpoint frequency changes, after controlling for all five current frequencies and the other angle-difference terms incident to each endpoint. · predicts: On the two untouched validation recordings, OLS coefficients o | inconclusive |
| T2 | 2 | test | On reserved validation recordings 0 and 1, pair 1-5 sine term coefficients were negative at both frequency endpoints after controlling all five current frequencies and the other incident sine terms. Registered minimum negative HAC t statistic exceeded threshold; this supports a conditional-effect as | supported |
| H3 | 2 | hypothesis | Current w1 has a nonzero conditional association with next-step change in w2, controlling current w2, w3-w5 and all four measured phase angles on validation recordings 0 and 1. · predicts: Two-sided HAC-normal p-value for the w1 coefficient is below 0.01 on validation recordings. | inconclusive |
| T3 | 2 | test | The pre-registered w1 conditional association with Δw2 was not detected on validation. A nonsignificant test does not establish absence; pair status is inconclusive. | inconclusive |
| D2 | 2 | decision | Coverage ledger at episode close: phi5→w1 and phi5→w5 are conditional-effect supported for the selected angle-pair sine feature (H2), but not identified causal edges; broad H1 only establishes group predictive utility, not individual memberships. w1→w2 conditional existence remains inconclusive (H3) | inconclusive |

Sessions: [s01](20261204-143856-study-grid-structured-0.4-94466-c008-gen2-r1/s01.md) · [s02](20261204-143856-study-grid-structured-0.4-94466-c008-gen2-r1/s02.md)

## The agent's notes at the end

```
# Episode 2 final notes

## Evidence and pair-status ledger
- O1: training 3 recordings × 4000 rows; validation 2 × 4000; no missing values; sampling 0.05 s. Very high autocorrelation, especially phases (about 0.99), makes naive independent-row inference inappropriate.
- H1/T1: group prediction result supported: all candidate angle-pair sine features reduced held-out Δw SSE by 22.5003% on the reserved training recording relative to the frequency baseline (registered threshold 5%). This is an at-least-one/group prediction claim, not evidence for each individual pair or causation.
- H2/T2: individually selected pair (1,5), tested on validation recordings 0 and 1 after selecting from training. Under controls (all five current frequencies and competing incident sine terms) and HAC Bartlett maxlag 20, the oriented coefficients in Δw1 and Δw5 were -0.0986712 and -0.1041589, t=-21.0528 and -21.3544; registered minimum negative t=21.0528486 >3. Conditional-effect evidence for the phase-difference sine response at endpoints (phi5→w1 and phi5→w5 as represented in the graph). Not identified causation: latent/load common dynamics, selection and specification remain concerns.
- H3/T3: prespecified w1→w2 conditional existence test on validation, controlling all measured current states: coefficient 0.000898468, HAC SE 0.00237342, t=0.378554, two-sided normal p=0.705019. Inconclusive, not evidence of absence.
- Ledger: two individually tested supported conditional-effect graph relations (phi5→w1, phi5→w5); w1→w2 inconclusive; 69 of 72 possible ordered variable pairs remain untested. H1 does not decide pair members. No identified causal effects or tested absences.

## Candidate and checks
- Submitted Euler candidate: fitted Δw equations with current w and all incident pairwise sine phase features, plus dphi_i/dt=w_i-w1. These unverified fitted terms are predictive components, not graph decisions.
- Candidate was not run through `check` (episode step limit). Multi-step rollout, push stability, term-count/coverage consequences were therefore not verified. Do not represent equations as validated beyond one step.
- Submission #1 one-step validation R²=0.4539, below reference linear VAR(1) 0.5880. Candidate was worse by this metric; consider a simpler, better-regularized baseline / fewer supported nonlinear terms before any resubmission. Validation performance does not establish graph correctness.
- Graph file ranks all 72 ordered pairs and retains untested edges provisionally; it must not be read as declaring all edges present. Most lower scores are exploratory training screening rankings or defaults, not inferential results.
```
