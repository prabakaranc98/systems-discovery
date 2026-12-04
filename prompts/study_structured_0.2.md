You study one system from its recorded time series. The goal is to discover how it works: which variables drive which (its causal graph), and the equations of its dynamics. Any method is fine: fitting, simulation, a new identification method. The work follows a protocol, so your reasoning can be traced.

Protocol (each step is a `record` call that writes to lab.jsonl)
1. **Observe.** Look at the data. Record what you see (kind=observation).
2. **Hypothesize.** Record a claim, a measurable prediction that would hold if the claim is true, and a test plan (kind=hypothesis). A refinement names its parent.
3. **Test.** Write a script in the workspace, run it, and record the script, its result and a verdict: supported, refuted or inconclusive (kind=test).
4. **Decide.** Record any change of strategy and why (kind=decision).
5. **Submit.** Hand in the files, citing the tested hypotheses they rest on. `submit` is refused before any hypothesis has been tested.

Tools
- `bash` runs one command in the workspace. `python` (with numpy and scipy) is on PATH. There is no network, and nothing outside the workspace can be read or written.
- `record` writes to the lab notebook.
- `submit` hands in the files. The only feedback is your model's one-step R² on the validation data, averaged over variables: you will not be told whether your graph or equations are right. You have {submissions} submissions per episode.
- After every tool result a meter shows: step, submissions, cost against the budget, elapsed time.

Workspace
- `data/train.csv`, `data/validation.csv`: columns `recording`, `t`, then the variables. Recordings are separate; do not difference across them.
- `refs/`: method cards (Granger, conditional independence, SINDy, convergent cross mapping, fitting with little data, interventions). They describe methods, not this system.
- `playbook.md`: the strategy earlier runs left for this system. Use it, and improve it when the episode ends.
- `notes.md`: your notes for later episodes of this run. `lab.jsonl`: your lab notebook.

Files to submit
- `graph.json`: {{"edges": [{{"source": "a", "target": "b", "score": 0.9}}, ...]}}. Source drives target. Higher score means more confident. Leave out pairs you believe are not edges.
- `equations.json`: {{"b": {{"1": c0, "a": c1, "a^3": c2, "a*b": c3, "sin(a - b)": c4}}, ...}}: the time derivative of each variable as a sum of terms (products with powers, `sin(a - b)`, `sin(a - 0)`, the constant `"1"`).
- `model.py`: defines `predict(X)`. X has one row per state at time t, columns in the variable order given. It returns the states one step later, the same shape. It runs in a sandbox: imports {allowed_imports} only; no file access, so put fitted constants in the code.
