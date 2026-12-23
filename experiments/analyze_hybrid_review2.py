"""Handbook part of the hybrid set, judged blind by two co-authors: PROPOSED vs NO_HANDBOOK (raw configuration).

    python -m experiments.analyze_hybrid_review2

Each (model, question) pair was judged by one reviewer; 15 pairs (30 answers) by both. For the common
answers the label of reviewer 1 is used (identical to reviewer 2 here, see the printed agreement).
"Correcta" counts as correct; "Parcial" and "Incorrecta o no responde" do not. Joint = handbook part
judged correct AND data part correct (automatic). Exact McNemar tests on the paired answers.
"""
from pathlib import Path

import openpyxl
import pandas as pd

from experiments.evaluate_machine_benchmark import mcnemar_exact, wilson

D = Path(__file__).resolve().parent / "results" / "hybrid_review2"


def read(name):
    ws = openpyxl.load_workbook(D / name)["Respuestas"]
    return {r[0]: r[4] for r in ws.iter_rows(min_row=2, values_only=True)}


k = pd.read_csv(D / "clave_revision_ciega_2.csv")
labels = {1: read("Revision_ciega_2_Revisor_1_rellena.xlsx"), 2: read("Revision_ciega_2_Revisor_2_rellena.xlsx")}
k["judgement"] = [labels[r][i] for i, r in zip(k.rid, k.reviewer)]
c = k[k.common].pivot_table(index=["model", "question_id", "mode"], columns="reviewer", values="judgement", aggfunc="first")
print(f"common answers: {len(c)}; identical judgement: {(c[1] == c[2]).sum()}")
f = k[(k.reviewer == 1) | (~k.common)].copy()
f["handbook_ok"] = f.judgement == "Correcta"
f["data_ok"] = f.outcome_data == "correct"
f["joint"] = f.handbook_ok & f.data_ok
rows = []
for model in sorted(f.model.unique()) + ["all"]:
    s = f if model == "all" else f[f.model == model]
    P = s[s["mode"] == "PROPOSED"].set_index(["model", "question_id"])
    N = s[s["mode"] == "NO_HANDBOOK"].set_index(["model", "question_id"]).reindex(P.index)
    for col in ("handbook_ok", "joint"):
        b, c_ = int((P[col] & ~N[col]).sum()), int((~P[col] & N[col]).sum())
        lo, hi = wilson(int(P[col].sum()), len(P))
        lo2, hi2 = wilson(int(N[col].sum()), len(N))
        rows.append({"model": model, "outcome": col, "n": len(P), "proposed": int(P[col].sum()),
                     "no_handbook": int(N[col].sum()), "only_proposed": b, "only_no_handbook": c_,
                     "p_exact": mcnemar_exact(b, c_), "proposed_ci": f"{100*lo:.0f}-{100*hi:.0f}",
                     "no_handbook_ci": f"{100*lo2:.0f}-{100*hi2:.0f}"})
t = pd.DataFrame(rows)
t.to_csv(D / "paired_review2.csv", index=False)
print(t.to_string(index=False))
print(f.groupby("mode")["judgement"].value_counts().unstack())
