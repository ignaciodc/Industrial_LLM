"""
Blind-review sheets for the comparison PROPOSED vs NO_HANDBOOK on the handbook part of the hybrid set.

    python -m experiments.make_hybrid_review_full OUT_DIR [raw|chat]

Main (raw) configuration (or, with "chat", the chat-template arm, 128 tokens), four models, 36 questions, two modes = 288 answers. The unit is the pair
(model, question): both answers of a pair go to the same reviewer (so that the leniency of the reviewer
applies equally to both modes) but appear far apart in the sheet. 15 pairs (30 answers) are given to
both reviewers to measure agreement; the remaining pairs are split between them. Seed 2026.
Writes Revision_ciega_2_Revisor_1.xlsx, Revision_ciega_2_Revisor_2.xlsx and (keep it away from the
reviewers) clave_revision_ciega_2.csv; for "chat" the files are named Revision_ciega_3_* and clave_revision_ciega_3.csv.
"""
import sys
from pathlib import Path

import openpyxl
import pandas as pd
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

HERE = Path(__file__).resolve().parent
SEED = 2026
N_COMMON = 15
MODES = ("PROPOSED", "NO_HANDBOOK")

INSTR = [
    ("REVISIÓN CIEGA (fase 3, configuración con plantilla de chat): PARTE DEL MANUAL DE LAS PREGUNTAS HÍBRIDAS", True),
    ("", False),
    ("Para qué: es la comparación principal del conjunto híbrido (con manual frente a sin manual). Vuestro juicio es la medida; el puntuador automático no es fiable (lo comprobamos en la fase 1).", False),
    ("", False),
    ("Qué hay que hacer (igual que en la fase 1)", True),
    ("1. Cada fila es una respuesta de un sistema (no se dice cuál). Juzga SOLO la parte del manual: la segunda parte de la pregunta.", False),
    ("2. Lee la pregunta, la «respuesta esperada del manual» (la escribió el autor de la pregunta) y la respuesta del sistema.", False),
    ("3. En «juicio» elige:", False),
    ("   · Correcta: expresa la idea central de la respuesta esperada, con cualesquiera palabras, y no la contradice. No hace falta que sea completa.", False),
    ("   · Parcial: expresa solo una parte de la idea, o la mezcla con algo incorrecto.", False),
    ("   · Incorrecta o no responde: dice otra cosa, la contradice, es genérica sin la idea del manual, o no responde a la segunda parte.", False),
    ("4. IGNORA si el dato de la máquina (valor, Sí/No, lista) es correcto. Solo cuenta la regla del manual.", False),
    ("5. Las respuestas son cortas y a veces se cortan al final por el límite de longitud. Juzga solo lo que está escrito: si se corta antes de llegar a la parte del manual, es «Incorrecta o no responde».", False),
    ("6. Las preguntas se repiten: cada pregunta aparece varias veces con respuestas distintas. Juzga cada fila por separado y con el mismo criterio; no compares unas con otras ni intentes deducir qué sistema es cada una.", False),
    ("", False),
    ("Quién y cómo", True),
    ("Cada revisor trabaja por su cuenta en su archivo y no habla con el otro hasta terminar. Son unas 160 filas (60–90 minutos). Unas 30 filas las juzgan los dos revisores (no se indica cuáles). Si ves una pregunta tuya, indícalo en «comentario» y juzga igual.", False),
    ("", False),
    ("Qué NO hacer", True),
    ("No modificar nada salvo «juicio» y «comentario». No hacer commit ni push. No compartir el archivo fuera de los autores. Guardar al terminar con el mismo nombre y enviárselo a Ignacio.", False),
]


def write_sheet(path, rows):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Instrucciones"
    for i, (t, b) in enumerate(INSTR, 1):
        c = ws.cell(i, 1, t)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        c.font = Font(bold=b, size=12 if b else 11)
    ws.column_dimensions["A"].width = 130
    wr = wb.create_sheet("Respuestas")
    for j, (h, w) in enumerate(zip(["id", "pregunta (completa)", "respuesta esperada del manual (autor)",
                                    "respuesta del sistema", "juicio", "comentario"], [8, 55, 55, 75, 24, 40]), 1):
        c = wr.cell(1, j, h)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F4E78")
        wr.column_dimensions[openpyxl.utils.get_column_letter(j)].width = w
    for i, r in enumerate(rows, 2):
        for j, v in enumerate([r["rid"], r["source_question"], r["author_expected"], r["answer"], None, None], 1):
            wr.cell(i, j, v).alignment = Alignment(wrap_text=True, vertical="top")
    wl = wb.create_sheet("Listas")
    for i, v in enumerate(["Correcta", "Parcial", "Incorrecta o no responde"], 1):
        wl.cell(i, 1, v)
    dv = DataValidation(type="list", formula1="=Listas!$A$1:$A$3", allow_blank=True)
    wr.add_data_validation(dv)
    dv.add(f"E2:E{len(rows) + 1}")
    wr.freeze_panes = "B2"
    wb.move_sheet("Respuestas", offset=-1)
    wb.save(path)


def main(out_dir, config="raw"):
    import glob
    import json
    phase = 2 if config == "raw" else 3
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    qs = {s["id"]: s for s in json.loads((HERE / "datasets" / "machine_benchmark_hybrid.json").read_text(encoding="utf-8"))}
    df = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(str(HERE / ("results" if config == "raw" else "results_chat") / "machine_benchmark_hybrid" / "machine_results_*.csv")))
                    if "none" not in f], ignore_index=True)
    df = df[df["mode"].isin(MODES)].copy()
    df["answer"] = df["answer"].fillna("").astype(str)
    for c in ("source_question", "author_expected"):
        df[c] = df["question_id"].map(lambda q: qs[q][c])
    pairs = df[["model", "question_id"]].drop_duplicates().sample(frac=1, random_state=SEED).reset_index(drop=True)
    common, rest = pairs.iloc[:N_COMMON], pairs.iloc[N_COMMON:]
    half = len(rest) // 2
    assign = {1: pd.concat([common, rest.iloc[:half]]), 2: pd.concat([common, rest.iloc[half:]])}
    key = []
    for rev, p in assign.items():
        sub = df.merge(p, on=["model", "question_id"]).sample(frac=1, random_state=SEED + rev).reset_index(drop=True)
        sub["rid"] = [f"{'S' if phase == 2 else 'T'}{rev}{i:03d}" for i in range(1, len(sub) + 1)]
        sub["reviewer"] = rev
        sub["common"] = [(m, q) in set(zip(common.model, common.question_id)) for m, q in zip(sub.model, sub.question_id)]
        write_sheet(out_dir / f"Revision_ciega_{phase}_Revisor_{rev}.xlsx", sub.to_dict("records"))
        key.append(sub[["rid", "reviewer", "common", "question_id", "model", "mode", "outcome_data", "outcome_manual"]])
        print(f"reviewer {rev}: {len(sub)} answers")
    pd.concat(key).to_csv(out_dir / f"clave_revision_ciega_{phase}.csv", index=False)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2] if len(sys.argv) == 3 else "raw")
