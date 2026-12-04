# Harness changelog

One entry per harness version. A version changes whenever something can alter what the loop proposes or how it is scored. Runs carry the version in `results/runs.jsonl` (`version` field), so results are compared within a version, and a version's effect is measured by an experiment that runs both.

| Version | Date | What changed | Why | Measured by |
|---|---|---|---|---|
| program-edit 0.1 | 2026-12-03 | Minimal loop: select parent, LLM edits the program (no tools), sandboxed evaluator, record. Selection by search score | D-006 | E001 (exploratory), E002 (planned) |
| program-edit 0.2 | 2026-12-04 | Acceptance gate: proposals that beat their parent on search are tested on separate validation systems (paired bootstrap, one-sided lower bound at alpha 0.2 above 0). Only accepted programs are parents; the best is chosen on validation. The prompt's history shows each attempt's verdict | E001 over-fitted by selecting on search (DESIGN §5) | E002 |
| agent-bash 0.3 | 2026-12-04 | The same gate, with its verdict in the `submit` feedback; a named parent must be accepted; a reflection turn at the end of each episode to update notes.md | Same; plus learning across episodes (DESIGN §3) | E003 |
| agent-bash 0.2 | 2026-12-04 | FreeHand-inspired agent: bash in the sandbox, persistent workspace and notes, meter, `submit` with hypothesis and prediction. OpenAI Responses API (reasoning models accept tools only there) | D-009 | E003 (planned) |

Not versioned as harness changes: evaluation-only additions (assessment scorecard, traces, figures, stronger baselines, `csd compare`). They change what we see, not what the loop does, so they are logged in the README.
