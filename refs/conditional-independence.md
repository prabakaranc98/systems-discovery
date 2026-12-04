# Conditional independence tests and PCMCI

**Idea.** A non-edge leaves a fingerprint: X_i(t−τ) is independent of X_j(t) given a suitable set of other variables. PCMCI first selects likely parents per target (the PC step), then tests each link given the parents of both ends (the MCI step).
**Compute.** Partial correlation: residualize both variables on the conditioning set by least squares, correlate the residuals, and use a t-test with n − 2 − |Z| degrees of freedom.
**Assumes.** Causal Markov condition, faithfulness, causal sufficiency, and a test that fits the dependence (partial correlation is linear only).
**Fails when.**
- The test is too weak, as with nonlinear dependence under a linear test.
- Conditioning sets are too large for the sample size.
- Conditioning sets are chosen in a data-dependent order: results then change with column order. Make the selection order-free.
