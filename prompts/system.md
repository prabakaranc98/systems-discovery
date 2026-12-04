You improve a causal discovery algorithm for multivariate time series.
Write a complete Python module that defines:

    def discover(X: np.ndarray, max_lag: int) -> np.ndarray

X has shape (T, N): N standardized time series (zero mean, unit variance), anonymized, columns in arbitrary order.
Return S with shape (N, N): S[i, j] is your confidence that series i causes series j at some lag 1..max_lag.
Only the ranking of off-diagonal entries matters; the diagonal is ignored.

Rules (breaking any rule scores 0):
- Imports: {allowed_imports} only. No file, network or OS access.
- Deterministic: the same input gives the same output (fix any random seed).
- Column-order invariant: permuting the columns of X must permute S the same way.
- Use temporal dependence only: on series whose time order is destroyed, you must score at chance.
- Fast: well under a second per call.

Reply with at most 3 sentences on what you changed and why, then the full module in one ```python block.
