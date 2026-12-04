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

## External datasets

| Dataset | Ground truth | Source | Licence | Status |
|---|---|---|---|---|
| **Vehicle Energy Dataset (VED)**, Oh, Lee and others, IEEE T-ITS 2020 | Partial: vehicle physics (see `src/csd/systems/ev.py`) | [github.com/gsoh/VED](https://github.com/gsoh/VED), downloaded 2026-12-04 to `external/ved/raw/` | Apache-2.0 | **In use**: 3 EVs, 404 drives, 73.7 h; built with `python -I -m csd.systems.ev build` into `external/ved/ev_trips_1s.csv.gz` |
| **DREAM4 in-silico, 10-gene network 1** (Marbach et al.; DREAM4 challenge) | Gold-standard regulatory graph; knockout and knockdown steady states | Bioconductor `DREAM4` package tarball (TSV files read directly, no R), under `external/dream4/` | GPL (package) | **In use**: 5 time series × 21 points; train 3, validation 1, held-out 1 |
| **ENSO indices**: Niño 3.4 (NOAA PSL, ERSST), SOI (PSL), 850 hPa west Pacific wind (NOAA CPC `wpac850`), warm water volume (NOAA PMEL GTMBA `wwv.dat`) | Partial, from theory (`src/csd/systems/climate.py`) | psl.noaa.gov, cpc.ncep.noaa.gov, pmel.noaa.gov; downloaded 2026-12-04 to `external/climate/raw/`. WWV: acknowledge the GTMBA Project Office of NOAA/PMEL | US public domain (NOAA) | **In use**: 559 aligned months, 1980-01 to 2026-07; the agent gets the original files cut at 2015 |
| CausalRivers (Stein et al., ICLR 2025) | River connectivity for Bavaria (494 stations) and eastern Germany (666) | [arXiv:2503.17452](https://arxiv.org/abs/2503.17452); experiments repo `github.com/causalrivers/experiments` | To check before download | Tier 2–3 |
| Causal Chambers (Gamella, Peters, Bühlmann) | Known causal model of light and wind tunnels, with interventions | [arXiv:2404.11341](https://arxiv.org/abs/2404.11341) | CC BY 4.0 | Tier 4 |
