"""
Blind-review sheet for the handbook part of the hybrid question set.

    python -m experiments.make_hybrid_review OUT_DIR

Draws a stratified random sample (seed 2026) of answers of the language-model modes in both
configurations, shuffles them and removes model, mode and configuration. Authors judge only whether the
answer states the handbook rule expected for the question. Writes (in OUT_DIR):
  * Revision_ciega_parte_manual.xlsx  - the sheet for the reviewers
  * clave_revision_ciega.csv          - the key (model, mode, configuration, automatic outcomes); keep it
                                        away from the reviewers until they have finished.
Strata (by the automatic scoring of the handbook part): all-groups correct (strict), only-some-group
correct (lenient but not strict), none.
"""
import glob
import json
import sys
from pathlib import Path

import openpyxl
import pandas as pd
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

from experiments.machine_eval import _norm

HERE = Path(__file__).resolve().parent
SEED = 2026
N = {"estricta": 12, "solo laxa": 40, "ninguna": 38}


def main(out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    qs = {s["id"]: s for s in json.loads((HERE / "datasets" / "machine_benchmark_hybrid.json").read_text(encoding="utf-8"))}
    frames = []
    for cfg, folder in (("raw", "results"), ("chat", "results_chat")):
        for f in sorted(glob.glob(str(HERE / folder / "machine_benchmark_hybrid" / "machine_results_*.csv"))):
            df = pd.read_csv(f)
            df = df[df["mode"] != "TOOL"].copy()
            df["config"] = cfg
            frames.append(df)
    df = pd.concat(frames, ignore_index=True)
    df["answer"] = df["answer"].fillna("").astype(str)

    def stratum(r):
        a = _norm(r["answer"])
        groups = qs[r["question_id"]]["expected"]["groups"]
        any_ = any(any(_norm(t) in a for t in g) for g in groups)
        if r["outcome_manual"] == "correct":
            return "estricta"
        return "solo laxa" if any_ else "ninguna"

    df["stratum"] = df.apply(stratum, axis=1)
    print(df["stratum"].value_counts().to_dict())
    parts = [df[df["stratum"] == k].sample(n=min(n, (df["stratum"] == k).sum()), random_state=SEED) for k, n in N.items()]
    s = pd.concat(parts).sample(frac=1, random_state=SEED).reset_index(drop=True)
    s["rid"] = [f"R{i:03d}" for i in range(1, len(s) + 1)]
    s[["rid", "question_id", "model", "mode", "config", "stratum", "outcome_data", "outcome_manual"]].to_csv(
        out_dir / "clave_revision_ciega.csv", index=False)

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Instrucciones"
    text = [
        ("REVISIÓN CIEGA DE LA PARTE DEL MANUAL (conjunto de preguntas híbridas)", True),
        ("", False),
        ("Para qué: las 36 preguntas combinan un dato de máquina y una regla del manual. El puntuador automático de la parte del manual compara con listas de términos y puede dar por mala una respuesta buena (o al revés). Necesitamos vuestro juicio para medir cuánto se equivoca.", False),
        ("", False),
        ("Qué hay que hacer", True),
        ("1. Cada fila es una respuesta de un sistema (no se dice cuál). Hay que juzgar SOLO la parte del manual: la segunda parte de la pregunta.", False),
        ("2. Lee la pregunta, la «respuesta esperada del manual» (escrita por el autor de la pregunta) y la respuesta del sistema.", False),
        ("3. En la columna «juicio» elige una opción de la lista:", False),
        ("   · Correcta: la respuesta expresa la idea central de la respuesta esperada, con cualesquiera palabras, y no la contradice. No hace falta que sea completa.", False),
        ("   · Parcial: expresa solo una parte de la idea, o la mezcla con algo incorrecto.", False),
        ("   · Incorrecta o no responde: dice otra cosa, la contradice, es vaga/genérica sin la idea del manual, o no responde a la segunda parte.", False),
        ("4. IGNORA si el dato de la máquina (valor, Sí/No, lista) es correcto o no. Solo cuenta la regla del manual.", False),
        ("5. No busques qué sistema ha dado la respuesta ni intentes deducirlo. Si dudas entre dos opciones, escribe el motivo en «comentario».", False),
        ("", False),
        ("Quién y cómo", True),
        ("Cada revisor trabaja por su cuenta, sin hablar con el otro hasta terminar, en su propia copia del archivo (guardar como Revision_ciega_<nombre>.xlsx). Deben ser dos autores distintos. Idealmente, nadie revisa respuestas a sus propias preguntas (no es obligatorio, pero indícalo en «comentario» si ocurre). Son 90 filas; unos 45–60 minutos.", False),
        ("", False),
        ("Qué NO hacer", True),
        ("No modificar la hoja «Respuestas» salvo las columnas «juicio» y «comentario». No hacer commit ni push. No compartir el archivo fuera de los autores (contiene respuestas de modelos sobre el manual).", False),
    ]
    for i, (t, b) in enumerate(text, 1):
        c = ws.cell(i, 1, t)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        c.font = Font(bold=b, size=12 if b else 11)
    ws.column_dimensions["A"].width = 130

    wr = wb.create_sheet("Respuestas")
    heads = ["id", "pregunta (completa)", "respuesta esperada del manual (autor)", "respuesta del sistema", "juicio", "comentario"]
    widths = [8, 55, 55, 75, 24, 40]
    for j, (h, w) in enumerate(zip(heads, widths), 1):
        c = wr.cell(1, j, h)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F4E78")
        wr.column_dimensions[openpyxl.utils.get_column_letter(j)].width = w
    for i, r in s.iterrows():
        q = qs[r["question_id"]]
        vals = [r["rid"], q["source_question"], q["author_expected"], r["answer"], None, None]
        for j, v in enumerate(vals, 1):
            wr.cell(i + 2, j, v).alignment = Alignment(wrap_text=True, vertical="top")
    wl = wb.create_sheet("Listas")
    for i, v in enumerate(["Correcta", "Parcial", "Incorrecta o no responde"], 1):
        wl.cell(i, 1, v)
    dv = DataValidation(type="list", formula1="=Listas!$A$1:$A$3", allow_blank=True)
    wr.add_data_validation(dv)
    dv.add(f"E2:E{len(s) + 1}")
    wr.freeze_panes = "B2"
    wb.move_sheet("Respuestas", offset=-1)
    wb.save(out_dir / "Revision_ciega_parte_manual.xlsx")
    print(f"{len(s)} answers; written to {out_dir}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
