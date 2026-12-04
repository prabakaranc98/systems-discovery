# Compare runs

Generated from `results/runs.jsonl` and `results/assessments/*.json` by `uv run csd compare`. Held-out AUROC; paired difference best − seed with a 95% interval. Theory, verifiability and explainability columns: seed → best.

| run | exp | harness | selection | spent | accepted / proposed | predictions true | held-out seed → best | best − seed [95%] | verdict | best − tuned baseline [95%] | gap closed | null intrusion | stability | lag accuracy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20261203-175551-tier0-hard | – | program-edit 0.1 | search | $0.019 | –/12 | – | 0.839 → 0.843 | +0.004 [-0.033, +0.040] | INCONCLUSIVE | -0.006 [-0.046, +0.034] TIES | -4% | 0.542 → 0.708 | 0.367 → 0.430 | 0.928 → 0.890 |
| 20261204-110615-tier0-hard | E002 | program-edit 0.2 | validation | $0.021 | 2/12 | – | 0.839 → 0.848 | +0.009 [-0.022, +0.041] | INCONCLUSIVE | -0.001 [-0.037, +0.035] TIES | -1% | 0.542 → 0.604 | 0.367 → 0.397 | 0.928 → 0.906 |
| 20261204-110620-tier0-hard-agent | E003 | agent-bash 0.3 | validation | $0.029 | 0/8 | 0.185 | 0.839 → 0.839 | +0.000 [+0.000, +0.000] | INCONCLUSIVE | -0.010 [-0.036, +0.019] TIES | 0% | 0.542 → 0.542 | 0.367 → 0.367 | 0.928 → 0.928 |
| 20261204-110933-tier0-hard-agent | E003 | agent-bash 0.3 | validation | $0.029 | 1/7 | 0.481 | 0.839 → 0.867 | +0.028 [+0.004, +0.052] | SUPPORTED | +0.018 [-0.012, +0.048] TIES | 20% | 0.542 → 0.583 | 0.367 → 0.371 | 0.928 → 0.909 |
| 20261204-111128-tier0-hard | E002 | program-edit 0.2 | validation | $0.019 | 1/12 | – | 0.839 → 0.851 | +0.012 [-0.017, +0.041] | INCONCLUSIVE | +0.002 [-0.032, +0.035] TIES | 6% | 0.542 → 0.583 | 0.367 → 0.394 | 0.928 → 0.909 |
| 20261204-111604-tier0-hard | E002 | program-edit 0.2 | validation | $0.020 | 3/12 | – | 0.839 → 0.865 | +0.026 [-0.009, +0.058] | INCONCLUSIVE | +0.016 [-0.021, +0.052] TIES | 18% | 0.542 → 0.583 | 0.367 → 0.409 | 0.928 → 0.905 |

## By experiment

| exp | harness | runs | mean best − seed | range | runs SUPPORTED | mean spent |
|---|---|---|---|---|---|---|
| E002 | program-edit 0.2 | 3 | +0.016 | +0.009 … +0.026 | 0/3 | $0.020 |
| E003 | agent-bash 0.3 | 2 | +0.014 | +0.000 … +0.028 | 1/2 | $0.029 |
| – | program-edit 0.1 | 1 | +0.004 | +0.004 … +0.004 | 0/1 | $0.019 |
