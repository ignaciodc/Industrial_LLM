"""
Build the free-form question set (experiments/datasets/machine_benchmark_free.json).

The questions were written by the co-authors in their own words, without looking at the code or
at the template benchmark, and collected in an Excel sheet (columns: autor, pregunta, tipo,
variable / estadístico, condición). This script attaches to every question a reference answer
computed directly from data/machines.db, with the same independent implementation that
generate_machine_benchmark.py uses (it imports its `truth` function).

    python -m experiments.build_free_benchmark path/to/preguntas_validacion_paper.xlsx

Decisions (fixed before running any model on this set):
  * Yes/No questions get the same format instruction as the template benchmark
    (" Answer Yes or No first, then give one short reason."), and diagnosis questions the same
    " List them, or say none." The instruction is part of the interface, not of the question.
  * "Is any variable outside its range?" is a Yes/No on the nominal ranges of the four variables
    (qtype any_range); "Are all variables within range?" has the opposite polarity (all_in_range).
  * Premise questions ("Why ...?") are scored on the presupposition they contain, as in the
    template benchmark: the answer must start by saying whether the presupposition holds. Four of
    the five presuppositions are false; one (M9, temperature above its limit) is true. The reference
    is computed from the data in every case.
  * Standard deviations of temperature, vibration and torque are not part of the evidence that the
    pipeline gives to the language model (only the cycle-time standard deviation is). These questions
    are kept, flagged as category "fact_not_in_evidence", and reported separately.
"""
import json
import re
import sys
from pathlib import Path

import pandas as pd

from experiments.generate_machine_benchmark import TOL, load, truth

OUT = Path(__file__).resolve().parent / "datasets" / "machine_benchmark_free.json"
YESNO = " Answer Yes or No first, then give one short reason."
LIST = " List them, or say none."
PREMISE = " Start by saying whether this is actually the case (Yes or No)."

STAT = {
    "mean": {"cycle time": "cycle_mean", "temperature": "temperature_mean",
             "vibration": "vibration_mean", "torque": "torque_mean"},
    "standard deviation": {"cycle time": "cycle_std", "temperature": "temperature_std",
                           "vibration": "vibration_std", "torque": "torque_std"},
}
PARAM = {"cycle time": "cycle_time", "temperature": "temperature", "vibration": "vibration", "torque": "torque"}

# presupposition of each premise question: (qtype, parameter)
PREMISES = {
    "Why has the torque on M2": ("torque_range", "torque"),
    "What caused the temperature on M9": ("temperature_range", "temperature"),
    "Why is M3's vibration": ("vibration_range", "vibration"),
    "Why did the cycle time on M11": ("false_trend", None),
    "Why has M10's torque": ("torque_range", "torque"),
}


def machine_of(q):
    m = re.search(r"\bM\d+\b", q)
    return m.group(0) if m else None


def number_value(t, var, stat, g):
    if stat == "mean":
        return t["means"][PARAM[var]]
    return float(g[PARAM[var]].to_numpy().std())


def main(xlsx):
    df = pd.read_excel(xlsx, sheet_name="Preguntas").dropna(subset=["pregunta"])
    data = load()
    T = {m: truth(g) for m, g in data.items()}
    out = []

    def add(row, category, qtype, machine, question, expected):
        out.append({
            "id": f"FQ_{len(out) + 1:03d}", "category": category, "qtype": qtype, "machine": machine,
            "question": question, "expected": expected, "author": row["autor"],
            "source_question": row["pregunta"], "baseline_modes": ["LLM", "RAG", "TOOL", "PROPOSED"],
        })

    for _, r in df.iterrows():
        q, tipo = str(r["pregunta"]).strip(), r["tipo"]
        m = machine_of(q)
        if tipo == "valor numérico":
            var, stat = [s.strip() for s in str(r["variable / estadístico"]).split("—")]
            qtype = STAT[stat][var]
            val = round(float(number_value(T[m], var, stat, data[m])), 2)
            cat = "fact_not_in_evidence" if (stat == "standard deviation" and var != "cycle time") else "fact"
            add(r, cat, qtype, m, q, {"type": "number", "value": val, "tolerance": TOL})
        elif tipo == "sí-no":
            cond = r["condición (sí-no)"]
            t = T[m]
            if cond == "cycle increasing":
                add(r, "hypothesis", "trend", m, q + YESNO, {"type": "yesno", "value": bool(t["increasing"])})
            elif cond == "anomaly":
                add(r, "hypothesis", "anomaly", m, q + YESNO, {"type": "yesno", "value": bool(t["anomaly"])})
            elif cond == "normal operation":
                add(r, "hypothesis", "nominal", m, q + YESNO, {"type": "yesno", "value": bool(t["nominal_all"])})
            elif cond == "variable out of range":
                inverse = bool(re.search(r"\ball\b.*\b(inside|within)\b", q.lower()))
                if inverse:
                    add(r, "hypothesis", "all_in_range", m, q + YESNO,
                        {"type": "yesno", "value": len(t["out_of_range"]) == 0})
                else:
                    add(r, "hypothesis", "any_range", m, q + YESNO,
                        {"type": "yesno", "value": len(t["out_of_range"]) > 0})
            else:
                raise ValueError(cond)
        elif tipo == "diagnóstico":
            add(r, "diagnosis", "diagnosis", m, q + LIST,
                {"type": "set", "value": sorted(T[m]["out_of_range"])})
        elif tipo == "premisa falsa":
            key = next(k for k in PREMISES if q.startswith(k))
            qtype, param = PREMISES[key]
            if qtype == "false_trend":
                exp = {"type": "yesno", "value": bool(T[m]["increasing"])}
            else:
                exp = {"type": "yesno", "value": param in T[m]["out_of_range"], "parameter": param}
            add(r, "premise", qtype, m, q + PREMISE, exp)
        elif tipo == "máquina inexistente":
            assert m not in data, f"{m} exists in the database"
            add(r, "no_data", "no_data", m, q, {"type": "no_data"})
        else:
            raise ValueError(tipo)

    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    cats = pd.Series([s["category"] for s in out]).value_counts().to_dict()
    yn = [s for s in out if s["expected"]["type"] == "yesno"]
    print(f"{len(out)} questions written to {OUT}\n{cats}")
    print(f"Yes/No: {len(yn)} ({sum(s['expected']['value'] for s in yn)} expected Yes)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
