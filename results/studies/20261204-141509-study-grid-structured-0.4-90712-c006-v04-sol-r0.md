# Study: grid · `20261204-141509-study-grid-structured-0.4-90712-c006-v04-sol-r0`

Experiment E008 · harness agent-study 0.4.0 · model `gpt-6-sol` · 2 episodes · $0.8735 · stop: episodes done

The agent saw only truth-free feedback (validation R²). The chosen submission is its best on validation; it is scored here against the truth it never saw, next to the baselines on the same held-out data.

## Chosen submission against the baselines

| | graph AUROC | equation terms recalled / precision | held-out one-step R² (mean over variables) |
|---|---|---|---|
| **agent, submission #2** | 0.989 | 93% / 93% | 0.576 |
| Granger (graph) · VAR(1) (model) | 1.000 | – | 0.575 |
| SINDy (equations, model) | – | 77% / 43% | 0.563 |

## Every submission: does truth-free feedback track the truth?

| # | episode | validation R² (seen) | held-out R² | graph AUROC (unseen) | terms recalled / precision (unseen) | hypothesis |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.588 | 0.576 | 0.989 | 93% / 93% | Swing dynamics have six sinusoidally coupled links (1-2, 1-5, 2-3, 2-4, 3-4, 4-5), individual inertia-normalized damping near 0.5 s^-1, bus-specific load torque intercepts and phase differences governed by dphi_i/dt=wi-w |
| 2 (chosen) | 2 | 0.588 | 0.576 | 0.989 | 93% / 93% | The network consists of six undirected phase restoring links, with local frequency damping and power injection; phase differences integrate relative frequencies. Calibrated phase correction and midpoint coupling adjust d |

## Discovery trace (lab notebook)

1 observations, 6 hypotheses (5 supported, 1 refuted), 6 tests, 2 decisions; 150 s.

| id | episode | kind | content | verdict / status |
|---|---|---|---|---|
| O1 | 1 | observation | Three 4000-row recordings sampled 0.05 s; no missing; w in frequency deviation units, phi radians. Frequencies range roughly -1.51 to 1.45; phases -1.21 to 0.58; strong lag-1 autocorrelations w 0.975 and phi 0.994; phase cross-lag correlation up to 0.65 is confounded by shared trajectories. | inconclusive |
| H1 | 1 | hypothesis | Phase angles are kinematic differences: d phi_i/dt = w_i - w1 for i=2..5 (up to discretization). · predicts: One-step phase changes are well predicted by 0.05*(w_i-w1), out-of-recording holdout R² of changes >0.7 averaged across phases. | inconclusive |
| T1 | 1 | test | tests H1 with `kin.py`: holdout raw mean phase change R2 0.9882330543139433; phase R² [0.98914,0.98780,0.98903,0.98696]. | supported |
| H2 | 1 | hypothesis | Six direct undirected bus links are 1-2, 1-5, 2-3, 2-4, 3-4, 4-5, producing restoring sinusoidal torques in each incident frequency equation. · predicts: Each of the 12 directed torque coefficients is negative and statistically distinct from zero even after adjusting for each bus's own frequency, in | inconclusive |
| T2 | 1 | test | tests H2 with `links.py`: Maximum one-sided negative-coefficient p-value among 12 coefficients on recording 2 4.853898870459571e-26; coefficient range -1.5383 to -2.1206. | supported |
| H3 | 1 | hypothesis | Sparse swing equations and midpoint phase integration predict independent trajectories better than baseline persistence for changes. · predicts: Physics model trained on recordings 0,1 achieves mean change R² >0.55 on recording 2. · refines H2 | inconclusive |
| T3 | 1 | test | tests H3 with `physics.py`: holdout mean change R2 sparse model 0.5677537407244913, per-variable [0.19438,0.29363,0.17669,0.30679,0.17721,0.99165,0.98929,0.99116,0.98899]. | supported |
| D1 | 1 | decision | Retain sparse swing model and trapezoidal phase integration: independent-recording test supported H3, training rollout stable, validation change R² 0.5883, marginally above linear VAR reference 0.588. Leave uncertain graph pairs ranked instead of asserting absent links, because absence has not been  | inconclusive |
| H4 | 2 | hypothesis | A richer discrete-time transition with all instantaneous w, sinusoidal bus-link features, and trapezoidal-angle phase approximation outperforms the sparse baseline on held-out recording 3. · predicts: Mean R2 of predicted changes on recording 3 exceeds 0.568. · refines H3 | inconclusive |
| T4 | 2 | test | tests H4 with `improve.py`: Holdout recording 3 mean change R2 sparse 0.5677537407244913, all-w 0.5675356917397385; extra off-diagonal w terms degrade generalization. | refuted |
| H5 | 2 | hypothesis | Calibrating the phase update as a linear regression on relative frequency and predicted acceleration improves prediction over fixed midpoint integration on an independent recording. · predicts: Holding out recording 3, calibration of relative-frequency and predicted acceleration phase features gives | inconclusive |
| T5 | 2 | test | tests H5 with `calibrate.py`: Held-out mean change R2 calibrated phase update 0.5678154117119943 versus 0.5677537407244913 fixed midpoint; learned relative acceleration coefficient approximately 0.0202–0.02085 versus midpoint 0.025, and relative frequency coefficient approximately 0.05. | supported |
| H6 | 2 | hypothesis | Physical midpoint evaluation of sinusoidal couplings, accounting for relative frequency change within each sample, improves sparse swing predictions. · predicts: Midpoint sine features with OLS calibrated phase update score mean held-out change R2 above 0.56782 on recording 3. · refines H3 | inconclusive |
| T6 | 2 | test | tests H6 with `midpoint.py`: Holdout recording 3 mean change R2 midpoint sine and calibrated phases 0.5678239810990593; ordinary calibrated phase model 0.5678154117119943; baseline 0.5677537407244913. | supported |
| D2 | 2 | decision | Retain the sparse six-link swing graph and continuous equations: all-frequency cross terms slightly worsened independent-recording prediction (H4), while phase calibration and midpoint evaluation improved held-out change R2 only by approximately 0.00007 in total (H5/H6). Full training check remained | inconclusive |

Sessions: [s01](20261204-141509-study-grid-structured-0.4-90712-c006-v04-sol-r0/s01.md) · [s02](20261204-141509-study-grid-structured-0.4-90712-c006-v04-sol-r0/s02.md)

## The agent's notes at the end

```
Episode 1: read playbook.md (separate transferable Strategy and system-specific Findings), lab.jsonl, scripts report.py, kin.py, incident.py, links.py, physics.py and build.py. H1 phase kinematics held-out R² .98823; H2 six physical links independent recording max p 4.85e-26; H3 sparse nine-variable mean holdout change R² .56775. First submission validation change R² .5883 versus linear VAR .5880, training check 10-step R² .860. Current files submitted once. Next: test second-order dynamics, calibrate phase prediction and symmetric coupling with independent recording 2 and formal edge-absence testing; do not tune on validation feedback. Check uncertain weak unreciprocated apparent 1-4 coupling for discretization artifact. Keep rank all pairs until absent edges tested.
Episode 2: H4 all-w conditional frequency features failed independent holdout (.567536 versus sparse .567754). H5 phase-step OLS correction using predicted relative frequency increment gives mean held-out .567815; H6 mid-step sine with H5 gives .567824. build2.py generated model.py (discrete midpoint sine and calibrated phase integration) and equations.json (instantaneous continuous swing derivatives), retaining graph.json. check: 10-step R2 .860, stable 3-SD pushes; submission #2 validation .5884. This is the latest submission, and no claims of absent bus edges were justified.
```
