# Data repository

| Folder | What | Source of truth | In git |
|---|---|---|---|
| `synthetic/<config>/` | Tasks generated from a config: `search/` and `heldout/`, one `.npz` per system and seed | The config plus seeds; regenerate any time with `uv run csd data --config configs/<config>.toml` | `manifest.json` only (arrays are regenerable) |
| `external/<dataset>/` | Real datasets with known causal ground truth, downloaded as they come into use | The original publisher; see the table below | No (download script and provenance only) |

## Task file format (`.npz`)

| Array | Shape | Meaning |
|---|---|---|
| `X` | (T, n) | Observed series, standardized per column, in the order of `names` |
| `truth` | (n, n) bool | `truth[i, j]` is True when i causes j at some lag (summary graph) |
| `names` | (n,) | Observed node names; hidden nodes are never stored |
| `traps` | (k, 2) | Tempting non-edges (indirect path, common cause, hidden confounder) |

`manifest.json` records the config's sha256, the generation time and a sha256 per task.
`uv run csd data --config … --verify` regenerates the tasks and reports any file whose checksum changed, for example after a change to the simulator.

## Boundary

Programs under evaluation never read this folder. The evaluator passes them `X` only, in a sandbox that cannot read the project.
Ground truth (`truth`, `traps`) stays with the evaluator.

## External datasets (planned, not yet downloaded)

| Dataset | Ground truth | Source | Licence | Status |
|---|---|---|---|---|
| CausalRivers (Stein et al., ICLR 2025) | River connectivity for Bavaria (494 stations) and eastern Germany (666) | [arXiv:2503.17452](https://arxiv.org/abs/2503.17452); experiments repo `github.com/causalrivers/experiments` | To check before download | Tier 2–3 |
| Causal Chambers (Gamella, Peters, Bühlmann) | Known causal model of light and wind tunnels, with interventions | [arXiv:2404.11341](https://arxiv.org/abs/2404.11341) | CC BY 4.0 | Tier 4 |
