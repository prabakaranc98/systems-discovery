# Granger causality (conditional)

**Idea.** i "Granger-causes" j if the past of i improves the prediction of j beyond the past of every other variable.
**Compute.** Regress x_j(t) on lags 1..L of all variables (the full model), and again without i's lags (the reduced model). F = ((RSS_red − RSS_full)/L) / (RSS_full/dof). Stack rows from separate recordings; never build lags across recordings.
**Assumes.** All common causes are observed (causal sufficiency), lagged effects, stationarity, roughly linear effects.
**Identifies.** The lagged summary graph, when the assumptions hold.
**Fails when.**
- A hidden common driver exists: you get a false edge.
- Effects act within one sampling step (contemporaneous).
- The relationship is strongly nonlinear.
- A variable is a deterministic function of another, such as a derivative: degenerate, identical scores.
- There are few samples relative to n·L parameters: overfitting.
