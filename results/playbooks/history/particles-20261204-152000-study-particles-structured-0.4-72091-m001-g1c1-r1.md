## Strategy

- Begin with the existing data report; verify it is present and reproducible rather than duplicating it. Keep recordings independent, never difference across recording boundaries, and use measured dt.
- Treat screening correlations and regression coefficients as candidate rankings, not decisions. For graph claims, state the conditioning set, target population, and whether the claim is direct conditional association, prediction, or intervention-level causation.
- For autocorrelated time series, resample contiguous blocks within each recording. Use simultaneous/max-statistic or other error-controlled intervals over screened candidates; explicitly state whether a group claim means at least one or every listed pair. A group test does not decide all member edges.
- Select candidates on training data, confirm pre-specified individual claims on unused recordings where possible. If validation has few runs, qualify generalization; do not silently reinterpret a failed group claim as support/absence for every edge.
- Differentiate magnitude, existence, and prediction. A small predictive gain does not refute edge existence. A confidence bound failing a magnitude threshold is inconclusive unless a registered equivalence/absence test decides it.
- Carry forward all unresolved pairs/driver classes. In a new episode, test at least one unexamined driver class or rival before tuning an existing predictor. Nonlinear feature tests should use held-out recordings and be described as prediction unless their inferential design explicitly tests conditional effects.
- Fit equations with within-recording transitions and simple physical baselines first. Terms in a fitted equation are not themselves verified causal edges. Compare persistence and a linear VAR benchmark, and don't claim superiority if validation says otherwise.
- Before submission run the truth-free check; inspect multi-step rollout, one- and three-SD push behavior, term count, and graph coverage. Revise unstable or overly complex models if possible; otherwise clearly qualify pushed and long-horizon claims. Include every ordered pair in graph.json; only omit a pair if its absence was actually tested. Rank supported edges highest, provisional pairs by a disclosed screening statistic, and tested absences lowest.
- Keep scripts standalone and ensure their printed values exactly match notebook test values. Record strategy decisions and leave a compact ledger of supported, unresolved, and untested branches.

## Findings

- This run's system is a four-particle position/velocity time series with thermal noise and dt=0.05. Data-specific evidence, graph decisions, equations, and score are in notes.md and lab.jsonl; the next run should not assume any untested graph edge or coefficient.
