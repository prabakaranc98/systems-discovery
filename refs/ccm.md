# Convergent cross mapping (CCM)

**Idea.** For coupled deterministic dynamics, if X drives Y then Y's history carries information about X. Reconstruct Y's state space from delay embeddings (Takens), and predict X from neighbours in that space. Skill that **rises with library length** indicates that X drives Y.
**Compute.**
1. Choose the embedding dimension E and the delay τ.
2. Find the E+1 nearest neighbours in Y's embedding.
3. Take a weighted average of their X values.
4. Correlate the predictions with the actual X while increasing the library size.

**Assumes.** Deterministic, weakly coupled dynamics on an attractor.
**Fails when.**
- Coupling is strong: synchrony makes both directions look causal.
- Noise is high.
- Series are short.
