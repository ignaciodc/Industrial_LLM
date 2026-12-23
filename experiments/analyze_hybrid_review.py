"""Agreement between the two blind reviewers and with the automatic scoring of the handbook part.

    python -m experiments.analyze_hybrid_review
"""
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd

D = Path(__file__).resolve().parent / "results" / "hybrid_review"


def kappa(x, y):
    x, y = np.array(x), np.array(y)
    po = (x == y).mean()
    pe = sum((x == c).mean() * (y == c).mean() for c in set(x) | set(y))
    return round(po, 3), round((po - pe) / (1 - pe), 3)


def read(name):
    ws = openpyxl.load_workbook(D / name)["Respuestas"]
    return {r[0]: r[4] for r in ws.iter_rows(min_row=2, values_only=True)}


k = pd.read_csv(D / "clave_revision_ciega.csv")
r1, r2 = read("Revision_ciega_Revisor_1.xlsx"), read("Revision_ciega_Revisor_2.xlsx")
k["r1"], k["r2"] = k.rid.map(r1), k.rid.map(r2)
print("reviewers, 3 classes (agreement, kappa):", kappa(k.r1, k.r2))
b1, b2 = k.r1 == "Correcta", k.r2 == "Correcta"
print("reviewers, Correcta vs rest:", kappa(b1, b2))
both = b1 & b2
for name, auto in (("strict (all groups)", k.stratum == "estricta"), ("lenient (any group)", k.stratum != "ninguna")):
    print(name, "vs reviewer 1:", kappa(auto, b1), "vs reviewer 2:", kappa(auto, b2))
print(k.assign(both=both).groupby("stratum")["both"].agg(["mean", "count"]).round(2))
