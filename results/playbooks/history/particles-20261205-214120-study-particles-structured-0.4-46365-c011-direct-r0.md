## Strategy
- Start with a runnable data-report script that respects recording boundaries and reports data shape, units, missingness, ranges, within-recording autocorrelation and lagged correlations. Save the script and cite it in the observation.
- Pre-register a specific statistic and threshold before each test. Distinguish magnitude/prediction criteria from error-controlled existence tests; do not label small effects absent because they fail a practical prediction threshold.
- For temporal data, never form lags or differences across recording boundaries. Use leave-one-recording-out evaluation as a strong generalization control. Include all observed state variables as controls for conditional dynamics tests.
- Use autocorrelation-aware uncertainty (e.g. HAC or block methods); iid standard errors can be optimistic. Clearly state that conditioning measured variables does not rule out latent common causes. Separate predictive edges from direct graph claims.
- For physical state systems, compare explicit kinematic integration against generic VAR and model derivatives/changes when the score is based on changes. Use parsimonious equation candidates and examine held-out behavior.
- Run check() before submission: one-step performance alone does not establish rollout stability. Reserve enough episode steps for reporting, tests, check, and submission; do not use the entire budget on screening.

## Findings
- Four position coordinates and four velocities, sampled at 0.05 s; three train and two validation runs, with no missing state observations. Training/validation position lag-1 autocorrelation was about 0.999 and velocity autocorrelation about 0.97.
- H1 supported the direct kinematic links v_i -> x_i: conditional increment coefficients were 0.04946–0.04952, with 99% IID lower bounds >0.0493 and recording-held-out increment R² about 0.988–0.989.
- H2 found adjacent-position conditional acceleration coefficients jointly nonzero (HAC Wald p=5.09e-23; estimates 0.306–0.368) and higher held-recording acceleration R² than a no-neighbor model. The direct graph interpretation was inconclusive because latent common forcing was not ruled out.
- H3's practical predictive-threshold claim (>0.02 R² gain) was refuted: neighbor-term held-recording gains were 0.0032–0.0056. This does not show the effects are zero.
- A linear acceleration model and exact position kinematics were submitted; validation one-step R² was 0.5228, close to the stated VAR(1) reference of 0.523. No rollout/stability check was performed in this episode.

- Episode 2 methods: leave-one-recording-out acceleration evaluation discriminated useful linear prediction from zero-change baseline; an adjacent sine-difference augmentation failed to improve held-run performance, so added nonlinear terms need positive out-of-run gains.
- HAC covariance computed separately within runs (lag 100) controlled for autocorrelation better than iid errors. Even highly significant conditional effects do not settle direct causality when latent common forcing remains plausible.
- Run rollout/stability checks before final submission; one-step validation matching the VAR reference is not evidence of stable multistep dynamics.
- In graph files, score evidence-supported direct links highest, conditional predictive links lower when confounding remains, and untested pairs low; omit pairs only after testing absence.
