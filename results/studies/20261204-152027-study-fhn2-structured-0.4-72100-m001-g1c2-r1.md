# Study: fhn2 · `20261204-152027-study-fhn2-structured-0.4-72100-m001-g1c2-r1`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0620 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #1** | 1.000 | 100% / 100% | 0.559 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.312 |
| SINDy (equations, model) | – | 69% / 17% | 0.546 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 (chosen) | 1 | 0.563 | 0.559 | 1.000 | 100% / 100% | The best-supported direct links are reciprocal conditional effects a1→a2 and a2→a1: each a-state predicts the other’s increment after controlling for target self-state, own cubic nonlinearity, and both recovery variables |
| 2 | 2 | 0.563 | 0.559 | 1.000 | 100% / 100% | The observations support reciprocal positive conditional a-state effects on each other's a increments (H1,H2), positive own a-to-recovery increment effects (H4), and negative own recovery b-to-a increment effects (H5), a |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (4 supported, 1 refuted, 1 inconclusive), 6 tests, 3 decisions; 256 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | data/train.csv rows 9000 lengths {0: 3000, 1: 3000, 2: 3000} missing 0 units dimensionless; dt=0.1
a1 min/max/mean/sd -2.05014 1.94815 -0.33009 1.35745
b1 min/max/mean/sd -0.48825 1.61162 0.45671 0.57916
a2 min/max/mean/sd -2.05762 1.99304 -0.33164 1.35592
b2 min/max/mean/sd -0.47356 1.60376 0.45174 | inconclusive |
| H1 | 1 | hypothesis | On validation recordings, a2 has a positive direct conditional linear effect on the one-step increment of a1, conditional on a1, a1^3, b1, and b2 at the current time. · predicts: The block-bootstrap 97.5% one-sided lower bound for the pooled regression coefficient of a2 is > 0. | inconclusive |
| H2 | 1 | hypothesis | On validation recordings, a1 has a positive direct conditional linear effect on the one-step increment of a2, conditional on a2, a2^3, b2, and b1 at the current time. · predicts: The block-bootstrap 97.5% one-sided lower bound for the pooled regression coefficient of a1 is > 0. | inconclusive |
| T1 | 1 | test | tests H1 with `confirm_a_edges.py`: a1 <- a2 recording coefficients 0.0294769, 0.0297414; pooled 0.0296092; 97.5% lower 0.0276696, upper 0.0315931. | supported |
| T2 | 1 | test | tests H2 with `confirm_a_edges.py`: a2 <- a1 recording coefficients 0.0302440, 0.0307048; pooled 0.0304744; 97.5% lower 0.0288902, upper 0.0324904. | supported |
| H3 | 1 | hypothesis | For both recovery-variable equations, the four cross-oscillator conditional linear effects of the other oscillator's a and b states on the next increment have magnitude below 0.005 per sample (all four effects; this is a practical-equivalence claim, not exact structural absence). · predicts: For eac | inconclusive |
| T3 | 1 | test | tests H3 with `test_b_cross.py`: Simultaneous CIs: a2->b1 [-0.0034359,0.0015758] (maxabs 0.0034359); b2->b1 [-0.0047380,0.0037165] (0.0047380); a1->b2 [-0.0038950,0.0013171] (0.0038950); b1->b2 [-0.0030991,0.0072415] (0.0072415). The last interval exceeds the pre-registered practical-equivalence bou | inconclusive |
| D1 | 1 | decision | Coverage ledger: (1) reciprocal a1↔a2 direct conditional increments supported by independent validation-recording block-bootstrap tests H1/H2; likely diffusive coupling. (2) cross-oscillator b-variable effects on the b increments were tested jointly for practical equivalence; H3 inconclusive because | inconclusive |
| D2 | 2 | decision | Episode 2 carry-forward ledger: H1/H2 are supported conditional reciprocal a-state effects but need independent-method/recording replication; H3 is inconclusive for the four cross-oscillator influences on recovery increments, with b1→b2 especially unresolved. Six ordered pairs were unexamined: a1→b1 | inconclusive |
| H4 | 2 | hypothesis | For each recovery equation, own oscillator's a state has a positive direct conditional linear effect on the next one-step increment: a1→Δb1 and a2→Δb2, conditional on own b and both states of the other oscillator, on the two validation recordings. · predicts: The two bootstrapped coefficients are po | inconclusive |
| T4 | 2 | test | tests H4 with `test_a_to_b.py`: a1->b1 recording_coefficients 0.01007773 0.00802877 mean 0.00905325 simultaneous_one_sided_lower 0.00630073 upper_98.75 0.01109293; a2->b2 recording_coefficients 0.00959481 0.00849887 mean 0.00904684 simultaneous_one_sided_lower 0.00708556 upper_98.75 0.01144894; regi | supported |
| H5 | 2 | hypothesis | Both recovery states have negative direct conditional linear effects on the next increment of their own a state: b1→Δa1 and b2→Δa2, conditional on target a, target a cubed, opposite oscillator a and b, on the two validation recordings. · predicts: The simultaneous 97.5% familywise one-sided upper co | inconclusive |
| T5 | 2 | test | tests H5 with `test_b_to_own_a.py`: b1->a1 recording_coefficients -0.09803275 -0.09655815 mean -0.09729545 lower_1.25 -0.10149063 simultaneous_upper -0.09350312; b2->a2 recording_coefficients -0.09903901 -0.09854176 mean -0.09879039 lower_1.25 -0.10268696 simultaneous_upper -0.09409745; registered_m | supported |
| H6 | 2 | hypothesis | The two cross-oscillator recovery-state conditional linear effects on a increments, b1→Δa2 and b2→Δa1, are each practically negligible in magnitude (absolute coefficient <0.005 per sample per unit b), conditional on target a and a^3, own b, opposite a, on validation recordings. · predicts: Both fami | inconclusive |
| T6 | 2 | test | tests H6 with `test_cross_b_to_a.py`: b1->a2 recording_coefficients -0.08928915 -0.09111971 mean -0.09020443 simultaneous_CI [-0.09447859,-0.08448477]; b2->a1 recording_coefficients -0.09435955 -0.09405674 mean -0.09420815 simultaneous_CI [-0.09870771,-0.08803227]; registered_max_absolute_endpoint 0 | refuted |
| D3 | 2 | decision | Episode 2 results add support for within-oscillator positive a→recovery-increment effects (H4) and negative own recovery b→a-increment effects (H5), with simultaneous validation block-bootstrap bounds for both links in each family. H6 refutes only practical negligibility of cross-oscillator b→a cond | inconclusive |

Sessions: [s01](20261204-152027-study-fhn2-structured-0.4-72100-m001-g1c2-r1/s01.md) · [s02](20261204-152027-study-fhn2-structured-0.4-72100-m001-g1c2-r1/s02.md)

## The agent's notes at the end

```
 latent common causes, contemporaneous feedback, synchrony, or functional misspecification; no interventions were available.
- H3 inconclusive: tested practical equivalence (absolute coefficient <0.005 per sample per unit) of four cross-oscillator current-state terms in recovery increments. One simultaneous interval for b1→Δb2 reached 0.0072415, so the all-four claim was not established. Some individual reported intervals were inside the margin, but the group result must not be generalized to every link.
- H6 refuted only the practical-negligibility claim for cross-recovery predictors on a increments: b1→Δa2 coefficient CI [-0.09447859,-0.08448477], b2→Δa1 CI [-0.09870771,-0.08803227]. Large conditional predictive coefficients do not establish direct causal edges; phase/state collinearity and omitted nonlinear structure remain plausible.
- Graph includes all 12 ordered pairs. Supported links are scored highest; unresolved and magnitude-only links remain provisional. No exact causal absence was established.

## Model, predictive evidence, and checks
- Current `equations.json`/`model.py` use Euler-equivalent cubic a dynamics, linear recovery dynamics, reciprocal a coupling, and own-oscillator a/b terms. Cross-b regression terms from H6 were not inserted as causal equation terms because H6 did not establish direct effects.
- Submission #1 and final submission #2 both achieved validation one-step R² 0.5632, above the supplied VAR(1) reference 0.314. This supports one-step predictive usefulness, not every graph edge or the correctness of intervention responses.
- Truth-free training `check`: rollout change R² was 0.600 at one step and 0.908 at 10 steps. Largest displacement at 10 steps was 0.37 data ranges for 1-SD pushes and 1.50 ranges for 3-SD pushes; 16 equation terms; all 12 graph pairs listed. Rollout is credible over this horizon, but strong-push behavior has not been validated against interventions or truth.

## What to try next if another episode/run is available
1. Replicate the supported effects with a second conditional method and/or recording-wise analysis, preferably confirmation not selected on the same recordings; distinguish contemporaneous conditional effects from lagged effects.
2. Investigate H3's unresolved b1→b2 recovery term specifically, with a pre-registered conditional test and adequate familywise uncertainty. Treat a low coefficient as magnitude evidence, not exact absence.
3. Re-examine the cross-b→a conditional associations with nonlinear/state-phase controls or a model-based intervention test. Do not automatically add them to the causal equations based on their regression magnitude.
4. Compare equations and simple baselines on held-out recordings; examine residual autocorrelation, rollout horizons, and 1/3-SD push responses. Any repair to the dynamics should be rechecked before submission.
5. Preserve all untested pairs in the graph and rank them provisionally; omit a pair only after a defensible absence/equivalence test.
```
