# Playbook: particles

## What worked
- Treat recordings as independent: build all differences/transitions within a recording; never cross a recording boundary.
- For four positions and velocities at dt=0.05, estimate acceleration from `Δv/dt` and fit a shared physical form across particles and recordings:
  `a_i = c0 + gamma*v_i + alpha*x_i + beta*x_i^3 + k*sum_near(x_j-x_i)`.
- Use leave-one-recording-out checks for both coefficients and predictive performance. In this run the shared coefficients were stable near `[-0.02, -0.56, 3.9, -3.9, 0.31]`. Acceleration validation/held-out R² was around 0.27.
- For the discrete one-step forecast use `v_next=v+dt*a` and `x_next=x+dt*v+0.5*dt^2*a`. The half-acceleration position update slightly beat Euler; validation mean one-step R² was 0.6224, versus the provided VAR(1) reference 0.523.
- Graph: each velocity drives its own position; each velocity damps its own acceleration; each position has an onsite cubic restoring force; positions couple only along the nearest-neighbor chain.

## What did not work / cautions
- A broad unrestricted library (many linear, cubic, sine, and cross terms) gives collinearity and unstable/nonphysical individual coefficients without improving held-out scores.
- Adding distant-position or cross-velocity terms did not help; do not include them absent replicated evidence.
- Per-target free coefficients are less stable than pooled shared physics; boundaries naturally have one neighbor and interior particles two.
- Position forecasts are easy (R² ~0.99), but velocity forecast R² is only ~0.23–0.29 because thermal acceleration variation is noisy. Avoid overfitting it.
- Do not difference across runs or choose terms by validation performance. Tune/model-check with held-out recordings; reserve validation for final scoring.

See episode-2 lab entries H3/T3/T4 for evidence and `notes.md` for the fitted coefficients and next-step suggestion.

## Episode 1 replication / update
- Re-ran the local shared oscillator fit with three independent train recordings. LO-recording-out acceleration R² = 0.2726 and coefficients [-0.0242, -0.5580, 3.9103, -3.9170, 0.3076] for [constant, own velocity, own position, own cubic, neighbor displacement]. Estimates replicated across folds.
- LO-recording-out change R² with x_next=x+dt*v+0.5*dt²*a and v_next=v+dt*a = 0.6310; submitted validation score 0.6224.
- Ablating neighbor displacements reduced LO acceleration R² by 0.00628 (all folds positive), short of the pre-registered 0.01 criterion. Retain nearest-neighbor terms as modestly supported, lower-confidence graph edges; do not treat their independent causal effect as strongly isolated from correlated positions.
- For future identification, add nested whole-recording ablations with thresholds chosen in advance; clearly distinguish statistical support (consistent positive modest gain) from a practical effect threshold.

## Episode 2 update / final handoff
- Reconfirm data handling before fitting: three train and two validation recordings, 4000 rows each, dt=0.05, no missing values; never create lags across recordings.
- The pooled local model and its coefficients replicated; retain the chain graph but treat coupling edges as lower confidence than self-dynamics. The final shared coefficients from train were [-0.0241503, -0.558043, 3.910335, -3.916962, 0.307568] for [constant, own velocity, own position, own position cubed, sum of adjacent displacements].
- A one-lag correction to acceleration residuals generalized essentially not at all (LO pooled R² gain 0.0000025), so thermal noise is not usefully forecast from prior residuals at this order. Avoid adding residual AR terms.
- A separate kinematic check found Δx=dt*v+c*dt*Δv with c≈0.401 across all three train folds; using c=0.4 in the forecast modestly beat c=0.5 in each held-out run. The position-change R² was near 0.997, but this is smooth kinematics and the total eight-variable score gain was only 0.000066 (below a preregistered practical 0.001 threshold). Use c≈0.4 if preserving the final submitted predictor; do not claim a large score advantage.
- Final submitted model scored validation one-step change R² 0.6225, compared with 0.6224 for the prior model and 0.523 for VAR(1). Do not use validation for further tuning.
- What to try next only with further independent training runs: pre-register tests for modest particle-specific physical coefficients or alternative integration rules and use whole-recording holdouts. Do not broaden the polynomial library merely to chase tiny validation-score differences; prior unrestricted fitting was unstable and did not improve held-out performance.
