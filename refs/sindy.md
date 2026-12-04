# Sparse identification of dynamics (SINDy)

**Idea.** Write dx/dt = Θ(x)·ξ, where Θ is a library of candidate terms (constant, x_i, x_i·x_j, x_i³, sin(x_i − x_j)…) and ξ is sparse.
**Compute.**
1. Estimate derivatives with finite differences within each recording, or with smoothed differences when noise is high.
2. Scale the library columns.
3. Run sequential thresholded least squares: fit, zero the coefficients below a threshold, refit on the survivors, and repeat.

**Identifies.** Equations, and the causal graph they imply: variable i is a direct cause of j when i appears in j's equation.
**Fails when.**
- The library lacks the true term.
- Terms are nearly collinear over the visited states. Example: sin φ ≈ φ near equilibrium, which gives large coefficients that cancel.
- Noisy derivatives produce spurious small terms.
- Irrelevant variables are added: precision drops.
- Thresholds are too high: true terms are lost.

**Check.** Is a fitted coefficient stable across recordings, thresholds and data subsets? If not, it is not identified.
