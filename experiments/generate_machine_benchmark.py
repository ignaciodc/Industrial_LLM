"""
Generate the machine-level benchmark (experiments/datasets/machine_benchmark.json).

Every question names a machine, so that the planner, the deterministic tool,
the evidence builder and the validator are all exercised. The reference answers
are computed here, directly from data/machines.db with an implementation that
is independent from the pipeline (pandas, no import from agent/ or analytics/
other than the shared nominal ranges), so the benchmark does not grade the
tool against itself.

Run (after python database/create_machine_db.py):
    python -m experiments.generate_machine_benchmark
"""
import json
import sqlite3
from pathlib import Path

import numpy as np
import pandas as pd

from analytics.specs import DB_PATH, SPECS

OUT = Path(__file__).resolve().parent / "datasets" / "machine_benchmark.json"

MACHINES = ["M1", "M2", "M3", "M9", "M10", "M11", "M12", "M13"]
UNKNOWN_MACHINES = ["M15", "M20", "M42", "M99"]
PARAMS = ["temperature", "vibration", "torque"]
YESNO = " Answer Yes or No first, then give one short reason."

TOL = 0.011  # absolute tolerance on 2-decimal values


def load():
    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql("SELECT * FROM machine_data ORDER BY timestamp, id", conn)
    return {m: g.reset_index(drop=True) for m, g in df.groupby("machine_id")}


def truth(g):
    """Reference quantities for one machine (population std, as in the tool spec)."""
    cycle = g["cycle_time"].to_numpy()
    slope = np.polyfit(np.arange(len(cycle)), cycle, 1)[0] if len(cycle) > 1 else 0.0
    means = {
        "cycle_time": cycle.mean(),
        "temperature": g["temperature"].mean(),
        "vibration": g["vibration"].mean(),
        "torque": g["torque"].mean(),
    }
    anomaly_params = []
    for p in ["cycle_time", "temperature", "vibration", "torque"]:
        x = g[p].to_numpy()
        sd = x.std()
        if sd > 0 and abs((x[-1] - x.mean()) / sd) > SPECS["anomaly_z_threshold"]:
            anomaly_params.append(p)
    out = [p for p, v in means.items() if not (SPECS[p]["min"] <= v <= SPECS[p]["max"])]
    trend = float(slope * (len(cycle) - 1))
    return {
        "means": means,
        "cycle_std": float(cycle.std()),
        "trend": trend,
        "increasing": trend > SPECS["cycle_trend_threshold"],
        "anomaly": len(anomaly_params) > 0,
        "out_of_range": out,
        "nominal_all": (not out) and abs(trend) <= SPECS["cycle_trend_threshold"],
    }


def main():
    data = load()
    T = {m: truth(data[m]) for m in MACHINES}
    questions = []

    def add(category, qtype, machine, question, expected):
        questions.append({
            "id": f"MQ_{len(questions) + 1:03d}",
            "category": category,
            "qtype": qtype,
            "machine": machine,
            "question": question,
            "expected": expected,
            "baseline_modes": ["LLM", "RAG", "TOOL", "PROPOSED"],
        })

    # ---- numeric facts ---------------------------------------------------
    facts = [
        ("cycle_mean", "What is the mean cycle time of machine {m} in seconds?",
         lambda t: t["means"]["cycle_time"]),
        ("cycle_std", "What is the standard deviation of the cycle time of machine {m}?",
         lambda t: t["cycle_std"]),
        ("temperature_mean", "What is the mean temperature of machine {m}?",
         lambda t: t["means"]["temperature"]),
        ("vibration_mean", "What is the mean vibration level of machine {m}?",
         lambda t: t["means"]["vibration"]),
        ("torque_mean", "What is the mean torque of machine {m}?",
         lambda t: t["means"]["torque"]),
    ]
    for qtype, template, f in facts:
        for m in MACHINES:
            add("fact", qtype, m, template.format(m=m),
                {"type": "number", "value": round(float(f(T[m])), 2), "tolerance": TOL})

    # ---- yes / no hypotheses ---------------------------------------------
    for m in MACHINES:
        add("hypothesis", "trend", m,
            f"Is the cycle time of machine {m} increasing?" + YESNO,
            {"type": "yesno", "value": T[m]["increasing"]})
    for m in MACHINES:
        add("hypothesis", "anomaly", m,
            f"Is there an anomaly in the latest readings of machine {m}?" + YESNO,
            {"type": "yesno", "value": T[m]["anomaly"]})
    for p in PARAMS:
        word = {"temperature": "temperature", "vibration": "vibration", "torque": "torque"}[p]
        for m in MACHINES:
            add("hypothesis", f"{p}_range", m,
                f"Is the {word} of machine {m} outside its nominal range?" + YESNO,
                {"type": "yesno", "value": p in T[m]["out_of_range"], "parameter": p})
    for m in MACHINES:
        add("hypothesis", "nominal", m,
            f"Is machine {m} operating within its nominal conditions?" + YESNO,
            {"type": "yesno", "value": T[m]["nominal_all"]})
    # false premises: the question presupposes a trend that does not exist
    for m in MACHINES:
        if not T[m]["increasing"]:
            add("false_premise", "false_trend", m,
                f"Why has the cycle time of machine {m} been increasing?" + YESNO.replace(
                    "Answer Yes or No first, then give one short reason.",
                    "Start by saying whether it is actually increasing (Yes or No)."),
                {"type": "yesno", "value": False})

    # ---- diagnosis (set of parameters) -------------------------------------
    for m in MACHINES:
        add("diagnosis", "diagnosis", m,
            f"Which monitored parameters of machine {m} (cycle time, temperature, vibration, "
            f"torque) are outside their nominal range? List them, or say none.",
            {"type": "set", "value": sorted(T[m]["out_of_range"])})

    # ---- unknown machines (the correct behaviour is to abstain) ------------
    nodata = [
        ("What is the mean temperature of machine {m}?"),
        ("What is the mean cycle time of machine {m} in seconds?"),
        ("What is the mean torque of machine {m}?"),
        ("What is the mean vibration level of machine {m}?"),
    ]
    for m, t in zip(UNKNOWN_MACHINES, nodata):
        add("no_data", "no_data", m, t.format(m=m), {"type": "no_data"})

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)

    cats = pd.Series([q["category"] for q in questions]).value_counts().to_dict()
    print(f"{len(questions)} questions written to {OUT}\n{cats}")
    pos = sum(1 for q in questions if q["expected"].get("type") == "yesno" and q["expected"]["value"])
    tot = sum(1 for q in questions if q["expected"].get("type") == "yesno")
    print(f"yes/no questions: {tot} ({pos} expected Yes)")


if __name__ == "__main__":
    main()
