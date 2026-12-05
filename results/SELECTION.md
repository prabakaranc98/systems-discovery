# Which submission a study reports: validation R² alone, or with truth-free checks (issue #5)

Offline, free: every past run with at least two scored submissions (83 runs), re-chosen under two rules (`src/csd/selection.py`).
- **"r2":** the best validation R² (what every run used so far).
- **"checks":** among submissions within 0.005 of the best validation R², drop those that blow up when a variable is pushed by 3 SD for 10 steps (training data only, truth-free), then take the fewest equation terms.

| | Result |
|---|---|
| Runs where the rules choose differently | **4 of 83**: usually the best-R² submission is also stable and parsimonious |
| Equation-term precision, checks minus r2 | **+0.27** [+0.04, +0.40]; better in 3 of 3 |
| Graph AUROC, checks minus r2 | +0.04 [0.00, +0.11]; better in 2, worse in 0 |
| Interventional or knockout score, checks minus r2 | −0.05 [−0.13, +0.01]; better in 1, worse in 2 (n = 4) |
| Chose a model that blows up under a push | 1 of 83 under either rule (no stable alternative was within the tolerance) |

**Reading:** a small, truth-free gain in parsimony (fewer spurious equation terms) at no measurable cost, from little data (4 differing runs). Adopted as the rule for agent-study 0.5. Every study from now on records the choice under **both** rules (`chosen_r2`, `chosen_checks`), so the evidence keeps accumulating without another paid run.
