# Evaluation

The rubric is fixed before the first build. Any later change to it is logged in DECISIONS.md.

## Rubric (draft; pass bars are proposals until you fix them at the end of Explore)

| Level | Measure | Pass bar | Baseline |
|---|---|---|---|
| Task | Edge-ranking score (AUROC, per D-003) on held-out Bavaria subgraphs | _Proposal:_ beats both the best published method and the Optuna-tuned baseline by more than the spread across search seeds | Best of VAR, VARLiNGAM, PCMCI, Dynotears, CDMI; the same method tuned with Optuna |
| Task (transfer) | The same score on eastern Germany subgraphs, with no further search | _Proposal:_ no worse than the tuned baseline | As above |
| Controls | Score on time-shuffled series; invariance to node order | ≈ 0.5 on shuffled series; identical scores under any node order | — |
| Insight | Every change between the seed and the discovered program is named, ablated, and labeled new or known | All changes accounted for | Seed program |
| System | API cost per run · wall-clock per run · runtime per subgraph | _Yours:_ cost cap (D-005) · overnight · within the runtime cap | Seed program |
| Usability | Someone else reruns search and evaluation from the README; time to first result | One command per stage | — |

## Results by version

Full record: [results/RESULTS.md](results/RESULTS.md), generated from `results/runs.jsonl`.

| Version | Date | Task | System | Usability | Notes and failures |
|---|---|---|---|---|---|
| v0.1 harness + tier0-hard, run 20261203-175551 | 2026-12-03 | Held-out 0.843 vs seed 0.839 (search 0.881 vs 0.848): **not past the pass bar** | $0.0195, ~4 min, 12/12 valid | `uv sync` plus 2 commands; 16 tests | Search gain did not carry over; trap rates rose on held-out (chain, collider, fork). No tuned baseline yet. One run, so variance unknown |
| program-edit 0.2, E002 (3 runs) | 2026-12-04 | Held-out best − seed +0.009, +0.012, +0.026; each interval includes 0; all tie the tuned baseline (0.849): **not past the pass bar** | $0.020 per run | Same commands | Gate caught 8 search-only gains. The reverse-direction penalty was accepted first in every run. Null intrusion worse in every run |
| agent-bash 0.3, E003 (2 runs) | 2026-12-04 | +0.000 and +0.028 [+0.004, +0.052] (SUPPORTED against the seed); ties the tuned baseline: **not past the pass bar** | $0.029 per run | `csd agent` | Acceptance 1/15. The agent used under a tenth of its budget. Notes show learning across episodes |
