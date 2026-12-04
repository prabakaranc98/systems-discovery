"""Electric-vehicle telemetry from the Vehicle Energy Dataset (VED; Oh, Lee and others, IEEE T-ITS 2020;
github.com/gsoh/VED, Apache-2.0). Three EVs (VehId 10, 455, 541), real drives in Ann Arbor, ~1 s rows.

No causal graph is given with the data. Vehicle physics gives a partial truth instead, over the
measured signals (acceleration is derived from speed, so it is kept for physics fits, not for the graph):
  speed            <- battery current        (motor current is torque; torque precedes motion)
  battery current  <- speed, heater, AC      (load grows with speed; auxiliary loads draw current)
  state of charge  <- battery current        (charge counting: dSOC/dt = -I / capacity)
  battery voltage  <- battery current, SOC   (V = OCV(SOC) - R * I)
  heater power     <- outside temperature
  outside temperature is exogenous: nothing in the car causes it (the only edges labeled impossible).
First version (2026-12-04) labeled speed -> current only, a demand-side identity; Granger found
current -> speed, which is the temporal mechanism, so both are expected (a feedback loop).
Downloaded archives are untrusted: they are only parsed as CSV, never executed.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

import numpy as np

EV_IDS = (10, 455, 541)
COLUMNS = {"Vehicle Speed[km/h]": "speed_kmh", "HV Battery Current[A]": "current_a", "HV Battery Voltage[V]": "voltage_v",
           "HV Battery SOC[%]": "soc_pct", "OAT[DegC]": "oat_c", "Heater Power[Watts]": "heater_w",
           "Air Conditioning Power[Watts]": "ac_w"}
KEYS = ["VehId", "Trip", "Timestamp(ms)"]
VARIABLES = ["speed_kmh", "current_a", "voltage_v", "soc_pct", "oat_c", "heater_w", "ac_w"]  # measured signals only
UNITS = {"speed_kmh": "km/h", "accel_ms2": "m/s²", "current_a": "A (negative = discharge)", "voltage_v": "V",
         "soc_pct": "%", "oat_c": "°C", "heater_w": "W", "ac_w": "W", "power_kw": "kW"}
# physics-given partial truth: (cause, effect)
EXPECTED = [("current_a", "speed_kmh"), ("speed_kmh", "current_a"), ("heater_w", "current_a"), ("ac_w", "current_a"),
            ("current_a", "soc_pct"), ("current_a", "voltage_v"), ("soc_pct", "voltage_v"), ("oat_c", "heater_w")]
# the only edges physics strictly rules out: nothing in the car drives the weather
FORBIDDEN = [(v, "oat_c") for v in VARIABLES if v != "oat_c"]


def extract_ev_rows(raw: Path, out: Path, scratch: Path) -> Path:
    """Stream every weekly CSV out of the two archives, keep EV rows and the needed columns."""
    import pandas as pd
    import py7zr
    out.mkdir(parents=True, exist_ok=True)
    frames = []
    for part in sorted(raw.glob("VED_DynamicData_Part*.7z")):
        tmp = scratch / part.stem
        shutil.rmtree(tmp, ignore_errors=True)
        tmp.mkdir(parents=True)
        with py7zr.SevenZipFile(part, "r") as z:
            z.extractall(path=tmp)
        for csv in sorted(tmp.rglob("*.csv")):
            df = pd.read_csv(csv, usecols=KEYS + list(COLUMNS), low_memory=False)
            frames.append(df[df.VehId.isin(EV_IDS)].rename(columns=COLUMNS))
            csv.unlink()
            print(f"  {part.name}/{csv.name}: {len(frames[-1])} EV rows", flush=True)
        shutil.rmtree(tmp, ignore_errors=True)
    ev = pd.concat(frames).sort_values(KEYS).reset_index(drop=True)
    path = out / "ev_rows.csv.gz"
    ev.to_csv(path, index=False, compression="gzip")
    return path


def trips_1s(rows_path: Path, out: Path, min_seconds: int = 180) -> Path:
    """Resample each trip to a 1 s grid (linear interpolation over short gaps), add acceleration and power."""
    import pandas as pd
    ev = pd.read_csv(rows_path)
    keep = []
    for (veh, trip), g in ev.groupby(["VehId", "Trip"]):
        g = g.drop_duplicates("Timestamp(ms)").set_index(pd.to_timedelta(g["Timestamp(ms)"].drop_duplicates().values, unit="ms"))
        g = g[list(COLUMNS.values())].apply(pd.to_numeric, errors="coerce")
        r = g.resample("1s").mean().interpolate(limit=5, limit_area="inside")
        r = r.dropna(subset=["speed_kmh", "current_a", "voltage_v", "soc_pct"])
        if len(r) < min_seconds:
            continue
        r = r.fillna({"heater_w": 0.0, "ac_w": 0.0}).ffill().bfill()
        v = r["speed_kmh"].to_numpy() / 3.6
        r["accel_ms2"] = np.diff(v, prepend=v[0])  # backward difference: uses only the past (no leak)
        r["power_kw"] = r["voltage_v"] * r["current_a"] / 1000.0
        r.insert(0, "t_s", np.arange(len(r)))
        r.insert(0, "trip", int(trip))
        r.insert(0, "veh", int(veh))
        keep.append(r.reset_index(drop=True))
    trips = pd.concat(keep, ignore_index=True)
    path = out / "ev_trips_1s.csv.gz"
    trips.to_csv(path, index=False, compression="gzip")
    return path


def load(root: Path):
    """The 1 s trips table (build it first with `python -I -m csd.systems.ev build`)."""
    import pandas as pd
    return pd.read_csv(root / "data" / "external" / "ved" / "ev_trips_1s.csv.gz")


def split_trips(df, seed: int = 0):
    """Split by trip (never within a trip): 60% search, 20% validation, 20% held-out."""
    trips = df[["veh", "trip"]].drop_duplicates().to_numpy()
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(trips))
    n1, n2 = int(0.6 * len(idx)), int(0.8 * len(idx))
    pick = lambda ix: {tuple(t) for t in trips[ix]}  # noqa: E731
    return pick(idx[:n1]), pick(idx[n1:n2]), pick(idx[n2:])


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "build":
    root = Path(sys.argv[2]) if len(sys.argv) > 2 else Path.cwd()
    ved = root / "data" / "external" / "ved"
    rows = extract_ev_rows(ved / "raw", ved, ved / "tmp")
    print("rows:", rows)
    print("trips:", trips_1s(rows, ved))
