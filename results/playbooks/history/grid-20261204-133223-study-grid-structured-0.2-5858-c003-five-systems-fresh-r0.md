## Strategy

- Keep recordings separate when creating lagged pairs or finite differences; never form a transition across a recording boundary.
- For oscillatory network-like data, test physically constrained dynamics alongside VAR: derivative targets, damping terms, and candidate pairwise sine interactions. Constrain reciprocal couplings jointly where theory calls for symmetry.
- Screen candidate interactions for stability across recordings. Refit sparse models using stable substantial terms; small or inconsistent coefficients among correlated nonlinear features are weak evidence.
- Check update schemes. Compare explicit Euler with midpoint/trapezoidal integration, especially when rates drive positions/angles; use forecast rates for trapezoidal updates.
- Validate the exact submitted `model.py` implementation, respecting recording boundaries, and report per-variable scores as well as the mean.
- Avoid widening a nonlinear basis merely to chase small validation-score differences. Evaluate candidate complexity with leave-one-recording-out checks; load/process noise can make added terms look better in-sample without improving generalization.
- Before submission, check JSON validity, model output shape and column order, sandbox-compatible imports, and reproduce the score from the actual model.

## Findings

- **Phase kinematics:** Relative phase angles follow approximately d(phi_i)/dt = w_i - w_1. Finite-difference fit R² was about 0.989–0.990 on training and validation. Trapezoidal phase integration reduced phase-velocity residual RMSE from roughly 0.05 to 0.029 rad/s and yielded phase-variable one-step R² around 0.990–0.992.
- **Frequency dynamics and topology:** A symmetric swing-equation fit supported edges (1,2), (1,5), (2,3), (2,4), (3,4), and (4,5). Strong edge estimates were roughly 1.9–2.0 and recurred across each training recording; remaining candidate edges were at most about 0.12. Bus damping estimates were about 0.49–0.56, with bus-specific injection offsets.
- **Held-out prediction:** The sparse swing model with trapezoidal phase update scored validation mean per-variable one-step R² 0.5882, matching the VAR(1) reference 0.5880. Frequency R² ranged about 0.20–0.35; phase R² about 0.990–0.992.
- **Alternative models:** Adding second harmonics/all candidate edges and trying unrestricted linear-plus-sine models with ridge regularization did not improve leave-one-recording-out generalization or validation. The sparse physical model remained preferable.
