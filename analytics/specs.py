"""Shared paths and nominal specifications (single source of truth)."""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = Path(os.environ.get("ERAG_DB", ROOT / "data" / "machines.db"))

with open(ROOT / "config" / "nominal_ranges.json", encoding="utf-8") as _f:
    SPECS = json.load(_f)

TREND_THRESHOLD = SPECS["cycle_trend_threshold"]
Z_THRESHOLD = SPECS["anomaly_z_threshold"]
PARAMETERS = ("cycle_time", "temperature", "vibration", "torque")


def out_of_range(means: dict) -> list:
    """Return the parameters whose mean lies outside the nominal range.

    `means` maps parameter name -> mean value (None values are skipped).
    """
    bad = []
    for name in PARAMETERS:
        value = means.get(name)
        if value is None:
            continue
        spec = SPECS[name]
        if not (spec["min"] <= value <= spec["max"]):
            bad.append(name)
    return bad
