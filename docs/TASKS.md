# Writing a task

A harness has a model, tools, memory and a protocol. The part most often left to chance is the **task**: what the agent is told, what it is given, and what it is asked to hand in.

A bad task makes the whole run meaningless, however good the loop:
- **underspecified:** units or the sampling missing; the format left to guesswork;
- **leaky:** the description hints at the answer, or held-out data sits in the workspace;
- **unanswerable:** it asks for structure the data cannot identify;
- **memorized:** the model recalls the answer instead of discovering it.

SWE-bench Verified is the precedent: annotators removed underspecified issues and unfair tests from SWE-bench before the scores meant much. *Recalled; not re-read.*

So in CD² a task is a first-class, versioned artifact, written and checked before any run.

## 1. What a task specifies

One file per task: `configs/tasks/<system>/<task>.toml`. Today the description lives in `study.build`; it moves here. Fields:

| Field | What | Shown to the agent |
|---|---|---|
| `question` | the research question in one sentence, e.g. "Which indices drive Niño 3.4 changes, and at what lead?" | yes |
| `variables` | name, meaning, units, for each variable | yes (or anonymized, below) |
| `data` | provenance; format; sampling interval; recordings; missing-value codes, or `cleaning = "agent"` when finding them is part of the task (climate) | yes |
| `splits` | train, validation (both in the workspace), held-out (never in the workspace) | train and validation only |
| `priors` | what domain knowledge the agent may use; `anonymize = true` for the recall control | the allowed part |
| `deliverables` | graph, equations, model, identifiability report; formats | yes |
| `feedback` | the truth-free signal the agent sees on submission (validation R² today) | yes |
| `truth` | pointer to the truth or labels; partial or full | **no** |
| `identifiability` | the card from [IDENTIFIABILITY.md](IDENTIFIABILITY.md): what this data can decide | **no** |
| `implications` | intervention data, invariance groups, the forecast lead | **no** |
| `version` | bumped on any change; stamped on every run | – |

## 2. Task lint: checks before a task may run

`csd task lint` runs these before any run (planned; today they are done by hand):

1. **Complete.** Every variable has units and meaning. The sampling interval, splits and format are stated. Every deliverable has a format and an example.
2. **No leakage in the text.** Over every pair of truth edges, no sentence names both variables with a causal verb (drives, causes, affects, leads), and no equation term of the truth appears. Flags go to a person.
3. **No leakage in the workspace.** The workspace is built, then scanned:
   - no held-out rows (climate: no year after the validation end);
   - no truth files;
   - no file names that encode the answer.
4. **Answerable.** Every item the task scores is identifiable from the given data, per the identifiability card. Otherwise the task either scores only the identifiable part, or asks the agent to report identifiability for the rest.
5. **Feedback is truth-free.** The submission signal is computed without truth or held-out data.
6. **Recall control.** An anonymized twin exists: variables renamed x1…xn, domain words removed, units kept. On climate and biology a model may know the answer from its training (the recharge oscillator; DREAM4 papers). If the named task scores much higher than its anonymized twin, the difference is recall, not discovery.

## 3. Several tasks per system

One system, several questions, each with its own deliverable and score (`configs/tasks.toml` is the catalog):

| Task | Asks | Scored by |
|---|---|---|
| graph | which variables drive which | AUROC on the identifiable part, implied-independence pass rate |
| equations | the dynamics | term precision and recall; variance-inflation-aware |
| forecast | predict ahead | held-out R²; climate: Niño 3.4 at lead 6 |
| intervention | what happens under do(x) or a knockout | interventional error (simulators, DREAM4) |
| identifiability | what this data can and cannot decide, and why | agreement with the card |
| partial | the same with some states hidden | as above, against the reduced card |

## 4. Implemented: any task is a file (`src/csd/taskspec.py`)

Both loops now take any task written as `configs/tasks/<id>.toml`, with no code changes. The discovery loop studies it; the meta-loop can put it in its training, selection or test set.

| Data | How | Example |
|---|---|---|
| A CSV of recordings | columns `recording, t`, then the variables; splits by recording id; truth optional (`edges`, `non_edges`, `equations`) | `uv run csd task new my-task --csv data.csv` scaffolds the file; fill in the meanings, units and question |
| Equations to simulate | right-hand sides over all variables; `hidden` lists variables simulated but not observed; truth derived from the equations (direct edges among observed variables) | [chain4-hidden](../configs/tasks/chain4-hidden.toml) (a hidden mediator: Granger 0.62), [fhn3-weak](../configs/tasks/fhn3-weak.toml) (weak couplings, short recordings) |

- `uv run csd task list`: the built-in systems and the task files.
- `uv run csd task lint <id>`: checks 1–3 and 5 of §2. These are completeness, leakage in the text, leakage in the workspace, truth and data size, plus a warning when hidden variables make some pairs undecidable.
- `uv run csd study --system <id>`, `csd campaign` and `csd metasearch`: unchanged, for any id.
- **Without truth, a task still runs:** it is scored on truth-free measures (validation R², the `check` tool).
- **Per task, the agent gets general affordances only** (D-017): bash, Python, the data, and the record, check and submit interface. No method cards and no playbook.

## 5. Order of work

1. ✅ Task files (CSV and equation-defined), `csd task new` and `csd task lint`. Still to do: move the five built-in descriptions into task files.
2. Write `csd task lint` checks 1–3 and 5 (mechanical), then 4 (needs the identifiability cards).
3. Add the anonymized twins for climate and biology, and run named against anonymized as an experiment.
