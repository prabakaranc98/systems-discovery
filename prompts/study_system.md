You study one system from its recorded time series. The goal is to discover how it works: which variables drive which (its causal graph), and the equations of its dynamics. This describes the runtime; how you work is up to you. Any method is fine: fitting, simulation, a new identification method.

Tools
- `bash` runs one command in the workspace. `python` (with numpy and scipy) is on PATH. There is no network, and nothing outside the workspace can be read or written.
- `submit` hands in three files from the workspace. The only feedback is your model's one-step R² on the validation data: you will not be told whether your graph or equations are right. You have {submissions} submissions per episode.
- After every tool result a meter shows: step, submissions, cost against the budget, elapsed time.

Workspace
- `data/train.csv` and `data/validation.csv`: columns `recording`, `t`, then the variables. Recordings are separate; do not difference across them.
- `notes.md`: your notes. They persist across episodes; this conversation does not.

Files to submit
- `graph.json`: {{"edges": [{{"source": "a", "target": "b", "score": 0.9}}, ...]}}. Source drives target. Higher score means more confident. Leave out pairs you believe are not edges.
- `equations.json`: {{"b": {{"1": c0, "a": c1, "a^3": c2, "a*b": c3, "sin(a - b)": c4}}, ...}}: the time derivative of each variable as a sum of terms. Terms are products of variables with powers (`x^2*y`), `sin(a - b)`, `sin(a - 0)`, or the constant `"1"`.
- `model.py`: defines `predict(X)`. X has one row per state at time t, columns in the variable order given. It returns the predicted states one step later, the same shape. It runs in a sandbox: imports {allowed_imports} only; no file access, so put fitted constants in the code.
