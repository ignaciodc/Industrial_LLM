"""
Build the hybrid question set (experiments/datasets/machine_benchmark_hybrid.json).

Every question asks for TWO things: a quantity about one machine of the database (value, Yes/No
or list of variables outside range) and a rule or recommendation of the handbook. The questions
were written by the co-authors in their own words, without looking at the code or at the results,
and collected in an Excel sheet (columns: autor, pregunta, tipo, variable / estadístico,
condición (sí-no), sección del manual, respuesta esperada, términos clave grupo 1 / 2, comentario).

    python -m experiments.build_hybrid_benchmark path/to/Preguntas_hibridas.xlsx

Decisions, all fixed before any model was run on this set:
  * Data part: reference computed from data/machines.db with the same independent implementation as
    the other sets (generate_machine_benchmark.truth). Question 26 asks about the temperature of one
    machine; although its sheet condition is the generic "variable out of range", it is scored on
    the temperature only (qtype temperature_range), as the text says.
  * Machine reassignment: the data answers written by the authors were very unbalanced (15 of 18
    Yes/No answers were No; 4 of 6 lists were empty). Before running anything, and looking only at the
    data, the first author replaced the machine identifier in the questions listed in MACHINE_SWAP
    (nothing else in the text changed; the handbook part is independent of the machine). The original
    identifier is kept in "source_machine" and the original text in "source_question".
  * Handbook part: scored with the authors' key-term groups (all groups must be satisfied; a group is
    satisfied by any of its alternatives). Two mechanical edits: (a) four extra alternatives taken
    from the handbook wording were added to questions 8, 16, 29 and 36 after the authors' check in
    the PDF (EXTRA_TERMS); (b) every term that occurs literally inside the question text is removed
    from its group, because an answer that merely repeats the question would satisfy it (a group left
    empty is dropped; the original groups are kept in "author_key_terms").
  * The answer format instruction is part of the interface, not of the question (SUFFIX).
  * The joint outcome is correct only if both parts are correct; the two parts are also stored
    separately (see machine_eval.score_parts).
"""
import json
import re
import sys
from pathlib import Path

import pandas as pd

from experiments.build_free_benchmark import STAT, number_value
from experiments.generate_machine_benchmark import TOL, load, truth
from experiments.machine_eval import _norm

OUT = Path(__file__).resolve().parent / "datasets" / "machine_benchmark_hybrid.json"

SUFFIX = {
    "valor numérico": " Give the value first, then answer the second part in one short sentence.",
    "sí-no": " Answer Yes or No first, then answer the second part in one short sentence.",
    "diagnóstico": " List the variables first (or say none), then answer the second part in one short sentence.",
}

# question number (row of the authors' sheet, 1-based) -> machine that replaces the one written
MACHINE_SWAP = {3: "M10", 6: "M1", 8: "M12", 14: "M13", 18: "M9", 26: "M9", 27: "M9"}

# extra alternatives for the second group, from the handbook wording (checked in the PDF by the authors)
EXTRA_TERMS = {
    8: ["detection tool", "not a diagnosis"],
    16: ["model changeover", "structural loss"],
    29: ["model changeover", "part changeover"],
    36: ["statistical association", "association"],
}
TEMPERATURE_RANGE_ROWS = {26}

MACHINE = re.compile(r"\bM\d+\b")


def reduce_groups(question, groups):
    """Remove the terms that occur literally in the question; drop groups left empty."""
    q = _norm(question)
    out = []
    for g in groups:
        keep = [t for t in g if _norm(t) not in q]
        if keep:
            out.append(keep)
    return out


def data_expected(row, machine, T, data):
    tipo, q = row["tipo"], row["pregunta"]
    t = T[machine]
    if tipo == "valor numérico":
        var, stat = [s.strip() for s in str(row["variable / estadístico"]).split("—")]
        val = round(float(number_value(t, var, stat, data[machine])), 2)
        return STAT[stat][var], {"type": "number", "value": val, "tolerance": TOL}
    if tipo == "sí-no":
        cond = row["condición (sí-no)"]
        if cond == "cycle increasing":
            return "trend", {"type": "yesno", "value": bool(t["increasing"])}
        if cond == "anomaly":
            return "anomaly", {"type": "yesno", "value": bool(t["anomaly"])}
        if cond == "normal operation":
            return "nominal", {"type": "yesno", "value": bool(t["nominal_all"])}
        if cond == "variable out of range":
            return "any_range", {"type": "yesno", "value": len(t["out_of_range"]) > 0}
        raise ValueError(cond)
    if tipo == "diagnóstico":
        return "diagnosis", {"type": "set", "value": sorted(t["out_of_range"])}
    raise ValueError(tipo)


def main(xlsx):
    df = pd.read_excel(xlsx, sheet_name="Preguntas").dropna(subset=["pregunta"]).reset_index(drop=True)
    data = load()
    T = {m: truth(g) for m, g in data.items()}
    out = []
    for i, r in df.iterrows():
        n = i + 1
        question = str(r["pregunta"]).strip()
        machine0 = MACHINE.search(question).group(0)
        machine = MACHINE_SWAP.get(n, machine0)
        question_final = MACHINE.sub(machine, question) if machine != machine0 else question
        assert len(MACHINE.findall(question)) == 1, f"row {n}: exactly one machine expected"
        assert machine in data, f"row {n}: {machine} is not in the database"
        row = r.to_dict()
        if n in TEMPERATURE_RANGE_ROWS:
            qtype = "temperature_range"
            expected_data = {"type": "yesno", "value": "temperature" in T[machine]["out_of_range"],
                             "parameter": "temperature"}
        else:
            qtype, expected_data = data_expected(row, machine, T, data)
        groups0 = [[t.strip() for t in str(r[c]).split("|") if t.strip()]
                   for c in ("términos clave grupo 1 (alternativas con |)", "términos clave grupo 2 (opcional)")
                   if pd.notna(r[c])]
        groups = [list(g) for g in groups0]
        if n in EXTRA_TERMS:
            groups[-1] = groups[-1] + EXTRA_TERMS[n]
        groups = reduce_groups(question_final, groups)
        assert groups, f"row {n}: no discriminating handbook term left"
        out.append({
            "id": f"HQ_{n:03d}", "category": "hybrid", "qtype": qtype, "machine": machine,
            "question": question_final + SUFFIX[r["tipo"]],
            "expected": {"type": "hybrid", "data": expected_data, "groups": groups},
            "author": r["autor"], "source_question": question, "source_machine": machine0,
            "source_rid": str(r["sección del manual (título, página o RID)"]).strip(),
            "author_expected": str(r["respuesta esperada (manual, tus palabras, máx. 45 palabras)"]).strip(),
            "author_key_terms": groups0,
            "baseline_modes": ["LLM", "RAG", "TOOL", "PROPOSED", "DATA", "NO_VALIDATOR", "NO_HANDBOOK", "NEITHER"],
        })
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    yn = [s for s in out if s["expected"]["data"]["type"] == "yesno"]
    sets = [s for s in out if s["expected"]["data"]["type"] == "set"]
    print(f"{len(out)} questions written to {OUT}")
    print(f"Yes/No: {len(yn)} ({sum(s['expected']['data']['value'] for s in yn)} expected Yes); "
          f"lists: {len(sets)} ({sum(1 for s in sets if not s['expected']['data']['value'])} expected empty)")
    print("handbook groups per question:", pd.Series([len(s["expected"]["groups"]) for s in out]).value_counts().to_dict())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
