# Fitting with little data

- **Count parameters.** Compare n·L·(targets) with the number of transitions. When parameters approach the samples, least squares interpolates noise; held-out R² can be far below 0, worse than predicting "no change".
- **Shrink.** Ridge (L2) or lasso (L1); choose the penalty on validation data, not on training data.
- **Restrict.** Use fewer lags; regress on increments (x(t+1) − x(t)) rather than levels; fit only the edges a test supports.
- **Pool.** Share parameters across recordings of the same system; fit each recording separately only to check stability.
- **Baselines.** Always compare with persistence (no change) and a mean-reverting AR(1) per variable.
