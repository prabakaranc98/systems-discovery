# Study: fhn2 · `20261204-151333-study-fhn2-structured-0.4-42357-m001-root-sel-r0`

Experiment meta:m001 · harness agent-study 0.4.0 · model `gpt-6-luna` · 2 episodes · $0.0490 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 1.000 | 100% / 100% | 0.560 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.312 |
| SINDy (equations, model) | – | 69% / 17% | 0.546 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 2 | 0.563 | 0.559 | 1.000 | 100% / 100% | A two-unit FitzHugh–Nagumo-like system: each activator has positive offset and self-linear growth, cubic saturation, negative local recovery feedback, and positive coupling from the other activator; each recovery variabl |
| 2 (chosen) | 2 | 0.564 | 0.560 | 1.000 | 100% / 100% | The state dynamics are compact FHN-like ODEs with local activator-to-recovery drive, recovery-to-activator inhibition, cubic activator saturation, and reciprocal positive activator coupling. These fitted equations and ed |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (4 supported, 1 refuted, 1 inconclusive), 6 tests, 0 decisions; 166 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Train has 3 independent recordings of 3000 rows each; validation 2 x 3000, dt=0.1, all four dimensionless states complete. State ranges roughly a1/a2 [-2.06,1.99], b1/b2 [-0.49,1.61]. Each state is extremely autocorrelated (~0.9995); lagged correlations especially strong a1-a2 (~0.98), b1-b2 (~0.97) | inconclusive |
| H1 | 1 | hypothesis | The activator variables are reciprocally coupled: a1 directly drives da2 and a2 directly drives da1, beyond each unit's own activator/recovery state and cubic self-nonlinearity. · predicts: In regressions of finite-difference derivatives on state and cubic terms, both cross-activator linear coeffici | inconclusive |
| T1 | 1 | test | tests H1 with `test_coupling.py`: a2->da1 coef=0.32422, HAC t=30.11, p=3.53e-199; a1->da2 coef=0.29122, HAC t=30.10, p=4.87e-199; max p=4.87e-199 | supported |
| H2 | 1 | hypothesis | A compact coupled FitzHugh–Nagumo-like equation family (cubic self-limitation in each activator, its own recovery variable, cross-activator coupling, and linear recovery dynamics) predicts held-out recording changes better than a linear VAR. · predicts: Across leave-one-recording-out training folds, | inconclusive |
| T2 | 1 | test | tests H2 with `test_models.py`: LOO mean R² restricted=0.57847 vs linear VAR=0.33602, delta=0.24245. Fold restricted means: 0.58208, 0.58472, 0.56861; linear: 0.33909, 0.34590, 0.32306. | supported |
| H3 | 1 | hypothesis | Each unit has a local activator-recovery interaction: a_i positively drives db_i and b_i negatively drives da_i, for i=1,2, beyond the other measured states and cubic terms. · predicts: All four specified linear coefficients have the predicted signs and their HAC two-sided p-values are below 0.01 in | inconclusive |
| T3 | 1 | test | tests H3 with `test_local.py`: b1->da1=-0.97825 (p underflow 0); a1->db1=0.08644 (p=4.31e-16); b2->da2=-1.00102 (p underflow 0); a2->db2=0.08456 (p=2.71e-15); maximum p=2.71e-15 | supported |
| H4 | 1 | hypothesis | Each state has a nonzero direct self-dynamic effect in its own derivative (a_i -> da_i and b_i -> db_i), beyond the other measured states and cubic terms. · predicts: The four own-state linear coefficients are nonzero with HAC two-sided p<0.01 in the full polynomial regression. | inconclusive |
| T4 | 1 | test | tests H4 with `test_self.py`: a1->da1=0.66475 (p underflow 0); b1->db1=-0.09949 (p=1.18e-7); a2->da2=0.70197 (p underflow 0); b2->db2=-0.05543 (p=0.00337); maximum p=0.00337 | supported |
| H5 | 2 | hypothesis | At least one noncanonical cross-unit state directly influences a derivative, beyond the supported FHN-like core (local activator/recovery terms, own cubic, and reciprocal activator coupling). · predicts: In output-wise derivative regressions containing the core terms and all four linear state inputs | inconclusive |
| T5 | 2 | test | tests H5 with `test_extra.py`: a1->db2 p=0.7009769; b1->da2 p=0.857269; b1->db2 p=0.63412088; a2->db1 p=0.93488672; b2->da1 p=0.73815513; b2->db1 p=0.23639235; min_p=0.236392347386, cutoff=0.00166666666667 | inconclusive |
| H6 | 2 | hypothesis | Integrating the fitted continuous-time FHN-like equations with fourth-order Runge–Kutta (rather than one Euler step) improves one-step change prediction on held-out training recordings. · predicts: Across leave-one-recording-out folds, RK4 has a larger pooled mean per-variable R² of state changes th | inconclusive |
| T6 | 2 | test | tests H6 with `test_integrator.py`: Euler_mean=0.578468805303; RK4_mean=0.579013802456; delta=0.000544997153793 | refuted |

Sessions: [s01](20261204-151333-study-fhn2-structured-0.4-42357-m001-root-sel-r0/s01.md) · [s02](20261204-151333-study-fhn2-structured-0.4-42357-m001-root-sel-r0/s02.md)

## The agent's notes at the end

```
Episode 2 completed. The useful workflow was to start from the prior episode's vetted report and hypotheses rather than repeat it. The restricted FHN-like derivative model generalized better than a linear VAR in leave-one-recording-out training validation (mean R² 0.5785 vs 0.3360); the best validation submission used RK4 with the same fitted equations and scored 0.5637 versus Euler's 0.5632. Run `check` after model changes: both versions were stable over 10-step rollouts and 3-SD pushes, and RK4 was marginally more stable. The held-out RK4 improvement over Euler was just 0.000545, below the preregistered 0.001 practical threshold; don't overstate it. A HAC screen (lag 20, six simultaneous coefficients, Bonferroni cutoff 0.00167) found no significant extra cross-unit links, but with only three independent training runs this is not evidence of absence. For next work, inspect the validation-average score only cautiously; if another episode were available, test richer recovery dynamics with leave-one-recording-out CV and/or replicate edge-screening across recordings, without using validation data to fit. Current output files were checked and submitted twice; final is RK4 model.py, equations.json, graph.json.
```
