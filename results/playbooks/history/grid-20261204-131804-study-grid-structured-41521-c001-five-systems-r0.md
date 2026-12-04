# Playbook: grid

## Strategy that worked (Episode 1)
1. Inspect the data by recording, never difference across recording boundaries. Use the known sampling interval (here 0.05 s).
2. Treat the phase variables as relative angles with `theta_1=0` and `theta_i=phi_i` for i=2..5. Test `dphi_i/dt = w_i-w1`; this relation was strongly supported (held-out derivative R² ~0.989).
3. For each frequency derivative, regress on a constant, own frequency, and candidate pairwise terms `sin(theta_j-theta_i)`. The fitted self-damping was near -0.5. Check reciprocity: an undirected edge should have similar positive coupling coefficient in both endpoint equations.
4. Refit the proposed topology jointly with shared symmetric edge coefficients. This reduced instability and gave coefficients near 2 for all six true edges.
5. Use the physics equations for interpretable graph/equation submission. Keep separate recordings pooled for coefficient fitting, but account for recording boundaries.

## Episode 1 result
Supported sparse undirected edges: 1-2, 1-5, 2-3, 2-4, 3-4, and 4-5. Bus-specific constants and damping were included. Combined validation one-step R² was 0.5873, close to linear VAR's 0.588; phase predictions were excellent, while frequency increments were much noisier.

## What did not work / cautions
- A single unconstrained regression over all pairwise sine terms was collinear and produced erratic, hard-to-interpret coefficients. Prefer bus-local regressions and reciprocal checks, followed by a constrained symmetric fit.
- Do not include weak one-sided terms as edges based on a single equation: the apparent 1-4 coefficient was weak and its reciprocal estimate near zero.
- The modest frequency score does not refute the swing equations: load noise limits one-step predictability. Use the phase kinematics and coefficient/topology consistency as independent evidence.
- A broad linear VAR is a useful predictive benchmark but does not itself identify the electrical network. Test it alongside, not instead of, the mechanistic model.

## Next checks
Check coefficient stability across recordings (or block-bootstrap uncertainty), assess whether constants differ by recording, and compare physics/VAR predictive corrections without conflating prediction quality with graph identification.

## Episode 2 update
- Confirmed the same six-link swing topology on the current recordings. Local reciprocal endpoint coupling fits were ~1.85–2.08, while non-edge sine coefficients were small except a weak one-sided 1–4 artifact (~0.27 vs ~0.05).
- Important graph-file correction: with variables `w1..w5, phi2..phi5`, electrical interactions are **phase-variable → frequency-variable** parents, not `w_i → w_j` edges. For instance, `phi2` affects `w1,w2`; `phi3` affects `w2,w3,w4`; `phi4` affects `w2,w3,w4,w5`; `phi5` affects `w1,w4,w5`. Also include each `w_i → w_i` damping edge and `w_i,w1 → phi_i` kinematic edges.
- Rechecked predictor score: physics one-step R² 0.5873; VAR about 0.588. Ridge/general sine predictors and physics/VAR blends were within <0.001 and showed no meaningful improvement on leave-one-training-recording-out scores. Prefer the constrained equations for interpretability, unless a later experiment gives robust gains.

## Episode 3 refinement
- The earlier topology and swing equations remained supported. Adding regularized corrections from other frequencies, raw phases, omitted-edge sines, or second harmonics did not improve held-out performance; prefer the parsimonious selected-edge model.
- Phase differential dynamics remain `dphi_i/dt = w_i - w1`, but for the 0.05 s one-step predictor, explicit Euler uses only left-endpoint frequencies and is slightly suboptimal. Predict `w_next = w + dt*dw_swing`, then update each phase by `dt/2 * ((w_i-w1) + (w_next_i-w_next_1))`.
- This trapezoidal phase step increased phase derivative R² from ~0.9891 to ~0.9911 on validation and improved each of three leave-one-training-recording-out folds. With unchanged swing coefficients, aggregate validation one-step R² reached 0.5883, slightly above VAR(1) 0.5880.
- Keep `equations.json` as continuous-time derivatives; implement the improved discrete integration in `model.py`.

## Episode 1 (current run)
- Rechecked the 5-bus swing model against train recordings: phase finite differences are explained by w_i-w1 with R² 0.9892 (slope 0.9916).
- Leave-one-recording-out selected-topology swing regression achieved pooled acceleration R² 0.2599 versus 0.0121 for self-damping-only. Local fitted edge strengths remained positive, roughly 1.86–2.12, and damping was about -0.5.
- Pooled local equation fit plus trapezoidal phase update submitted; validation one-step R²=0.5882 vs VAR(1) reference 0.5880. This is a very slight numerical win, so do not imply a robust accuracy improvement over VAR; physical interpretability remains the benefit.

## Episode 2 follow-up
- The physical swing submission again scored 0.5882, just above the provided VAR(1) reference 0.5880. The second submission repeated the same model and score; this confirms the gain is tiny, not a robust large predictive advantage.
- Additional blocked 200-sample CV gave mean per-variable R² 0.58320 for the fitted physics predictor versus 0.58244 for a pooled VAR(1). Adding a second lag with ridge did not improve the blocked CV score. A jointly shared edge coefficient gave only +0.00007 vs local endpoint coefficients, below the preregistered meaningful threshold.
- Leave-one-recording-out CV strongly favored VAR(1) over the pooled physics fit (0.316 vs 0.082). This differs from within-recording blocked CV and final validation, likely because recording-level operating point/load offsets differ. Do not extrapolate across recording-level shifts without a recording-aware baseline.
- Overall: retain topology/phase-law interpretation from H1/H2, but regard one-step predictive parity with VAR as the result; no meaningful model improvement justified a second-model change.

## Hand-off recommendations for the next run
1. Start with the physically constrained model and verify phase kinematics, then infer sparse edges from local sine regressions and reciprocal consistency.
2. Compare model families using both blocked within-recording CV and leave-one-recording-out CV. These answer different questions here: validation resembles within-recording prediction better than transfer to a recording with shifted load offsets.
3. Investigate online/causal operating-point adaptation: per-recording bias estimates from an initial calibration window, or regression on recent residuals. Avoid using future samples and evaluate adaptation under blocked splits.
4. Keep the simple physical model as baseline. More lags and shared edge coefficients showed no meaningful gain; do not add complexity absent a preregistered held-out improvement.
5. Interpret final validation gain cautiously: 0.5882 vs 0.5880 is effectively parity with VAR(1), despite strongly interpretable graph/phase-law evidence.
