## Strategy

- Start with a standalone data-report script: respect recording boundaries, report lengths/ranges/units/missingness, autocorrelation, and lagged correlations. Do not difference across recordings.
- High autocorrelation makes raw lagged correlations weak evidence. Preregister predictive hypotheses and use contiguous-block cross-validation, comparing nested models, with a specified statistic and threshold before testing. Scripts must run independently and print exactly the recorded statistic/result.
- Keep predictive claims distinct from direct graph claims. Blocked CV and conditioning on observed variables do not rule out an unobserved common driver; do not call an observational predictive link a proven direct edge.
- An unrecorded test is not supported evidence and cannot be cited at submission. Record every test immediately before spending remaining budget on model building. Track remaining steps and reserve enough for required records and submit.
- Fit one-step changes rather than state levels for change-R² objectives; consider polynomial nonlinearities, but validate with held-out recordings/blocks. Before submitting, run the truth-free check for rollout quality/stability and simplify or regularize if needed. Do not skip the check unless resource protocol forces it.
- Strategy that failed: episode ended without submission after spending the final steps generating files and attempting submission with an unrecorded hypothesis. Follow the ordered protocol and submit while steps remain.

## Findings

- Episode 1 data: three 2500-sample training runs and two 2500-sample validation runs, dt=0.1; u1 0.756–2.864, u2 0.001–2.118, u3 0.001–1.027 on train, no missingness; lag-1 autocorrelation approximately .983–.993.
- H1 supported predictive claim: in blocked CV, adding u2 to a quadratic [u1,u3] model of Δu1 reduced held-out SSE fraction 0.009284. This does not establish direct u2→u1 causation.
- H2, H4, H5 failed their specified quadratic predictive-improvement criteria; these are not proof of absence of direct effects.
- H3's test script showed 0.013885 held-out SSE improvement for u3 added to prediction of Δu2 conditional on u1,u2, but this test was not recorded and therefore is not a supported finding in the lab.
- H6 script showed 0.000292 reduction for u2 added to predicting Δu3, also not recorded.
- A quadratic change model and candidate graph/equations were created, but never checked or submitted; no validation score or accepted final model exists. Direct graph and governing equations remain uncertain.
