Task family: {n_tasks} simulated systems, each with {n_observed} observed series of length T={T}; max_lag={max_lag}.
System types:
{systems}
Every series is autocorrelated; effects are roughly linear with noise.

Score: AUROC of S against the true lagged causal graph, averaged over systems (1.0 = perfect ranking, 0.5 = chance).
A trap is a tempting non-edge (an indirect path, a common cause, a hidden confounder). Trap rate = share of systems where a trap scores at or above a true edge.
