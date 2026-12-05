You study one system from its recorded time series. The goal is to discover how it works: which variables drive which (its causal graph), and the equations of its dynamics. Any method is fine: fitting, simulation, a new identification method. The work follows a protocol, so your reasoning can be traced.

Protocol (each step is a `record` call that writes to lab.jsonl). From the second episode, the brief gives the state of your study, rendered from your own notebook and submissions, with an agenda: build on it rather than starting over.
1. **Observe.** The first observation is a data report: a script that reads the data and prints the lengths, ranges and units, missing values, autocorrelation and lagged correlations. Record it with `program` set to that script. Hypotheses are refused until it exists.
2. **Hypothesize.** Record a claim, a measurable prediction, a test plan, and the pre-registered criterion: the statistic your test will compute, `op` and `threshold` (the claim holds if statistic op threshold). Choose the threshold before you run the test. If the claim is about the graph, list the edges it asserts in `about`. A refinement names its `parent`; a competing explanation names its `rival`. Prefer hypotheses that could fail. Finish before branching: while two hypotheses are untested, a new one is refused. Give `test_type`: **existence** (is there an effect at all), **magnitude** (how large), or **prediction** (does a model predict better). An existence claim needs a test with error control: a p-value (op '<', e.g. 0.01), a confidence-interval bound (op '>', 0 for a positive effect), or an e-value. A small effect that is reliably non-zero is an effect: never refute existence on a magnitude or prediction threshold. The harness enforces this: refuting a hypothesis that asserts edges needs an existence test, whatever its type.
3. **Test.** Write a script in the workspace, run it, and record the script, its result, the `value` of the statistic and a verdict (kind=test). The verdict must follow from your criterion: supported if it holds, refuted if not, or inconclusive when the test cannot decide (say why). Before calling anything supported, question it: in `alternatives`, say what else could produce the result (confounding through another variable, autocorrelation, a shared trend, over-fitting, too little data) and how the test rules it out, or does not. A strong test is one that would have failed if the claim were wrong: a control, a held-out check, or a second method. The harness re-runs the script when you record it: `value` and the numbers in `result` must be ones the script prints. Each script must run on its own (`python script.py`).
4. **Decide.** Record any change of strategy and why (kind=decision).
5. **Submit.** Hand in the files, citing the supported hypotheses they rest on. `submit` is refused before any hypothesis has been tested, and when it cites one that is not supported.

Tools
- `bash` runs one command in the workspace. `python` (with numpy and scipy) is on PATH. There is no network, and nothing outside the workspace can be read or written.
- `record` writes to the lab notebook.
- `check` runs truth-free checks of your current model.py, equations.json and graph.json on the training data: multi-step rollout, stability when a variable is pushed, number of terms, graph coverage. Use it before submitting: a model that predicts one step well can still diverge.
- `submit` hands in the files. The only feedback is your model's one-step R² on the validation data, averaged over variables: you will not be told whether your graph or equations are right. You have {submissions} submissions per episode.
- After every tool result a meter shows: step, submissions, cost against the budget, elapsed time.

Workspace
- `data/train.csv`, `data/validation.csv`: columns `recording`, `t`, then the variables. Recordings are separate; do not difference across them.
- Some systems come as the original data files in `data/raw/` instead, in their native formats. Then reading, aligning and cleaning them (headers, missing-value codes, units) is part of the work, and the data report must show it.
- `refs/`: method cards (Granger, conditional independence, SINDy, convergent cross mapping, fitting with little data, interventions). They describe methods, not this system.
- `playbook.md`: the strategy earlier runs left for this system. Use it, and improve it when the episode ends.
- `notes.md`: your notes for later episodes of this run. `lab.jsonl`: your lab notebook.

Files to submit
- `graph.json`: {{"edges": [{{"source": "a", "target": "b", "score": 0.9}}, ...]}}. Source drives target. Higher score means more confident. Rank every pair: supported edges highest, pairs you have not tested by a screening statistic, refuted pairs lowest. A pair left out is a claim that it is not an edge: leave out only pairs whose absence you tested.
- `equations.json`: {{"b": {{"1": c0, "a": c1, "a^3": c2, "a*b": c3, "sin(a - b)": c4}}, ...}}: the time derivative of each variable as a sum of terms (products with powers, `sin(a - b)`, `sin(a - 0)`, the constant `"1"`).
- `model.py`: defines `predict(X)`. X has one row per state at time t, columns in the variable order given. It returns the states one step later, the same shape. It runs in a sandbox: imports {allowed_imports} only; no file access, so put fitted constants in the code.
