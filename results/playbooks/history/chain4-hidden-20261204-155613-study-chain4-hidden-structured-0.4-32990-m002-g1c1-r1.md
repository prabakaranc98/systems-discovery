## Strategy
- First create and run a self-contained data report. Report recording lengths, sampling intervals, ranges, units, missingness, within-recording autocorrelation, and lagged correlations. Never difference across recording boundaries.
- For dynamical inference, use within-recording increments/finite differences and condition on all observed state variables. A polynomial derivative regression can screen nonlinear dependence, but it can overfit and finite differences amplify measurement noise.
- For existence claims, preregister a statistic and threshold before testing. An autocorrelation-robust joint test (e.g. Newey–West/HAC Wald) is preferable to treating each sample as independent; still discuss the limited number of independent recordings, hidden confounding, and measurement error. A result failing a stringent significance threshold does not establish absence.
- Prefer a held-out control or independent recording-level fold for predictive claims. Compare nonlinear expansions to simpler models; more terms are not automatically better. Use leave-one-recording-out rather than random row splits when possible.
- Maintain separate graph evidence and equation/prediction evidence: conditional association is not definitive causal structure, and good one-step prediction does not establish correct equations.
- Before submission run the truth-free `check`; inspect one-step and multi-step change R², push stability, term count, and graph pair coverage. Keep the predictor shape and variable order correct. Use remaining steps for artifacts and submission; the step budget may be tight.

## Findings
- The observed system has three positive dimensionless variables u1, u2, u3, sampled at 0.1 time units. Training has three independent recordings and validation has two; each is 2500 rows with no missing values.
- Tested conditional dependence: u3→u2 was supported by quadratic finite-difference regression with HAC Wald p=8.97e-22 (H2). u2→u1 was supported by the same type of test, p=7.58e-10 (H4). These observational results do not rule out hidden-state confounding.
- u1→u3 did not meet the prespecified existence threshold (H1: p=0.0461 at alpha=0.01); its absence remains unestablished.
- A quadratic derivative model did not outperform linear on leave-one-recording-out change prediction (H3: mean R² 0.01545 vs 0.01627).
- Saved linear derivative model had training check change R² 0.027 at one step and 0.128 at 10 steps, and remained stable under 3 SD pushes. No validation result was returned in this episode.


## Episode 2 findings and next time
- Further conditional quadratic HAC screening found u1→u2 supported at p=1.09e-4; u2→u3 p=0.017 and u3→u1 p=0.218 failed the preregistered p<0.01 threshold. Do not treat nonsignificance as proof of no edge. All ordered pairs remain in graph.json, ranked by evidence.
- Existing strong conditional associations remain u3→u2 and u2→u1. Quadratic terms failed to improve LOO-recording predictive R² over linear. A nested ridge sweep barely improved LOO average R² (+5.6e-5), not practically meaningful. Linear derivative VAR is the submitted model.
- Future studies: prioritize independent-recording replication and controls for latent common causes; with only three train recordings, HAC asymptotics and nested CV can be fragile. Distinguish conditional predictive dependence from causal identification.
