## Strategy
- Start with a reproducible data-report script that reports per-recording lengths, missing values, ranges/units, and autocorrelation/lagged-correlation; never form lag pairs across recording boundaries. Match the observation record to exactly what the script prints.
- For sampled dynamical systems, test simple kinematic identities directly on a held-out whole recording before fitting a generic VAR. Pre-register a numerical statistic and threshold; report a fixed prediction's held-out R² and slopes.
- Use leave-one-recording-out validation for model/library choices. Compare a simple linear state model against nonlinear additions on the same folds and the same score; reject complexity when it does not improve held-out predictions.
- For noisy derivatives, avoid overinterpreting large or unstable coefficients from correlated features. Check coefficient stability by recording and use controls/held-out tests. A failed predictive increment does not prove physical absence; describe it as non-identification under the available sampling/noise.
- When the graph cannot be robustly separated from correlated predictors, be conservative about graph edges; keep graph claims distinct from a predictive equation fitted with correlated inputs. For submission, a pooled linear conditional-mean model can be a strong baseline, and known exact kinematics can be encoded directly.
- Test submitted model code with the required shape and allowed imports. Prefer training-only fit and keep the one-step change target aligned with the scoring definition.

## Findings
- Episode 1 system: phases showed the tested kinematic relation phi_i_dot approximately equals w_i - w1. A fixed one-step prediction on a held-out training recording had R² 0.98834 across phase changes; per-angle fitted slopes were 0.9906–0.9921.
- An all-pairs sine(angle difference) expansion did not improve frequency-change prediction over the linear state model in leave-one-recording-out testing: mean w R² increment -0.000463. The low signal/noisy derivatives and correlated angles leave the network's electrical topology unresolved; this is not evidence that physical connections are absent.
- A pooled linear frequency-change predictor plus exact kinematic phase updates obtained validation one-step R² 0.5870, approximately the provided VAR(1) reference 0.588.

## Episode 2 additions (same five-bus system)
- Replication: episode-2 data report matched the earlier report. The kinematic relation remains strongly supported, while frequency-change prediction is much less stable across recordings (fold-held-out frequency-change R² was only about .02–.03 per bus in one strict recording-level test).
- Small standardized ridge regularization (λ=0.1) was indistinguishable from OLS in leave-one-recording-out frequency-change R² (increment 1.4e-7). Do not expect generic shrinkage to help this well-conditioned pooled fit.
- Calibrating each phase-increment slope rather than using its physically exact unit slope produced a consistent but tiny held-out increase (7.1e-5 mean phase R²); below the pre-registered practical threshold. Preserve the exact kinematic law unless a meaningful improvement is demonstrated.
- Re-submission of pooled linear frequency changes plus exact phase kinematics returned 0.5870, matching the VAR reference 0.588. The cross-recording phase-to-frequency topology remains unresolved. A high score in this task should not be read as topology identification.
