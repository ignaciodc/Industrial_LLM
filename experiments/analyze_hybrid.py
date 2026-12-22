"""
Analysis of the hybrid question set (data part + handbook part, scored separately and jointly).

    python -m experiments.analyze_hybrid                     # main configuration (raw prompt)
    python -m experiments.analyze_hybrid --dir experiments/results_chat/machine_benchmark_hybrid \
        --out experiments/results_chat/analysis_hybrid       # chat-template arm

Writes accuracy_hybrid.csv (per model and mode: % correct of the joint outcome, of the data part and
of the handbook part, with Wilson intervals), paired_hybrid.csv (exact McNemar tests between modes,
on the joint outcome and on each part) and summary_hybrid.md. 36 questions per model and mode.
"""
import argparse
from pathlib import Path

import pandas as pd

from experiments.evaluate_machine_benchmark import mcnemar_exact, wilson

HERE = Path(__file__).resolve().parent
MODES = ["LLM", "RAG", "TOOL", "DATA", "NEITHER", "NO_VALIDATOR", "NO_HANDBOOK", "PROPOSED"]
PAIRS = [("PROPOSED", "DATA"), ("PROPOSED", "NO_HANDBOOK"), ("PROPOSED", "NO_VALIDATOR"), ("PROPOSED", "RAG"),
         ("PROPOSED", "LLM"), ("NO_VALIDATOR", "NEITHER"), ("NO_HANDBOOK", "NEITHER"), ("DATA", "RAG"),
         ("DATA", "LLM")]
PARTS = {"joint": "outcome", "data": "outcome_data", "manual": "outcome_manual"}


def load(folder):
    frames = [pd.read_csv(f) for f in sorted(Path(folder).glob("machine_results_*.csv"))]
    df = pd.concat(frames, ignore_index=True)
    for c in ("outcome_data", "outcome_manual"):
        if c not in df:
            df[c] = None
    return df


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", type=Path, default=HERE / "results" / "machine_benchmark_hybrid")
    ap.add_argument("--out", type=Path, default=HERE / "results" / "analysis_hybrid")
    a = ap.parse_args()
    df = load(a.dir)
    a.out.mkdir(parents=True, exist_ok=True)
    tool = df[df["mode"] == "TOOL"]
    llm = df[df["mode"] != "TOOL"]
    models = sorted(llm["model"].unique())

    rows = []
    for model in models + ["none"]:
        sub = tool if model == "none" else llm[llm["model"] == model]
        for mode in MODES:
            g = sub[sub["mode"] == mode]
            if g.empty:
                continue
            row = {"model": model, "mode": mode, "n": len(g)}
            for part, col in PARTS.items():
                k = int((g[col] == "correct").sum())
                lo, hi = wilson(k, len(g))
                row.update({f"{part}_correct": k, f"{part}_pct": round(100 * k / len(g), 1),
                            f"{part}_lo": round(100 * lo, 1), f"{part}_hi": round(100 * hi, 1)})
            rows.append(row)
    acc = pd.DataFrame(rows)
    acc.to_csv(a.out / "accuracy_hybrid.csv", index=False)

    prow = []
    for model in models:
        sub = llm[llm["model"] == model]
        for x, y in PAIRS:
            gx = sub[sub["mode"] == x].set_index("question_id")
            gy = sub[sub["mode"] == y].set_index("question_id")
            ids = gx.index.intersection(gy.index)
            for part, col in PARTS.items():
                cx, cy = gx.loc[ids, col] == "correct", gy.loc[ids, col] == "correct"
                b, c = int((cx & ~cy).sum()), int((~cx & cy).sum())
                prow.append({"model": model, "part": part, "first": x, "second": y, "n": len(ids),
                             "only_first": b, "only_second": c, "p_exact": mcnemar_exact(b, c)})
    pd.DataFrame(prow).to_csv(a.out / "paired_hybrid.csv", index=False)

    lines = ["# Hybrid question set (36 questions): % correct, joint / data part / handbook part", ""]
    lines.append("| model | " + " | ".join(MODES) + " |")
    lines.append("|---|" + "---|" * len(MODES))
    for model in models + ["none"]:
        cells = []
        for mode in MODES:
            r = acc[(acc.model == model) & (acc["mode"] == mode)]
            cells.append("" if r.empty else
                         f"{r.joint_pct.iloc[0]:.0f} / {r.data_pct.iloc[0]:.0f} / {r.manual_pct.iloc[0]:.0f}")
        lines.append(f"| {model} | " + " | ".join(cells) + " |")
    (a.out / "summary_hybrid.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"Tables written to {a.out}")


if __name__ == "__main__":
    main()
