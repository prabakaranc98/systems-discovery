"""El Niño–Southern Oscillation (ENSO), from four public NOAA monthly indices:
  nino34   sea-surface temperature anomaly, Niño 3.4 region (°C; NOAA PSL, ERSST v6)
  wwv      equatorial Pacific warm water volume anomaly, i.e. upper-ocean heat content (1e14 m³; NOAA PMEL; acknowledge GTMBA/PMEL)
  wind850  west Pacific 850 hPa trade-wind anomaly (m/s; NOAA CPC)
  soi      Southern Oscillation Index, sea-level pressure (standardized; NOAA PSL)
Monthly, 1980 to the latest month all four cover. Splits by time: search 1980–2009, validation
2010–2015, held-out 2016 onwards (which includes the 2023–24 El Niño and the 2026 event).

Partial truth, fixed on 2026-12-04 before any climate run, from the recharge oscillator (Jin 1997)
and the Bjerknes feedback, over the observed variables:
  expected   wwv -> nino34 (recharge: heat content leads SST)   nino34 -> wwv (discharge)
             nino34 -> wind850 (warm SST weakens the trades)     wind850 -> nino34 (wind-driven warming)
             wind850 -> wwv (wind stress drives recharge)        nino34 -> soi (SST drives the pressure seesaw)
  non-edges  direct only, given the others: soi -> wwv and wwv -> soi (via winds and SST), wwv -> wind850 (via SST)
The agent receives the original files, cut at 2015-12, in their native formats (missing values coded
as -99.99 or -999.9, fixed-width columns that can run together): cleaning is part of the task.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

NAMES = ["nino34", "wwv", "wind850", "soi"]
UNITS = {"nino34": "°C anomaly", "wwv": "1e14 m³ anomaly", "wind850": "m/s anomaly", "soi": "standardized"}
EXPECTED = [("wwv", "nino34"), ("nino34", "wwv"), ("nino34", "wind850"), ("wind850", "nino34"), ("wind850", "wwv"), ("nino34", "soi")]
NONEDGES = [("soi", "wwv"), ("wwv", "soi"), ("wwv", "wind850")]
SPLITS = {"search": (1980, 2009), "validation": (2010, 2015), "heldout": (2016, 2100)}


def _raw(root: Path) -> Path:
    return root / "data" / "external" / "climate" / "raw"


def _psl_table(path: Path) -> dict[tuple[int, int], float]:
    out = {}
    for line in path.read_text().splitlines()[1:]:
        parts = line.split()
        if len(parts) == 13 and parts[0].isdigit():
            for m, v in enumerate(parts[1:], start=1):
                val = float(v)
                if val > -99:
                    out[(int(parts[0]), m)] = val
    return out


def _cpc_anomaly(path: Path) -> dict[tuple[int, int], float]:
    """CPC fixed width: YEAR in 4 columns, then 12 values of 6 columns; the ANOMALY section only."""
    out, section = {}, None
    for line in path.read_text().splitlines():
        if "ANOMALY" in line:
            section = "anomaly"
            continue
        if "STANDARDIZED" in line or "ORIGINAL" in line:
            section = None
            continue
        if section == "anomaly" and line[:4].isdigit():
            year = int(line[:4])
            for m in range(12):
                tok = line[4 + 6 * m: 10 + 6 * m].strip()
                if tok and float(tok) > -99:
                    out[(year, m + 1)] = float(tok)
    return out


def _wwv(path: Path) -> dict[tuple[int, int], float]:
    out = {}
    for line in path.read_text().splitlines():
        parts = line.split()
        if len(parts) == 3 and parts[0].isdigit() and len(parts[0]) == 6:
            out[(int(parts[0][:4]), int(parts[0][4:]))] = float(parts[2]) / 1e14
    return out


def load(root: Path) -> tuple[np.ndarray, list[tuple[int, int]]]:
    """Aligned monthly table (months, 4) in NAMES order, and its (year, month) index."""
    r = _raw(root)
    series = {"nino34": _psl_table(r / "nina34.anom.data"), "wwv": _wwv(r / "wwv.dat"),
              "wind850": _cpc_anomaly(r / "wpac850.txt"), "soi": _psl_table(r / "soi.data")}
    months = sorted(set.intersection(*(set(s) for s in series.values())))
    months = [m for m in months if m[0] >= 1980]
    return np.array([[series[v][m] for v in NAMES] for m in months]), months


def split(X: np.ndarray, months: list[tuple[int, int]], name: str) -> np.ndarray:
    lo, hi = SPLITS[name]
    return X[[lo <= y <= hi for y, _ in months]]


def write_raw_until(root: Path, dest: Path, last_year: int = 2015) -> None:
    """Copy the original files into a workspace, keeping only rows up to last_year, format untouched."""
    dest.mkdir(parents=True, exist_ok=True)
    for name in ("nina34.anom.data", "soi.data", "wpac850.txt", "wwv.dat"):
        keep = []
        for line in (_raw(root) / name).read_text().splitlines():
            s = line.strip()
            year = int(s[:4]) if s[:4].isdigit() else None
            if year is None or year <= last_year:
                keep.append(line)
        (dest / name).write_text("\n".join(keep) + "\n")
