# Playbook: five-bus power network

## Data handling
- CSV columns start `recording,t,w1,...,w5,phi2,...,phi5`; state slice begins at index 2. Frequencies are rad/s, angles are radians, sampling interval is .05 s.
- Process each recording independently. Never form transitions across recording boundaries.
- Report ranges, missing values, within-recording autocorrelations, and lagged correlations. High persistence and shared phase movement mean raw correlations/Granger alone are poor edge evidence.

## Identification strategy that worked
1. Test the phase kinematic identity directly on held-out recordings: for i=2..5, `Δphi_i ≈ .05/2 * [(wi-w1)_t + (wi-w1)_(t+1)]`. It had held-out increment R²≈.99657. Use this identity to predict phases with a trapezoid update.
2. For frequency equations, use `theta_1=0`, `theta_i=phi_i`, and candidate interaction terms `sin(theta_j-theta_i)`. Regress forward changes `(w_i[t+1]-w_i[t])/.05` against a constant, own frequency and candidate line terms. Pool transitions but respect recordings.
3. Determine topology using reciprocal evidence: a physical line should have a substantial coupling coefficient in both endpoint equations; fit all competing candidate sines rather than testing one at a time. Held-out bus-local regressions separated six reciprocal lines (1-2, 1-5, 2-3, 2-4, 3-4, 4-5) from nonedges. Then refit jointly with one symmetric/shared coefficient per edge for a compact stable model.
4. Model derivatives as bus bias + negative self-damping + sum of signed sine-coupling terms. Estimated shared line strengths were close to 2, damping about .5. Kinematic phase dynamics are `dphi_i/dt=wi-w1`.
5. For one-step predictions, Euler-step frequencies using fitted acceleration and trapezoid-step phases using current and predicted endpoint frequencies. This attained validation one-step change R²=.5883, a small but real edge over VAR(1) .588.

## What did not help
- A convex global blend of swing and VAR, with blend weight selected from leave-one-recording-out training predictions, improved OOF mean R² by just .000017 (threshold .001 not met); keep swing-only for simplicity.
- Replacing start-of-step sine features by midpoint-advanced phase differences did not help OOF prediction (R² .582987 versus .583025, difference -0.000037). No reason to alter the existing start-phase fit.
- Raw lag correlations and high-frequency persistence cannot establish topology; seek out-of-recording incremental prediction and reciprocal endpoint coefficients.
- More complexity is unlikely to raise score substantially because load noise dominates frequency increments. Keep any proposed changes only if an out-of-recording control/held-out test demonstrates an improvement.

## Current benchmark / files
- Training 12,000 rows across 3 recordings; validation 8,000 across 2 recordings.
- Existing graph/equation/model files implement the six-line swing system, trapezoidal phase update and Euler frequency update.
- Validation score on final submission: .5883 (reference VAR(1): .5880).
