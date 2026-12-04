# Playbook: EV telemetry

## Strategy
- Treat recordings as separate trajectories; form t→t+1 pairs only inside each recording. Split by recording, never by rows, for model selection.
- Optimize R² of increments. Score each target separately and average equally; zero-change persistence is the reference. Weak outputs contribute little, so avoid allowing noisy regression on them to dominate model choice.
- Standardize predictors using training transitions. Compare linear, quadratic and cubic polynomial features with ridge regression on grouped holdouts. Full-state polynomial features can outperform narrowly selected predictor subsets; verify ablations empirically.
- Tune complexity and regularization using multiple grouped splits. A target-specific model or a modest ensemble may improve robustly, but per-target hyperparameter selection on a single fold can overfit. Degree 4 is particularly prone to unstable high-order effects; validate it across multiple independent recording splits and prefer a blend over replacing a stable lower-degree model when gains are small.
- Estimate ridge strength relative to the number of rows if using normalized Gram matrices; translating between `X.T @ X` regularization and `(X.T @ X)/n` regularization matters.
- Fit final models on all training transitions only after model choice. Keep the implementation's centered, standardized polynomial evaluation numerically stable. If equations.json needs expanded raw monomials, independently evaluate it on random states against model.py; high powers and large state offsets can cause cancellation.
- Check per-target validation performance and retain a persistence/constant alternative for weak targets only if grouped tests establish a benefit. Small positive/negative R² for rare or sparse transitions may just be noise.
- Maintain protocol records for observations, hypotheses, scripts/tests and decisions. Cite tested hypotheses at submission. Submit early enough to leave time for end-of-episode notes updates.

## Findings
- Train data contained 242 recordings and validation 81, with 151,414 training rows and 59,448 validation rows. Validation score is mean per-variable one-step increment R²; VAR(1) reference was 0.097.
- Episode 1: All-state cubic ridge model scored 0.1275 validation R². On grouped holdouts, speed/current/voltage were the main predictable changes (approximately .56/.08/.25); SOC, OAT, heater and AC changes were near zero R². All-input models outperformed small predictor subsets. Predictive tests supported current-state dependence for speed and voltage changes, including current contributing strongly; this is predictive evidence, not full causal identification.
- Episode 2 H5: Across two grouped splits, target-specific degree/regularization choices modestly improved target-wise tuned mean scores over a shared cubic baseline, especially for current. This result was potentially selection-sensitive.
- Episode 2 H6: A lower-penalty degree-4 voltage/current hybrid caused voltage overfit on additional grouped splits and was refuted.
- Episode 2 H7: Blending 25% of a degree-4 current model (normalized ridge penalty .001) with the cubic predictor increased grouped-holdout mean R² on all five evaluated splits; full degree-4 current was less robust. Other target predictors were unchanged.
- Second submission used the stable cubic all-state predictor plus the 25% degree-4 current blend and scored 0.1281 validation R²; per-target scores speed .5333, current .0911, voltage .2613, SOC .0037, OAT .0003, heater .0054, AC .0017. The improvement over submission 1 was small (+0.0006).
- Physical paths such as current→voltage/SOC, HVAC loads→current and ambient temperature→HVAC are plausible, but most graph edges were not directly established by interventions. Sparse instantaneous-state predictions of SOC/HVAC/ambient changes indicate limited forecastability in this setup, not absence of physical causation.
