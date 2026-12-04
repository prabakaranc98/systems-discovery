"""Load an experiment config (TOML) into typed settings. Paths in a config are relative to it."""
from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path

from .motifs import Motif, motifs_from_dicts


@dataclass(frozen=True)
class DataConfig:
    T: int
    max_lag: int
    search_seeds: tuple[int, ...]
    heldout_seeds: tuple[int, ...]
    edge_weight: tuple[float, float]
    hidden_edge_weight: tuple[float, float]
    ar: tuple[float, float]
    hidden_ar: float
    burn_in: int
    validation_seeds: tuple[int, ...] = ()


@dataclass(frozen=True)
class EvalConfig:
    control_max: float
    timeout_s: float


@dataclass(frozen=True)
class LoopConfig:
    seed_program: Path
    prompts: Path
    episodes: int
    budget_usd: float
    greedy: float
    top_k: int
    history: int
    max_output_tokens: int


@dataclass(frozen=True)
class AcceptConfig:
    alpha: float = 0.2           # one-sided: accept if the lower `alpha` quantile of the paired gain is above 0
    screen_margin: float = 0.0   # search gain over the parent needed before validation is spent
    n_boot: int = 2000


@dataclass(frozen=True)
class AgentConfig:
    max_steps: int = 16          # LLM turns per episode
    submissions: int = 2         # submit calls per episode
    cmd_timeout_max: int = 60    # seconds; the agent picks each command's timeout up to this
    output_chars: int = 4000     # tool output kept (head and tail)
    max_output_tokens: int = 6000


@dataclass(frozen=True)
class Experiment:
    name: str
    path: Path
    motifs: tuple[Motif, ...]
    data: DataConfig
    eval: EvalConfig
    loop: LoopConfig
    agent: AgentConfig = AgentConfig()
    accept: AcceptConfig = AcceptConfig()


def _read(path: Path) -> dict:
    with path.open("rb") as f:
        return tomllib.load(f)


def load_experiment(path: str | Path) -> Experiment:
    path = Path(path).resolve()
    raw = _read(path)
    here = path.parent
    d, e, lp = raw["data"], raw["eval"], raw["loop"]
    return Experiment(
        name=raw["name"],
        path=path,
        motifs=motifs_from_dicts(_read(here / raw["motifs"])["motif"]),
        data=DataConfig(
            T=d["T"], max_lag=d["max_lag"],
            search_seeds=tuple(d["search_seeds"]), heldout_seeds=tuple(d["heldout_seeds"]),
            edge_weight=tuple(d["edge_weight"]), hidden_edge_weight=tuple(d["hidden_edge_weight"]),
            ar=tuple(d["ar"]), hidden_ar=d["hidden_ar"], burn_in=d["burn_in"],
            validation_seeds=tuple(d.get("validation_seeds", ())),
        ),
        eval=EvalConfig(control_max=e["control_max"], timeout_s=e["timeout_s"]),
        loop=LoopConfig(
            seed_program=(here / lp["seed_program"]).resolve(), prompts=(here / lp["prompts"]).resolve(),
            episodes=lp["episodes"], budget_usd=lp["budget_usd"], greedy=lp["greedy"],
            top_k=lp["top_k"], history=lp["history"], max_output_tokens=lp["max_output_tokens"],
        ),
        agent=AgentConfig(**raw.get("agent", {})),
        accept=AcceptConfig(**raw.get("accept", {})),
    )


def load_prices(path: str | Path) -> dict[str, tuple[float, float]]:
    return {k: (float(v[0]), float(v[1])) for k, v in _read(Path(path))["prices"].items()}
