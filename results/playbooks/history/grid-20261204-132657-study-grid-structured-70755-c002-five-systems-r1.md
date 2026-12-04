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

## Episode 4 revalidation
- On a fresh set of 3 train and 2 validation recordings, the same six edges and swing coefficients were reproduced. Local edge estimates at paired endpoints were approximately 1.82–2.08; non-edge estimates remained close to zero.
- Shared fit gave biases [1.471, -0.476, -0.507, 0.981, -1.524], self-damping [-0.497, -0.555, -0.486, -0.513, -0.497], and shared couplings [1.959, 2.019, 2.031, 1.911, 1.931, 2.027] for (1-2,1-5,2-3,2-4,3-4,4-5).
- Validation phase relation slopes were ~0.991 and left-endpoint phase derivative R² ~0.989; trapezoidal predicted phase updates give ~0.990–0.992 per-phase R². Final overall mean-per-variable one-step change R² = 0.5883.
- Graph semantics: emit directed dependencies among listed variables, not bus labels. For each coupled line, both endpoint phase variables drive both endpoint frequency equations through the phase difference. In addition, include `w_i -> w_i` self-damping and `w1,w_i -> phi_i` phase kinematics.

## Final revalidation
- On the latest 3-train/2-validation recordings, all findings were reproduced: local reciprocal edge coefficients were ~1.85–2.08 on the six edges and absent-line estimates were near zero. Shared estimates were biases [1.471,-0.476,-0.507,0.981,-1.524], damping [-0.497,-0.555,-0.486,-0.513,-0.497], and coupling [1.959,2.019,2.031,1.911,1.931,2.027].
- Tested VAR, pairwise-sine, flexible nonlinear, and previous-increment-augmented predictors with leave-one-recording-out CV. No lag/flexible predictor improved consistently; the physics swing predictor was slightly better than VAR on most frequencies. Keep the simple selected-edge fit.
- Final submission reproduced validation one-step mean-per-variable R² 0.5883 versus VAR(1) 0.5880. This is a small gain: stochastic/load noise limits frequency increment prediction, despite strong phase kinematics and topology recovery.

## Fresh run recheck (Episode 1, 3 train / 2 validation recordings)
- Data report: 4000 rows per recording, dt=0.05 s, no missing values. Validation trapezoidal phase kinematics were extremely strong (pooled phase-increment R²=0.99657).
- Regress each bus acceleration against intercept, own frequency, and all candidate sine phase differences. Reciprocal endpoint estimates again selected lines 1-2, 1-5, 2-3, 2-4, 3-4, 4-5, with true-line coefficients about 1.83–2.04. Nonedge coefficients were small; the largest was 0.254 for bus 1–4. This all-candidate control is preferable to relying on raw lagged correlations.
- Caution / discrepancy: this run's joint shared-line fit produced coefficients near 2 and plausible biases, but estimated own-w coefficients near zero (-0.05 to 0.02), not the ~-0.5 reported in earlier runs. Do not hard-code the prior damping without checking the acceleration construction, regressor alignment, and an alternate fit. Treat topology and coupling as better established than damping.
- Held-out sparse-sine acceleration model achieved mean one-step change R² 0.582; phase variables were ~0.99 R², frequencies only ~0.19–0.34. A train-fitted VAR frequency predictor plus trapezoidal phase kinematics submitted at 0.5879, essentially the supplied VAR benchmark 0.5880. Next run should compare held-out VAR and physics frequency predictions and test a simple blend; avoid claiming a clear predictive gain from swing dynamics alone.
- For graph output, each electrical line creates phase-variable -> frequency-variable dependencies at both endpoints; bus 1 has fixed phase 0, so only phi2–phi5 are graph nodes. Include w1 and wi -> phii kinematic arrows. The sparse graph was the same six lines as earlier.

## Episode 2 update (same 5-bus system, current recordings)
- The train-fitted VAR(1)+trapezoidal relative-phase predictor remains the best defensible score model: submission scored 0.5879, essentially the VAR(1) reference (0.5880).
- Additional leave-one-recording-out checks found no useful higher-order or nonlinear predictive gain for frequency changes: VAR(2) was -0.00083 mean R² worse than VAR(1); appending all pairwise sine phase features was -0.00045 worse; best among ridge penalties was essentially equal to OLS.
- Separate prediction from structural interpretation. The six sparse reciprocal sine lines and phase kinematics remain supported by prior system-identification tests, but predictive CV does not justify replacing the VAR with the physical model. Self-frequency damping was weak/inconsistent in this refit; avoid confident coefficients/edges for it.
- Graph formatting improvement: no self-loops unless independently supported; deduplicate edges. Relative-phase kinematics imply edges from w1 and wi into phii; line endpoint phases imply phase-variable -> frequency-variable arrows.
